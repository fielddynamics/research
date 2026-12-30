"""Local release of a cropped circulating periodic solution. See THROAT25.md."""
import numpy as np
import vortex17
import state24
from scipy.integrate import solve_ivp
from tree21 import lattice, force, budgets
from swirl import loop, tail


def seed():
    """Site zero only, pinned at the first carrier anchor, at state24.POWER."""
    z = vortex17.carrier(10.)[:132].copy()
    a = z[vortex17.anchors[0]]
    return z * (a.conjugate()/abs(a)) * (np.sqrt(state24.POWER)/np.linalg.norm(z))


A, B, O = slice(0, 64), slice(64, 128), slice(128, 132)
H = lattice(0)[2].toarray()
RING = state24.RING


def currents(z):
    """Outgoing signed currents on site 0. Keep inlet and outlet separate."""
    inlet = -2*((z[A].conj()@H[A, O])*z[O]).imag
    outlet = 2*((z[B].conj()@H[B, O])*z[O]).imag
    product = z[loop].conj()*z[tail]
    swirl = -2*H[loop, tail]*product.imag
    ring = -2*H[RING, np.roll(RING, -1)]*(z[RING].conj()*np.roll(z[RING], -1)).imag
    return dict(power=np.linalg.norm(z[:132])**2, originPower=np.linalg.norm(z[O])**2,
                inlet=inlet.sum(), outlet=outlet.sum(),
                direct=-2*np.vdot(z[A], H[A, B]@z[B]).imag,
                inletByChannel=inlet.tolist(), outletByChannel=outlet.tolist(),
                timeSum=swirl.sum(), timeMax=swirl.max(), timeMin=swirl.min(),
                winding=round(np.angle(product).sum()/(2*np.pi)), rotorSum=ring.sum())


def release(x, depth, duration, tol):
    _, _, h, pairs = lattice(depth)
    assert h[O, 132:].nnz == 0
    np.testing.assert_array_equal(h[:132, :132].toarray(), H)
    y = np.zeros(h.shape[0], complex)
    y[:132] = x

    def rhs(_, z):
        return -1j*force(z[:, None], h, pairs)[:, 0]

    def forward(_, z):
        a = -2*np.vdot(z[A], H[A, O]@z[O]).imag
        b = 2*np.vdot(z[B], H[B, O]@z[O]).imag
        return min(a, b)

    forward.direction = -1
    times = np.arange(100*duration+1)/100
    sol = solve_ivp(rhs, (0, duration), y, method='DOP853', t_eval=times,
                    events=forward, rtol=tol, atol=.001*tol, max_step=.04)
    assert sol.success
    power, energy, _ = budgets(sol.y[:, ::25], h, pairs)
    assert max(np.ptp(power), np.ptp(energy)) < 1e-8
    rows = []
    together = 0
    for i, (t, z) in enumerate(zip(times, sol.y.T, strict=True)):
        row = currents(z)
        together += int(min(row['inlet'], row['outlet']) > 1e-12 and row['timeMax'] < -1e-12)
        if i in (0, 1, 5, 10, 25, 50, 100, 200, 400, 800, 1200):
            delta = 2*np.vdot(z[O], rhs(t, z)[O]).real
            assert abs(delta - (row['inlet']-row['outlet'])) < 1e-13
            rows.append(dict(t=t, **row))
    return dict(depth=depth, duration=duration, tolerance=tol,
                powerRange=np.ptp(power), energyRange=np.ptp(energy),
                firstLoss=sol.t_events[0][0] if len(sol.t_events[0]) else None,
                simultaneous=together, samples=len(times), rows=rows)


def metadata():
    z = vortex17.carrier(10.)
    periodic = currents(z)
    residual = np.linalg.norm(vortex17.h@z + (vortex17.shift(z)[1]-10)*z)
    assert residual < 1e-10 and periodic['inlet'] > 2e-5
    assert abs(periodic['outlet']-periodic['inlet']) < 1e-13
    x = seed()
    a, b = currents(x), currents(x.conj())
    assert abs(a['power']-state24.POWER) < 1e-14 and x[70].real > 0 and x[70].imag == 0
    assert a['winding'] == -5 and a['timeMax'] < -6e-4
    np.testing.assert_allclose(a['inletByChannel'], a['outletByChannel'], atol=1e-14, rtol=0)
    assert min(a['inletByChannel'][1:]) > 9e-7
    for key in ('inlet', 'outlet', 'direct', 'timeSum', 'winding'):
        assert abs(a[key]+b[key]) < 1e-14
    control = state24.state()[1]
    c = currents(control)
    assert c['originPower'] == 0 and c['rotorSum'] < -.15
    launch = release(x, 2, 12, 2e-10)
    deeper = release(x, 3, 1, 2e-11)
    rotor = release(control, 2, 12, 2e-10)
    assert .0149 < launch['firstLoss'] < .015
    assert abs(launch['firstLoss']-deeper['firstLoss']) < 1e-8
    for run in (launch, deeper):
        assert run['rows'][1]['timeMax'] > 0 and run['rows'][2]['outlet'] < 0
    assert 1 < launch['simultaneous'] < launch['samples']
    assert rotor['rows'][1]['inlet'] > 0 and rotor['rows'][1]['outlet'] > 0
    return dict(periodic=dict(mu=10., residual=residual, site1Power=np.linalg.norm(z[132:])**2,
                              **periodic), seed=a, conjugate=b, control=c,
                release=launch, deeper=deeper, rotorRelease=rotor)


if __name__ == '__main__':
    import json
    print(json.dumps(metadata(), indent=2, allow_nan=False))
