"""Free B0 phase launches, relative energy and matched moving probes."""
import json
import numpy as np
from scipy.sparse import diags, eye
from scipy.sparse.linalg import eigsh, splu
from field25 import ball, carrier, run
from probe25 import solve, TIMES
from singer27 import chi, readout

POWER = .5268176211
LOWER = .03


def launches():
    Q = readout()[0]
    a = Q.T@carrier()[0][0, 64:128]/np.sqrt(6)
    # Keep the five translation-invariant contrasts, remove solver noise.
    keep = np.array([7, 9, 14, 15, 18])
    np.testing.assert_array_equal(np.flatnonzero(abs(a)>1e-13), keep)
    p = Q[:, keep]@a[keep]/np.linalg.norm(a[keep])
    s = chi/np.sqrt(24)
    np.testing.assert_allclose(s, (Q[:, 9]-Q[:, 18])/np.sqrt(2), atol=1e-15)
    np.testing.assert_allclose([s@p, p@p, s@s], [0, 1, 1], atol=2e-14)
    seeds = {}
    for key, w in [('signed', s), ('pole', p), ('mixed', (p+s)/np.sqrt(2))]:
        v = np.zeros(132, complex)
        v[64:128] = 1j*np.sqrt(POWER)*w
        np.testing.assert_allclose(np.vdot(v, v), POWER, atol=1e-14)
        np.testing.assert_allclose(Q[:, keep]@(Q[:, keep].T@w), w, atol=1e-14)
        seeds[key] = v
    return seeds


def phase_matrix(h, pairs, z, mu):
    r = np.linalg.norm(z[pairs], axis=1)/np.sqrt(2)
    f = r/(1-r)
    diag = np.full(len(z), -mu)
    diag[pairs] += f[:, None]
    B = h+diags(diag)
    assert abs(B-B.T).max() < 1e-14
    gap = eigsh(B, k=1, which='SA', return_eigenvectors=False,
                v0=z/np.linalg.norm(z), tol=1e-11)[0]
    # Positive pivots of a symmetric elimination at a lower threshold.
    lu = splu((B-LOWER*eye(len(z))).tocsc(), permc_spec='MMD_AT_PLUS_A',
              diag_pivot_thresh=0., options=dict(SymmetricMode=True, Equil=False))
    np.testing.assert_array_equal(lu.perm_r, lu.perm_c)
    pivots = lu.U.diagonal()
    diff = abs(lu.U-diags(pivots)@lu.L.T).max()
    assert diff < 1e-11 and pivots.min() > 0 and gap > LOWER

    def energy(v):
        def work(r):
            return 4*(-np.log1p(-r)-r-r*r/2)
        u = np.linalg.norm((z+v)[pairs], axis=1)/np.sqrt(2)
        remainder = work(u)-work(r)-2*f*(u*u-r*r)
        assert remainder.min() > -1e-13
        return np.vdot(v, B@v).real+remainder.sum()

    return dict(gap=gap, minPivot=pivots.min(), symmetryError=diff), energy


def experiment(depth):
    xyz, _, h, pairs, z, mu = ball(depth)
    info, energy = phase_matrix(h, pairs, z, mu)
    ref = solve(depth, False, reflected=True)
    mismatch = abs(ref[:, :4, ::2]-ref[:, :4, 1::2]).max()
    assert mismatch < 1e-10
    rows = {}
    for key, v in launches().items():
        # The exterior perturbation is zero. No impulse after time zero.
        v0 = np.pad(v, (0, len(z)-len(v)))
        e = energy(v0)
        data = run(depth, v, end=8., stride=.25)
        assert data['error'] < 1e-7
        Q, S, J = [np.asarray(data[k])[:, ::4] for k in ('power', 'source', 'flux')]
        assert Q[-1].max() < e/LOWER and not J[-1].any()
        live = solve(depth, True, profile=v0, reflected=True)
        d = live-ref
        stencil = abs(d[:, 3]-d[:, 4]).max()
        assert stencil < 1e-7
        if key == 'pole':
            assert abs(d[:, 3, ::2]-d[:, 3, 1::2]).max() < 1e-10
        if key == 'mixed':
            assert d[7, 3, 0]+.001 < d[7, 3, 1] < 0 < d[7, 3, 3] < d[7, 3, 2]
        rows[key] = dict(energy=e, powerBound=e/LOWER, balanceError=data['error'],
                         peak=data['peak'], stencilError=stencil, power=Q.tolist(),
                         meanSource=np.diff(S).tolist(), meanOutflow=np.diff(J).tolist(),
                         excess=d[:, 3].tolist(), velocityShift=d[:, 1].tolist())
    return dict(depth=depth, cells=len(xyz), matrix=info, controlMismatch=mismatch,
                controlAcceleration=ref[:, 3].tolist(), rows=rows)


def metadata():
    small, large = experiment(3), experiment(4)
    checks = {}
    for key, row in large['rows'].items():
        other = small['rows'][key]
        acc = abs(np.asarray(row['excess'])-other['excess']).max()
        source = abs(np.asarray(row['meanSource'][-1])-other['meanSource'][-1]).max()
        assert acc < 2e-6 and source < .0001
        checks[key] = dict(maxAccelerationChange=acc, maxNetSourceChange=source)
    return dict(power=POWER, lower=LOWER, probes=['flip3', 'flip2', 'flip3_90', 'flip2_90'],
                times=TIMES.tolist(), windowEdges=list(range(9)),
                small=small, large=large, checks=checks)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
