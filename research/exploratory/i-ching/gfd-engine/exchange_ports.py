"""Can a geodesic chamber exchange survive an open bond? See EXCHANGE_PORTS.md."""
import json

import numpy as np
from scipy.sparse import csr_matrix
import sympy as sp

from memory_audit import js, matrix
from ranks import integer_matrix, lower_bound
from reference.gfd64.model import chi


def pair(port, law):
    """Independent integer geometry and a direct JavaScript port check."""
    h = matrix(port, law)
    cfg = json.dumps(dict(count=2, port=port, interface=law, seed="transfer"))
    v, j, ptr, power = js("""
    const {Engine}=require('./engine')
    const e=new Engine("""+cfg+""")
    const {v,j,ptr}=e.H
    e.step(.001)
    const m=e.measure()
    console.log(JSON.stringify([[...v],[...j],[...ptr],m.cells[1]/m.norm]))
    """)
    np.testing.assert_array_equal(csr_matrix((v, j, ptr), shape=h.shape).toarray(), h)
    if law == "resolved":
        assert abs(power / (.001**4/9) - 1) < .0001
    else:
        assert power < 1e-26
    assert np.array_equal(36*h, (36*h).astype(int))
    return (36*h).astype(int)


def chamber(h, resolved):
    ia, ib, io = np.r_[0:64, 132:196], np.r_[64:128, 196:260], np.r_[128:132, 260:264]
    a, b = h[np.ix_(ia, ia)], h[np.ix_(ib, ib)]
    p, q = h[np.ix_(io, ia)], h[np.ix_(io, ib)]
    v = h[np.ix_(ia, ib)]
    weights = v[:64, 64:]
    x = np.vstack([q, p@v, a@v-v@b])
    y = np.vstack([x@np.linalg.matrix_power(b, j) for j in range(4)])
    rank = lower_bound(integer_matrix(y))
    candidates = np.kron(np.eye(2, dtype=int), chi[:, None].astype(int))
    profiles = candidates[:, :1 if resolved else 2]
    assert rank + profiles.shape[1] == 128 and not np.any(y@profiles)
    for m in (a,b):
        assert np.array_equal(m@profiles, 108*profiles)
    assert np.array_equal(v@profiles, -72*profiles)
    leakage = weights.T@candidates[:64, 0]
    assert leakage@leakage == (3456 if resolved else 0)
    reverse = (v.T+72*np.eye(128, dtype=int))@profiles
    assert np.array_equal(reverse[:64], np.zeros_like(reverse[:64]))
    assert reverse[:, 0]@reverse[:, 0] == leakage@leakage
    assert np.array_equal(v.T@v@profiles, 72**2*profiles) == (not resolved)
    return rank


def whole_cell(h):
    a, v = h[:132, :132], h[:132, 132:]
    assert np.array_equal(a, h[132:, 132:])
    port = v[np.ix_(v.any(axis=1), v.any(axis=0))]
    rank = sp.Matrix(port).rank()
    assert lower_bound(integer_matrix((a@v-v@a)@v.T)) == rank
    return rank


def run():
    for port in range(4):
        for law in ("resolved", "uniform"):
            h = pair(port, law)
            r, d = chamber(h, law == "resolved"), whole_cell(h)
            assert (r, d) == ((127, 13) if law == "resolved" else (126, 4))
            print(f"port {port} {law:8s}  chamber constraints {r}/128  "
                  f"cell exclusion {d}/{d}")


if __name__ == "__main__":
    run()
