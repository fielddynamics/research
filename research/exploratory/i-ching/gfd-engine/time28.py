"""TIME current returns and phase periods on the resolved pair. See TIME28.md."""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import svdvals
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply
from rotor27 import IN, OUT, MU, cyclic_carrier
from singer27 import readout
from vortex17 import h, carrier, tangent, shift, loop, tail, pairs

Q = readout()[0]
X = np.zeros((264, 21))
X[IN] = Q
W = -2*h[loop, tail]
H = csr_matrix(h - MU*np.eye(264))


def current(z):
    return W @ (z[loop].conj()*z[tail]).imag


def gain(k):
    s = svdvals(k)
    log = 2*np.log10(s).sum()
    assert s[-1] > 1e-11
    assert abs(log-2*np.linalg.slogdet(k)[1]/np.log(10)) < 1e-6
    return dict(mean=np.mean(s*s), geometric=10**(log/21), logVolume=log)


def phases(z):
    rows = []
    for mu in (10, 12, 15, 20, 24, 30):
        state = z if mu == MU else carrier(mu)
        assert np.linalg.norm(h@state+(shift(state)[1]-mu)*state) < 1e-10
        j = tangent(state, mu)
        g = csr_matrix(np.vstack((j[264:], -j[:264])))
        for n in ([1, 2, 3] if mu == MU else [1]):
            t = n*2*np.pi/mu
            u = expm_multiply(t*g, np.vstack((X, np.zeros_like(X))))
            k = Q.T@(u[:264][OUT]+1j*u[264:][OUT])
            rows.append(dict(mu=mu, turns=n, t=t, current=current(state), **gain(k)))
    return rows


def release(z, probes, tol, step):
    """Integrate the free field and the real differential until a directed return."""
    def rhs(t, y):
        field = y.reshape(264, -1)
        v = field[pairs]
        b = v[:, :, :1]
        r = np.sqrt(np.mean(abs(b)**2, axis=1))
        assert r.max() < 1
        out = H@field
        local = v*(r/(1-r))[:, None, :]
        if v.shape[2] > 1:
            dr = np.sum((b.conj()*v[:, :, 1:]).real, axis=1)
            dr /= np.where(r > 0, 2*r, 1)
            local[:, :, 1:] += b*(dr/(1-r)**2)[:, None, :]
        out[pairs] += local
        return -1j*out.ravel()

    initial = np.column_stack((z, probes)).ravel()
    def event(t, y):
        return current(y.reshape(264, -1)[:, 0])-current(z)
    def slope(t, y):
        v = y.reshape(264, -1)[:, 0]
        d = rhs(t, y).reshape(264, -1)[:, 0]
        return W@(d[loop].conj()*v[tail]+v[loop].conj()*d[tail]).imag
    event.direction = np.sign(slope(0, initial))
    assert event.direction != 0
    event.terminal = 2  # The launch itself is the first zero.
    sol = solve_ivp(rhs, (0, 2), initial, method='DOP853', rtol=tol, atol=tol*.001,
                    events=event, max_step=step)
    assert sol.status == 1 and sol.t_events[0][0] == 0
    t = sol.t[-1]
    end = sol.y[:, -1]
    ds = slope(t, end)
    assert ds*event.direction > .1
    field = end.reshape(264, -1)
    assert abs(np.linalg.norm(z)-np.linalg.norm(field[:, 0])) < 1e-9
    assert abs(current(field[:, 0])-current(z)) < 1e-11
    # Cyclic symmetry kills the first variation of the scalar ring current.
    if probes.shape[1]:
        v, u = field[:, :1], field[:, 1:]
        dj = W@(u[loop].conj()*v[tail]+v[loop].conj()*u[tail]).imag
        assert np.linalg.norm(dj) < 1e-10
    return t, ds, Q.T@field[OUT]


def modulation(z, scale):
    state = scale*z
    probes = np.column_stack((X, 1j*X))
    t, ds, v = release(state, probes, 2e-11, .01)
    k = v[:, 1:22]
    assert np.linalg.norm(v[:, 0]) < 1e-11
    assert np.linalg.norm(v[:, 22:]-1j*k) < 1e-10
    tc, _, vc = release(state, X, 2e-9, .02)
    assert abs(t-tc) < 1e-8
    assert abs(gain(vc[:, 1:])['logVolume']-gain(k)['logVolume']) < 1e-7

    # Each perturbed launch triggers its own event in the full nonlinear system.
    a = np.exp(2j*np.pi*np.arange(21)/21)/np.sqrt(21)
    def sample(e):
        return release(state+e*(X@a), X[:, :0], 1e-12, .01)[2][:, 0]
    eps = 1e-5
    numerical = (sample(eps)-sample(-eps))/(2*eps)
    error = np.linalg.norm(numerical-k@a)/np.linalg.norm(k@a)
    assert error < 1e-6
    return dict(scale=scale, t=t, current=current(state), slope=ds,
                finiteDifferenceError=error, **gain(k))


def metadata():
    z = cyclic_carrier(Q)[0]
    rows = phases(z)
    returns = [modulation(z, s) for s in (.99, 1.01)]
    alpha = 1/137.035999177
    for row in rows + returns:
        row['ratio'] = (row['geometric']/alpha)**21
    return dict(alpha=alpha, phase=rows, returns=returns)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
