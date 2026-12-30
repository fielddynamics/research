"""Matched moving tangent probes on a freely evolving localized core."""
import json
import numpy as np
from scipy.integrate import solve_ivp
from field25 import ball, excess
from records19 import chi, c, force
from throat25 import seed

NAMES = ['signed', 'flip2', 'signed90', 'flip2_90']
TIMES = np.arange(1, 11)/10


def packets(h, pairs, z, reflected=False):
    w = np.zeros((len(z), 4), complex)
    first = chi*(1-2*(c == 3)) if reflected else chi
    words = np.column_stack([first, chi*(1-2*(c == 2))])/np.sqrt(48)
    w[196:260, :2] = words
    w[660:724, :2] = 1j*words
    w[:, 2:] = 1j*w[:, :2]
    np.testing.assert_allclose(np.sum(abs(w)**2, axis=0), 1)
    np.testing.assert_allclose(np.sum(w.conj()*(h@w), axis=0), 3)
    assert np.max(abs((z[pairs, None]*w[pairs]).sum(axis=1))) < 1e-13
    return w


def read(axis, w, dw):
    q = abs(w)**2
    dq = 2*(w.conj()*dw).real
    n = q.sum(axis=0)
    pos = axis@q/n
    vel = (axis@dq-pos*dq.sum(axis=0))/n
    return np.stack([pos, vel, n])


def acceleration(axis, h, mu, pairs, z, y, dy):
    """Use the time derivative of DN(z+v) w including the evolving background."""
    w, dw = y[:, 1:], dy[:, 1:]
    a, da = z[pairs]+y[pairs, 0], dy[pairs, 0]
    b, db = w[pairs], dw[pairs]
    r = np.sqrt(np.mean(abs(a)**2, axis=1))
    assert np.min(r) > 0
    dr = (a.conj()*da).real.sum(axis=1)/(2*r)
    f = r/(1-r)
    df = dr/(1-r)**2
    g = 1/(2*r*(1-r)**2)
    dg = g*dr*(2/(1-r)-1/r)
    a, da = a[:, :, None], da[:, :, None]
    proj = (a.conj()*b).real.sum(axis=1)
    dproj = (da.conj()*b+a.conj()*db).real.sum(axis=1)
    ddw = h@dw-mu*dw
    ddw[pairs] += (f[:, None, None]*db+df[:, None, None]*b
                   + da*(g[:, None]*proj)[:, None, :]
                   + a*(dg[:, None]*proj+g[:, None]*dproj)[:, None, :])
    ddw *= -1j
    x, vel, n = read(axis, w, dw)
    dn = 2*(w.conj()*dw).real.sum(axis=0)
    ddq = 2*(abs(dw)**2+(w.conj()*ddw).real)
    return (axis@ddq-x*ddq.sum(axis=0)-2*vel*dn)/n


