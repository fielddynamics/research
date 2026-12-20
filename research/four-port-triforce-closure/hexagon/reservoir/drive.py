"""Gaussian drive and finite energy controls. Double precision."""
import numpy as np
from scipy.linalg import solve_discrete_lyapunov
from scipy.optimize import brentq
from scipy.special import hyp1f1
from verify import m, A, sectors


def array(a):
    return np.array(a, dtype=float)


def drive():
    T = array(m.T)
    I = np.eye(21)
    H = array(A) @ np.array([[0, 2], [1, -1], [-1, -1]])/np.sqrt([2, 6])
    assert np.allclose(H.T @ H, np.eye(2))
    assert np.isclose(np.linalg.norm(T, 2), 5/9)
    blocks = [array(m.restrict(a)) for a in sectors()]
    print("drive             probe eigenvalues        normalized variance")
    for name, Q in [("two", blocks[2]), ("three", blocks[3]),
                    ("circulating", blocks[2]+blocks[3]),
                    ("white", I), ("balanced", I-T@T.T)]:
        assert np.linalg.eigvalsh(Q).min() > -1e-12
        cov = solve_discrete_lyapunov(T, Q)
        assert np.linalg.norm(cov-T@cov@T.T-Q) < 1e-11
        vals = np.linalg.eigvalsh(H.T @ cov @ H)
        assert vals[0] > 0
        var = 2*sum(vals**2)/sum(vals)**2
        print(f"{name:14} {vals[0]:.10f} {vals[1]:.10f}  {var:.10f}")
        if name == "balanced":
            assert np.allclose(cov, I) and abs(var-1) < 1e-12
        else:
            assert var > 1+1e-9


def sphere():
    print("dimension rank variance    tilt(1/2)   cost(1/2)   scaled cost")
    for n, r in [(64, 2), (63, 2), (21, 2), (14, 2), (21, 14)]:
        def moment(t, j):
            return hyp1f1(r/2+j, n/2+j, -t*n/r)
        t = brentq(lambda t: moment(t, 1)/moment(t, 0)-0.5, 0, 100)
        var = 2*(n-r)/(r*(n+2))
        cost = -t/2-np.log(moment(t, 0))
        assert abs(moment(t, 1)/moment(t, 0)-0.5) < 1e-10
        assert abs(var*cost-(np.log(2)-0.5)) > 1e-5
        print(f"{n:5} {r:6} {var:.9f} {t:.9f} {cost:.9f} {var*cost:.9f}")


if __name__ == "__main__":
    drive()
    sphere()
