"""Reflected moving probes of a stationary localized vacuum vortex."""
import json
import numpy as np
from scipy.sparse import block_diag, coo_matrix, diags, bmat
from scipy.sparse.linalg import expm_multiply
import bound25
from probe25 import packets
from tree21 import lattice, force

TIMES = np.sort(np.r_[np.arange(21)/10, np.arange(1695, 1700)/1000])
NAMES = ['flip3', 'flip2', 'flip3_90', 'flip2_90', 'flip3_mix', 'flip2_mix']


def maximum(a):
    return float(np.max(np.abs(a)))


def generator(h, pairs, x, mu):
    """Real Jacobian of the rotating-frame ODE, including the contact Hessian."""
    n = len(x)
    r = np.sqrt(np.mean(abs(x[pairs])**2, axis=1))
    assert r.max() < 1
    f = np.full(n, -float(mu))
    f[pairs] += (r/(1-r))[:, None]
    k = h+diags(f)
    ids = np.hstack([pairs, n+pairs])
    a = np.r_[x.real, x.imag][ids]
    g = 1/(2*np.where(r, r, 1)*(1-r)**2)
    v = (a[:, :, None]*a[:, None, :])*g[:, None, None]
    row, col = np.broadcast_arrays(ids[:, :, None], ids[:, None, :])
    radial = coo_matrix((v.ravel(), (row.ravel(), col.ravel())), shape=(2*n, 2*n))
    radial.eliminate_zeros()
    m = block_diag((k, k), format='csr')+radial
    return bmat([[m[n:]], [-m[:n]]], format='csr')


def read(axis, a, w):
    """Columnwise moments and derivatives, followed by the two phase mixtures."""
    def complexify(v):
        u, s = np.split(v, 2)
        return u+1j*s
    dw = a@w
    w, dw, ddw = map(complexify, (w, dw, a@dw))
    q = np.stack([abs(w)**2, 2*(w.conj()*dw).real,
                  2*(abs(dw)**2+(w.conj()*ddw).real)])
    def mix(b):
        return np.hstack([b, (b[:, :2]+b[:, 2:])/2])
    n, dn, ddn = mix(q.sum(axis=1))
    m, dm, ddm = mix(axis@q)
    pos = m/n
    vel = (dm-pos*dn)/n
    acc = (ddm-pos*ddn-2*vel*dn)/n
    return np.stack([pos, vel, acc, n])


def run(depth, mu=10.):
    xyz, _, h, pairs = lattice(depth)
    axis = np.repeat(xyz@xyz[5]/np.sqrt(8), 132)
    x, _, _ = bound25.solve(depth, mu)
    residual = np.linalg.norm(force(x[:, None], h, pairs)[:, 0]-mu*x)
    assert residual < 1e-9
    p = packets(h, pairs, np.zeros_like(x), reflected=True)
    y = np.vstack([p.real, p.imag])
    a = generator(h, pairs, x, mu)
    b = generator(h, pairs, np.zeros_like(x), mu)
    # Check the real Jacobian with the native force on all four launches.
    eps = 1e-7
    def perturbed(s):
        return force(x[:, None]+s*p, h, pairs)
    fd = -1j*((perturbed(eps)-perturbed(-eps))/(2*eps)-mu*p)
    derivative = maximum(a@y-np.vstack([fd.real, fd.imag]))
    assert derivative < 1e-7

    def evolve(matrix):
        series = expm_multiply(matrix, y, start=0, stop=2, num=21)
        data = np.stack([read(axis, matrix, s) for s in series])
        scan = expm_multiply(-matrix, series[17], start=0, stop=.005, num=6)
        fine = np.stack([read(axis, matrix, s) for s in scan[:0:-1]])
        np.testing.assert_allclose(data[0, 0], 3/np.sqrt(2))
        np.testing.assert_allclose(data[0, 1, ::2], data[0, 1, 1::2], atol=1e-12, rtol=0)
        return np.vstack([data[:17], fine, data[17:]])
    live, free = evolve(a), evolve(b)
    symmetry = maximum(free-free[:, :, :1])
    assert symmetry < 1e-10
    diff = live-free
    stencil = np.array([1, -8, 0, 8, -1])@diff[17:22, 1]/.012
    error = maximum(stencil-diff[19, 2])
    assert error < 1e-6
    return live, free, dict(depth=depth, cells=len(xyz), residual=float(residual),
                            symmetry=symmetry, derivative=derivative, stencil=error)


def metadata():
    runs = [run(d) for d in (2, 3, 4)]
    small, medium, large = [u-v for u, v, _ in runs]
    live, free, _ = runs[-1]
    checks = dict(balls=[s for _, _, s in runs],
                  depth23=maximum(small[:, 2]-medium[:, 2]),
                  depth34=maximum(medium[:, 2]-large[:, 2]))
    assert checks['depth34'] < .001
    for diff in (medium, large):
        assert np.array_equal(np.sign(diff[8, 2, :4]), [-1, 1, 1, -1])
        assert np.array_equal(np.sign(diff[19, 2, 4:]), [1, -1])
    rows = [dict(t=float(t), acc=d[2].tolist(), live=u[2].tolist(), ref=v[2].tolist(),
                 delta=d[0].tolist(), vel=d[1].tolist(), power=u[3].tolist())
            for t, d, u, v in zip(TIMES, large, live, free)]
    def integral(diff):
        return (diff[-1, 1]-diff[0, 1]).tolist()
    return dict(mu=10., depth=4, names=NAMES, rows=rows, checks=checks,
                integral=integral(large), integral3=integral(medium),
                initialVelocity=live[0, 1].tolist(), scan3=medium[17:22, 2, 4:].tolist())


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