def solve(depth, core, dt=.002, rtol=1e-10, times=TIMES, epsilon=None, reflected=False, profile=None):
    xyz, _, h, pairs, z, mu = ball(depth)
    p = packets(h, pairs, z, reflected)
    axis = np.repeat(xyz@xyz[5]/np.sqrt(8), 132)
    v = np.zeros(len(z), complex)
    if core:
        if profile is None:
            v[:132] = seed()
        else:
            v[:] = profile
    zp = z[pairs]
    nz = excess(zp)

    def tangent(y):
        f = h@y-mu*y
        a = zp+y[pairs, 0]
        b = y[pairs, 1:]
        r = np.sqrt(np.mean(abs(a)**2, axis=1))
        assert r.max() < 1
        fac = r[:, None]/(1-r[:, None])
        f[pairs, 0] += fac*a-nz
        proj = (a.conj()[:, :, None]*b).real.sum(axis=1)
        df = proj/(2*np.where(r, r, 1)*(1-r)**2)[:, None]
        f[pairs, 1:] += fac[:, :, None]*b+a[:, :, None]*df[:, None, :]
        return -1j*f

    if epsilon is None:
        y0 = np.column_stack([v, p])
        rhs = tangent
        def probe(y):
            return y[:, 1:]
    else:
        # Independent nonlinear solutions with opposite weak launches.
        y0 = v[:, None]+epsilon*np.hstack([p, -p])
        base = z[:, None]
        baseline = force(base, h, pairs)
        def rhs(y):
            return -1j*(force(base+y, h, pairs)-baseline-mu*y)
        def probe(y):
            a, b = np.hsplit(y, 2)
            return (a-b)/(2*epsilon)

    def measure(y):
        return read(axis, probe(y), probe(rhs(y)))
    start = measure(y0)
    np.testing.assert_allclose(start[0], 3/np.sqrt(2))
    if profile is None or not core:
        np.testing.assert_allclose(start[1], -np.sqrt(2)/6, atol=1e-10)
    grid = (times[:, None]+dt*np.arange(-2, 3)).ravel()
    sol = solve_ivp(lambda t, y: rhs(y.reshape(y0.shape)).ravel(), (0, grid[-1]),
                    y0.ravel(), method='DOP853', t_eval=grid, rtol=rtol, atol=rtol*.001)
    assert sol.success
    data = np.stack([measure(y.reshape(y0.shape)) for y in sol.y.T])
    data = data.reshape(len(times), 5, 3, len(NAMES))
    acc = np.array([1, -8, 0, 8, -1])@data[:, :, 1]/(12*dt)
    if epsilon is None:
        states = sol.y.T[2::5].reshape(-1, *y0.shape)
        direct = np.stack([acceleration(axis, h, mu, pairs, z, y, tangent(y))
                           for y in states])
    else:
        direct = acc
    return np.concatenate([data[:, 2], direct[:, None], acc[:, None]], axis=1)


def compare(depth, **kwargs):
    ref = solve(depth, False, **kwargs)
    live = solve(depth, True, **kwargs)
    return live, ref, live-ref


def metadata():
    live, ref, d = compare(4)
    medium = compare(3)[2]
    small = compare(2)[2]
    sharp = compare(2, dt=.001, rtol=2e-12)[2]
    nonlinear = compare(2, times=TIMES[:5], epsilon=1e-4, rtol=2e-12)[2]
    def err(a):
        return float(np.max(abs(a)))
    checks = dict(depth23=err(small[:, 3]-medium[:, 3]),
                  depth34=err(medium[:, 3]-d[:, 3]),
                  stencil=err(d[:, 3]-d[:, 4]),
                  refinement=err(small[:, 3]-sharp[:, 3]),
                  halfSpacing=err(sharp[:, 4]-sharp[:, 3]),
                  opposite=err(nonlinear[:, 3]-small[:5, 3]))
    assert checks['depth34'] < 1e-6
    assert max(checks[k] for k in ['stencil', 'refinement', 'halfSpacing', 'opposite']) < 1e-7
    assert np.array_equal(np.sign(d[3, 3]), [1, -1, -1, 1])
    assert np.array_equal(np.sign(d[4, 3]), [-1, 1, 1, -1])
    # Exchange labels 2 and 3, fixing the flight axis and both launch sites.
    _, free, contrast = compare(4, reflected=True)
    symmetry = err(free[:, :4, ::2]-free[:, :4, 1::2])
    assert symmetry < 1e-10
    assert err(contrast[:, 3, 1::2]-d[:, 3, 1::2]) < 1e-8
    assert np.array_equal(np.sign(contrast[3, 3]), [1, -1, -1, 1])
    reflection = dict(names=['flip3', 'flip2', 'flip3_90', 'flip2_90'],
                      depth=4, carrierError=symmetry,
                      rows=[dict(t=float(t), acc=row.tolist()) for t, row in zip(TIMES, contrast[:, 3])])
    rows = []
    for t, a, b, delta in zip(TIMES, live, ref, d):
        rows.append(dict(t=float(t), acc=delta[3].tolist(), live=a[3].tolist(),
                         ref=b[3].tolist(), delta=delta[0].tolist(), vel=delta[1].tolist(),
                         power=a[2].tolist(), refPower=b[2].tolist()))
    return dict(names=NAMES, depth=4, cells=83, position=float(3/np.sqrt(2)),
                speed=float(-np.sqrt(2)/6), checks=checks, rows=rows, reflection=reflection)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
