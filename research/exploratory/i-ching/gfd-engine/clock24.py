"""Isolated transfer peaks at fixed power, with rotating-frame reciprocity check."""
import json
import numpy as np
from scipy.linalg import eigh, expm
from observer19 import clocks, probe, contacts
from clock22 import FLIPS, initial_coefficients
from oscillator23 import G, BASE, V, CIRC, lift
from state24 import state, POWER
from records19 import lattice, force, chi

CONFIGS = tuple((0, i) for i in FLIPS)


def read(x=None, **kwargs):
    out = clocks(None, depth=0, configs=CONFIGS, background=x, **kwargs)
    return np.array([[r['t'], r['power']] for r in out]).T


def rotating_check(x, omega, times, peaks):
    """Independent propagation of the isolated real tangent flow at measured peaks."""
    _, _, h, pairs = lattice(0)
    swap = np.r_[64:128, :64, 128:132]
    sign = np.r_[np.ones(129), -np.ones(3)]
    np.testing.assert_equal(x[swap]*sign, x)
    H = h.toarray()
    np.testing.assert_equal(H[swap][:, swap]*sign*sign[:, None], H)
    assert {tuple(sorted(a)) for a in pairs} == {tuple(sorted(a)) for a in swap[pairs]}
    J = np.kron([[0, 1], [-1, 0]], np.eye(132))
    K = np.kron(np.eye(2), H - omega*np.eye(132))
    for p in pairs:
        r = np.linalg.norm(x[p])/np.sqrt(2)
        if r:
            v = np.r_[x[p].real, x[p].imag]
            idx = np.r_[p, p+132]
            K[np.ix_(idx, idx)] += (r*np.eye(4) + np.outer(v, v)/(2*r*(1-r)))/(1-r)
    A = J @ K
    np.testing.assert_allclose(A.T@J + J@A, 0., atol=1e-14)
    err = 0.
    for j, i in enumerate(FLIPS):
        basis = np.kron(np.eye(2), np.r_[probe(i), np.zeros(68)][:, None])
        target = np.roll(basis, 64, axis=0)
        E = expm(times[j]*A)
        M = basis.T @ E @ target
        dM = basis.T @ A @ E @ target
        ddM = basis.T @ A @ A @ E @ target
        assert (dM*dM+M*ddM).sum() < 0
        err = max(err, abs((M*dM).sum()), abs((M*M).sum()/2 - peaks[j]))
        np.testing.assert_allclose(M, target.T @ E @ basis, atol=2e-13)
    assert err < 1e-8
    return float(err)


def metadata():
    omega, rotor = state()
    _, _, h, pairs = lattice(0)
    assert np.linalg.norm(force(rotor[:, None], h, pairs)[:, 0]-omega*rotor) < 2e-14
    shell = np.sqrt(POWER/48)*np.r_[chi, chi, np.zeros(4)]
    np.testing.assert_allclose(force(shell[:, None], h, pairs)[:, 0],
                               shell/(1-np.sqrt(POWER/48)), atol=1e-14)
    archive = lift(np.sqrt(POWER)*eigh(G@(BASE+V), G)[1][:, 0], CIRC)
    curvature = initial_coefficients()
    probes = np.array([probe(i) for i in FLIPS])
    np.testing.assert_allclose(np.diag(probes@h[:64, 64:128]@probes.T)**2,
                               curvature, atol=1e-14, rtol=0)
    assert (pairs[:, 0]//64 == pairs[:, 1]//64).all()
    vac, _ = read()
    np.testing.assert_allclose(vac[0], np.pi/4, atol=1e-10, rtol=0)
    assert np.ptp(vac[1:]) < 1e-11
    rows = []
    for name, x in [('rotor', rotor), ('reverse', rotor.conj()),
                    ('archive', archive), ('shell', shell)]:
        assert abs(np.vdot(x, x)-POWER) < 1e-13
        times, peaks = read(x)
        ppm = (1-vac/times)*1e6
        rows.append(dict(name=name, t=times.tolist(), peak=peaks.tolist(),
                         ppm=ppm.tolist(), mean=float(ppm[1:].mean()),
                         sd=float(ppm[1:].std()), floor=float(np.ptp(ppm)/2)))
    first = rows[0]
    rotating_error = rotating_check(rotor, omega, first['t'], first['peak'])
    rev = np.max(abs(np.subtract(first['ppm'], rows[1]['ppm'])))
    shifted, _ = read(rotor*np.exp(.713j), rtol=1e-11)
    gauge = np.max(abs((1-vac/shifted)*1e6 - first['ppm']))
    control, _ = read(rotor, g=0)
    off = np.max(abs(1-vac/control))*1e6
    assert max(rev, gauge, off) < .001
    groups = contacts[:, 0] % 16
    expected = np.where(np.isin(groups, [1, 4, 11, 14]), 213.736557, 539.629257)
    np.testing.assert_allclose(first['ppm'], np.r_[-115.970185, expected], atol=.001, rtol=0)
    assert first['floor'] > 327 and min(rows[3]['ppm']) > 1000
    return dict(power=POWER, curvature=curvature.tolist(), flips=list(FLIPS),
                marks=[f'{n//4}{n%4}' for n in groups], vac=vac.tolist(), rows=rows,
                reverseError=rev, gaugeError=gauge, offError=off, rotatingError=rotating_error)


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
