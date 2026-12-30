"""Does the rotating family explain the four-leaf signal at the observed power?"""
import json
import numpy as np
from reference.gfd64.model import act
from state24 import state, basis
from tree21 import run, POWER
from gravity22 import RING, TOBS


def current(y):
    q = y[RING]
    return 4*(q.conj()*np.roll(q, -1)).imag.sum()/POWER


def project(x):
    n = np.vdot(x, x).real
    assert n > 1e-8
    _, rotor = state(n)
    modes = []
    for perm in ([0,1,2,3], [0,2,3,1], [0,3,1,2]):
        a = np.r_[np.tile(act(perm)@rotor[:64], 2), np.zeros(4)]
        modes.extend([a, a.conj()])
    M = np.array(modes).T / np.sqrt(n)
    # SVD also handles dependent orientations and nonorthogonal templates.
    def projection(M):
        u, s, _ = np.linalg.svd(M, full_matrices=False)
        r = u[:, s > 1e-10]
        return r @ (r.conj().T @ x), r.shape[1]
    bx = basis()
    sector, _ = projection(np.c_[bx, bx.conj()])
    pair, _ = projection(M[:, :2])
    span, rank = projection(M)
    q = lambda y: np.vdot(y, y).real/n
    assert q(pair) <= min(q(sector),q(span))+1e-12
    assert q(span) <= 1+1e-12
    return dict(power=n, pair=q(pair), sector=q(sector), allAxes=q(span), rank=rank,
                total=current(x), projected=current(pair), remainder=current(x-pair),
                interference=current(x)-current(pair)-current(x-pair), allCurrent=current(span))


def metadata():
    _, z = run(words=range(16), duration=TOBS)
    rows = [project(x) for x in z[-1, 0].T]
    assert rows[1]['total'] < 0 < rows[1]['projected']
    assert abs(rows[1]['total']+rows[2]['total']) < 1e-11
    assert abs(rows[5]['total']) < 1e-10 and rows[5]['pair'] > rows[1]['pair']
    _, zz = run(words=[1, 5, 7], duration=TOBS, rtol=2e-11)
    for j, i in enumerate((1, 5, 7)):
        check = project(zz[-1, 0, :, j])
        for k in check:
            assert abs(check[k]-rows[i][k]) < 1e-8
    return rows


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
