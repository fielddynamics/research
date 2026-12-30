"""Study 27. Compare Origin counts, quadratic forms and two-cell transfer."""
from fractions import Fraction as F
from math import factorial
import json

import numpy as np
from reference.gfd64.model import full, T
from transmission import matrix


def forms():
    h = (2 * full()).astype(int)
    assert np.array_equal(h, 2 * full())
    w = h[:128, 128:]
    gram = w.T @ w
    energy = -w.T @ h[:128, :128] @ w
    assert np.array_equal(gram, 32 * np.eye(4))
    assert np.array_equal(energy, np.diag([192, 64, 64, 64]))

    def traces(q):
        # Four separate columns, plus a common scalar copy in both reads.
        a, b = int(q[0, 0]), int(q[1:, 1:].trace())
        return str(F(4 * (a + b) + a, 4 * b + a))

    return {"dimensions_with_scalar": [17, 13],
            "gram_diagonal": (gram.diagonal() // 4).tolist(),
            "negative_third_diagonal": (energy.diagonal() // 8).tolist(),
            "gram_ratio": traces(gram), "negative_third_ratio": traces(energy)}


def check_link(port, law):
    # A=36H. Compute the integer cross blocks (A^n)_RL for n=1,...,49.
    A = matrix(port, law)
    assert np.array_equal(A, A.T)
    edges = [(i, j, int(A[i, j])) for i, j in zip(*A.nonzero())]
    state = np.eye(264, dtype=object)[:, 128:132]
    order = 49
    den = factorial(order) * 72**order
    re, im = (np.zeros((4, 4), dtype=object) for _ in range(2))
    M = {}
    for n in range(1, order + 1):
        nxt = np.zeros_like(state)
        for i, j, a in edges:
            nxt[i] += a * state[j]
        state = nxt
        cross = state[-4:]
        if n <= 5:
            M[n] = cross * F(1, factorial(n) * 36**n)
        target = im if n % 2 else re
        target += cross * ((-1)**((n + 1)//2) * (den // (factorial(n) * 72**n)))

    assert not M[1].any() and not M[2].any()
    u, v = np.r_[-1, T[port]], np.r_[1, T[port]]
    assert np.array_equal(M[3], np.outer(u, v).astype(object) * F(1, 9))
    c8 = M[4]**2 - 2 * M[3] * M[5]
    s8, p8 = c8[0].sum(), c8[1:].sum()
    raw = (s8 - p8/3) * F(81, 12)
    calibrated = (13*s8 - 4*p8) * F(81, 169)
    assert raw < 0 and calibrated < 0

    # Unitarity in the integral Taylor remainder bounds the error in each entry.
    eps = F(int(abs(A).sum(axis=1).max()), 72)**(order+1) / factorial(order+1)
    err = eps * (2 + eps)
    intensity = re**2 + im**2
    s = F(int(intensity[0].sum()), den**2)
    p = F(int(intensity[1:].sum()), den**2)
    assert p > 12 * err and s > 4 * err
    lo = 1 + (s - 4*err) / (p + 12*err)
    hi = 1 + (s + 4*err) / (p - 12*err)
    assert hi < F(17, 13)
    scale = 10**12
    bounds = [int(lo*scale // 1), int(-((-hi*scale) // 1))]
    assert bounds[1] - bounds[0] <= 2
    return {"scalar_t8": str(s8), "spatial_t8": str(p8),
            "ratio_t2": str(raw), "ratio_t2_with_extra_t6_over_81": str(calibrated),
            "at_half": {"scalar": float(s), "spatial": float(p),
                        "amplitude_error_bound": float(eps),
                        "ratio_bounds_times_1e12": bounds}}


def metadata():
    result = {"forms": forms(), "ports": list(range(4)),
              "leading_amplitude_rank": 1, "power_t6_per_entry": "1/81"}
    for law in ("resolved", "uniform"):
        links = [check_link(p, law) for p in result["ports"]]
        assert all(link == links[0] for link in links)
        result[law] = links[0]
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(json.dumps(metadata(), indent=2, allow_nan=False))
