"""Efficiency bound for closed rays of the isolated linear cell. See ACTION_AUDIT.md."""
import numpy as np
from scipy.integrate import solve_ivp

from reference.gfd64.model import full, chi


def rank_mod(a, prime=1009):
    """Rank over a prime field gives a lower bound over the complexes."""
    a = a % prime
    r = 0
    for j in range(a.shape[1]):
        candidates = np.nonzero(a[r:, j])[0]
        if not len(candidates):
            continue
        i = r + candidates[0]
        a[[r, i]] = a[[i, r]]
        p = (a[r, j:] * pow(int(a[r, j]), -1, prime)) % prime
        a[r+1:, j:] = (a[r+1:, j:] - a[r+1:, j:j+1] * p) % prime
        r += 1
    return r


def certify():
    h = (2 * full()).astype(np.int64)
    assert np.array_equal(h, 2 * full())
    reflection = np.r_[np.ones(64, int), -np.ones(68, int)]
    k = reflection[:, None] * h * reflection
    c = h @ k - k @ h
    stack = c
    ranks = [rank_mod(stack)]
    for _ in range(2):
        c = c @ h
        stack = np.vstack((stack, c))
        ranks.append(rank_mod(stack))
    assert ranks == [84, 118, 130]
    # Compare with the I Ching / Yang Hui sign only after the rank bound.
    u = np.r_[chi, chi, 0, 0, 0, 0]
    v = reflection * u
    assert not (stack @ u).any() and not (stack @ v).any()
    assert u @ v == 0 and u @ u == v @ v == 48
    assert np.array_equal(h @ u, 2*u) and np.array_equal(h @ v, 10*v)
    print("Ranks modulo 1009", ranks, "and two exact null vectors")
    return np.column_stack((u, v)) / np.sqrt(u @ u)


def check_pairs():
    rng = np.random.default_rng(941)
    for _ in range(250):
        n = rng.integers(2, 11)
        k = rng.choice(24, n, replace=False)
        p = rng.dirichlet(np.ones(n))
        s = rng.uniform(-8, 8)
        q = np.sqrt(p)
        r = q * np.exp(-1j*s*k)
        subspace = np.linalg.qr(rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n)))[0]
        rows = subspace[:n//2]
        difference = abs(np.linalg.norm(rows @ r)**2 - np.linalg.norm(rows @ q)**2)
        gaps = k[:, None] - k
        weights = np.triu(np.outer(p, p), 1)
        distance2 = 1 - abs(q @ r)**2
        variance = p @ ((k - p @ k)**2)
        assert abs(distance2 - 4*np.sum(weights*np.sin(gaps*s/2)**2)) < 1e-12
        assert abs(variance - np.sum(weights*gaps**2)) < 1e-12
        assert difference**2 <= distance2 + 1e-12
        assert distance2 <= 4*variance + 1e-12
    print("250 harmonic and projector controls passed")


def exchange(modes, p):
    """First cycle via power extrema. Project exactly onto the certified two modes."""
    h = modes.T @ full() @ modes
    proj = modes[:64].T @ modes[:64]

    def rate(t, z):
        return -1j * (h @ z)

    def turning(t, z):
        return 2 * np.vdot(proj @ z, rate(t, z)).real

    z = np.sqrt(np.array([1-p, p], complex))
    sol = solve_ivp(rate, (0, 3), z, events=turning, rtol=1e-12, atol=1e-14,
                    max_step=.04, method="DOP853")
    assert sol.success and abs(sol.t_events[0][0]) < 1e-10
    a, b, c = sol.y_events[0][:3]
    assert abs(abs(np.vdot(a, c)) - 1) < 1e-11
    swing = np.vdot(a, proj @ a).real - np.vdot(b, proj @ b).real
    speed = np.linalg.norm(h @ z - np.vdot(z, h @ z)*z)
    length = speed * sol.t_events[0][2]
    assert abs(swing - 2*np.sqrt(p*(1-p))) < 1e-11
    return length, swing


if __name__ == "__main__":
    modes = certify()
    check_pairs()
    print(" odd power    swing D       length L       L/D         L/D²")
    for p in [.0001, .01, .1, .25, .5, .75]:
        length, swing = exchange(modes, p)
        print(f"{p:8.4f} {swing:13.9f} {length:13.9f} {length/swing:12.9f} {length/swing**2:13.9f}")
        assert abs(length/swing - np.pi) < 5e-10
