"""Test the inherited polar sources and a separate face-mismatch feedback law."""
from pathlib import Path
import sys

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"test-58-quadrature-stability"))
from verify_stability import reduction, SWAP, Y, state, real
from verify_settlement import exact, sv, save, states, X, blocks
from solve_closure import PORTS, RECEIVER

R = sp.Matrix([1, 1, 1, 6])
W = {"filtered": R*R.T/54,
     "full": sp.Matrix([[0, 2, 2, 1], [2, 0, 2, 1], [2, 2, 0, 1], [1, 1, 1, 6]])/9}
P = sp.diag(1/sp.sqrt(3), 0, 1)[:, [0, 2]]
Y0 = sp.Matrix([1, 3, 0])/sp.sqrt(24)
G, A, C = map(exact, (sv.G, sv.A, sv.C))
L = P.T*G*(A-sp.eye(3))*P
B = P.T*G*C*Y0


def face(i, s):
    return [sv.outer[s, i, j] for j in range(4) if j != i]+[sv.inner[s, i]]


def feedback(name):
    mat = sp.zeros(33)
    for i in range(4):
        d = sp.zeros(4, 33)
        for s in range(2):
            for j, idx in enumerate(face(i, s)):
                d[j, idx] = (-1)**s
        mat += d.T*W[name]*d
    return mat


def main():
    assert np.array_equal(RECEIVER, np.array(R, int).ravel())
    f = sp.Matrix([[1/sp.sqrt(3), 0]]*3+[[0, 1]])
    assert f.T*W["filtered"]*f == B*B.T/4
    for name, w in W.items():
        assert np.array_equal(PORTS[name], np.array(w, float))
        k = feedback(name)
        assert k == k.T and k*blocks(1) == sp.zeros(33, 9)
        projected = P*(f.T*w*f)*P.T*G
        val = 0 if name == "filtered" else -sp.Rational(2, 9)
        projected += val*Y0*Y0.T*G
        assert k*blocks(-1) == 2*blocks(-1)*sp.kronecker_product(sp.eye(3), projected)
        a = w*R
        drive = sp.Matrix([a[0], 0, a[3]])
        assert drive.dot(G*Y0) == 0 and drive.dot(G*drive) > 0
    rows = []
    for name, w in PORTS.items():
        k = np.array(feedback(name), float)
        assert np.allclose(k@SWAP, SWAP@k)
        d = w@RECEIVER
        for mode, z in states():
            y = state(z, Y, np.pi/2)
            x = sv.embed(z)@X
            assert np.linalg.norm(k@x) < 1e-14
            source = sv.embed(z, True)@np.array([d[0], 0., d[3]])
            assert abs(np.vdot(y, source)) < 1e-14
            shift = np.vdot(y, k@y).real
            residual = np.linalg.norm(k@y-shift*y)
            assert abs(residual-(0 if name == "filtered" else 2/9)) < 1e-14
            rows.append(dict(port=name, orientation=mode, source_residual=float(np.linalg.norm(source)),
                             mismatch_residual=float(residual), mismatch_energy=round(float(shift), 12)+0.))
    save(HERE/"ports.csv", rows)
    print("Port projection, forcing and return identities verified.")


if __name__ == "__main__":
    main()
