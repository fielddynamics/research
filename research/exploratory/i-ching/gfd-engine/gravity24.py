"""Static source, phase stiffness and autonomous power balance for the resolved rotor."""
import json
import numpy as np
from scipy.linalg import eigvalsh, solve
from scipy.integrate import solve_ivp
from acoustic import H, zero, pairs, background, force
from acoustic_geometry import periodic
from records19 import force as native
from state24 import state


def stiffness(u, B):
    """Second-order Bloch perturbation in physical coordinates T=(±1,±1,±1)."""
    # Use the four tetrahedral bond signs to obtain mixed derivatives.
    from reference.gfd64.model import T
    total = H(1, zero).real - H(0, zero).real
    signed = np.array([H(1, v*np.pi/2).imag for v in np.eye(3)])
    gradient = 1j * signed @ u
    direct = np.eye(3)*(-.5*(u @ total @ u))
    for i in range(3):
        for j in range(i):
            # On the four bond directions T_i*T_j=T_{3-i-j} for i != j.
            assert np.array_equal(T[:, i]*T[:, j], T[:, 3-i-j])
            direct[i, j] = direct[j, i] = -(u[:132] @ signed[3-i-j, :132, 132:] @ u[132:])
    relaxed = gradient.conj() @ solve(B+np.outer(u, u), gradient.T, assume_a='pos')
    tensor = direct-relaxed
    beta = tensor[0, 0].real
    np.testing.assert_allclose(tensor, np.eye(3)*beta, rtol=0, atol=1e-12)
    assert beta > .09
    return beta


def release(a, z, mu, L, n=12):
    """Unforced slab, measuring integrated phase source separately from norm change."""
    h = periodic(n)
    ij = np.vstack([pairs+264*i for i in range(n//2)])
    base = np.tile(z, n//2)
    shift = np.tile(np.diag(L)+mu, n//2)
    init = base.astype(complex)
    init[:132] += a
    def rhs(t, y):
        p = y[:-1]
        v = p-base
        r = np.sqrt(np.mean(abs(p[ij])**2, axis=1))
        contact = (r/(1-r))[:, None] - shift[ij]
        source = np.sum(base[ij]*contact*v.imag[ij])
        dp = native(p[:, None], h, ij)[:, 0]-mu*p
        return np.r_[-1j*dp, source]
    result = solve_ivp(rhs, (0, 12), np.r_[init, 0], method='DOP853',
                       t_eval=[0., 1., 4., 8., 12.], rtol=2e-10, atol=2e-13)
    assert result.success
    p = result.y[:-1]
    assert np.ptp(np.sum(abs(p)**2, axis=0)) < 1e-8
    delta = np.sum(abs(p-base[:, None])**2, axis=0)
    integ = result.y[-1].real
    error = max(abs(integ + .5*(delta-delta[0])))
    assert error < 1e-8 and max(abs(integ)) > 1e-6
    return dict(layers=n, error=error, rows=[dict(t=t, power=q, integral=i)
                for t,q,i in zip(result.t, delta, integ)])


def metadata():
    omega, a = state()
    x = np.r_[a, np.zeros(132)]
    u, mu, L, D, _ = background(6.)
    z = np.sqrt(6.)*u
    h = H(1, zero).real
    w = eigvalsh(h)
    vacuum, rotor = min(abs(w)), min(abs(w-omega))
    assert vacuum > .01 and rotor > .08
    B = h+L
    assert np.linalg.norm(B@z) < 1e-12
    gap, second = eigvalsh(B+D)[0], eigvalsh(B)[1]
    assert gap > .09 and second > .6
    beta = stiffness(u, B)
    # Integrate the native contact excess over one relative phase cycle.
    def average(v, n):
        return np.mean([force(z+np.exp(2j*np.pi*j/n)*v) for j in range(n)], axis=0)-force(z)
    assert np.max(abs(z[pairs])+abs(x[pairs])) < 1
    s = average(x, 128)
    np.testing.assert_allclose(s, average(x, 64), atol=2e-15, rtol=0)
    np.testing.assert_allclose(s.conj(), average(x.conj(), 128), atol=2e-15, rtol=0)
    np.testing.assert_allclose(average(x*0, 64), 0, atol=2e-15)
    assert np.linalg.norm(s.imag) > .01
    assert max(abs((u[pairs]*s.imag[pairs]).sum(axis=1))) < 1e-15
    # Check the full two-site engine force including all linear terms.
    wave = z[:, None]+x[:, None]*np.exp(2j*np.pi*np.arange(128)/128)
    actual = (native(wave, h, pairs)-mu*wave).mean(axis=1)
    np.testing.assert_allclose(actual, s, atol=1e-13, rtol=0)

    def response(k, direction):
        m = H(1, k*direction/np.linalg.norm(direction))+L
        dx = solve(m+D, -s.real, assume_a='pos')
        dy, test = solve(m, np.column_stack([-s.imag, u]), assume_a='pos').T
        amp, phase = np.linalg.norm(dx), np.linalg.norm(dy)
        return dict(k=k, amplitude=amp, phase=phase, scaled=k*k*np.hypot(amp, phase),
                    control=k*k*(u@test).real)

    rays = [*np.eye(3), np.array([1., 2., 3.])]
    checks = []
    for direction in rays:
        rows = [response(k, direction) for k in (.1, .01, .002, .001)]
        r, t = rows[-2:]
        assert abs(t['control']*beta-1) < 2e-6
        assert abs(t['scaled']/r['scaled']-.25) < 2e-6
        assert t['phase'] < .001 and t['amplitude'] < .25
        checks.append(rows)
    return dict(beta=beta, control=1/beta, amplitudeGap=gap, phaseGap=second,
                vacuumGap=vacuum, rotorGap=rotor, amplitudeNorm=np.linalg.norm(s.real),
                phaseNorm=np.linalg.norm(s.imag), overlap=u@s.imag,
                rows=checks[0], release=release(a, z, mu, L))


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
