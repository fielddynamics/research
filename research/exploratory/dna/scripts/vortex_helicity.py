"""DNA as a vortex filament: helicity and supercoiling.

Exploration, Gravity Field Dynamics (GFD).
  V1  Calugareanu-White-Fuller, Lk = Tw + Wr, checked on closed supercoiled ribbons.
      Lk (the Gauss linking of the two strands), Tw and Wr are computed independently.
      Moffatt & Ricca (1992) write the helicity of a vortex tube of flux Gamma as
      H = Gamma^2 (Wr + Tw): the same identity, read for a vortex.
  V2  Supercoiling energy against the cost of opening a base pair.
      G = (1100 RT / N) dLk^2 (Depew & Wang 1975; Horowitz & Wang 1984);
      stacking free energies from SantaLucia (1998).
Run: python vortex_helicity.py
"""
import numpy as np

N = 3000
t = np.linspace(0, 2 * np.pi, N, endpoint=False)
dt = t[1] - t[0]


def torus_coil(R, r, n):
    """Axis of a closed supercoil: n turns of radius r around a circle of radius R (unknotted)."""
    x = (R + r * np.cos(n * t)) * np.cos(t)
    y = (R + r * np.cos(n * t)) * np.sin(t)
    z = r * np.sin(n * t)
    return np.stack([x, y, z], 1)


def deriv(X):
    return (np.roll(X, -1, 0) - np.roll(X, 1, 0)) / (2 * dt)


def gauss(X, Y, self_=False):
    dX, dY = deriv(X) * dt, deriv(Y) * dt
    D = X[:, None, :] - Y[None, :, :]
    d3 = np.linalg.norm(D, axis=2) ** 3
    if self_:
        np.fill_diagonal(d3, np.inf)
    C = np.cross(dX[:, None, :], dY[None, :, :])
    return (np.einsum("ijk,ijk->ij", D, C) / d3).sum() / (4 * np.pi)


def ribbon(X, k, eps):
    """Second strand: the axis offset by eps along a unit normal turning k extra times."""
    T = deriv(X)
    T /= np.linalg.norm(T, axis=1)[:, None]
    ref = X - X.mean(0)
    ref[:, 2] = 0
    N0 = ref - (ref * T).sum(1)[:, None] * T
    N0 /= np.linalg.norm(N0, axis=1)[:, None]
    B0 = np.cross(T, N0)
    U = np.cos(k * t)[:, None] * N0 + np.sin(k * t)[:, None] * B0
    return T, U, X + eps * U


def helicity(n, k, R=10.0, r=2.0, eps=0.15):
    X = torus_coil(R, r, n)
    T, U, Y = ribbon(X, k, eps)
    Lk = gauss(X, Y)
    Wr = gauss(X, X, True)
    Tw = (np.cross(T, U) * deriv(U)).sum(1).sum() * dt / (2 * np.pi)
    return Lk, Tw, Wr


def main():
    print("V1 closed supercoiled ribbons: Lk, Tw and Wr computed independently")
    for n, k in [(6, 0), (6, 10), (10, -5), (10, 20)]:
        Lk, Tw, Wr = helicity(n, k)
        print(f"   coil turns {n:2d}, strand turns {k:+3d}:  Lk = {Lk:+8.3f}   Tw = {Tw:+8.3f}   "
              f"Wr = {Wr:+8.3f}   Tw + Wr = {Tw + Wr:+8.3f}")

    print("\nV2 supercoiling energy against base-pair opening (5,000 bp loop, 10.5 bp per turn, 37 C)")
    RT, Nbp, h = 0.6163, 5000, 10.5
    Lk0 = Nbp / h
    for sigma in (-0.03, -0.06, -0.09):
        dLk = sigma * Lk0
        G = 1100 * RT / Nbp * dLk ** 2
        release = 2 * 1100 * RT / Nbp * abs(dLk) / h
        print(f"   sigma = {sigma:+.2f}: dLk = {dLk:6.1f} turns, stored {G:5.0f} kcal/mol, "
              f"released per base pair opened {release:.2f} kcal/mol")
    print("   cost to unstack one step: A.T about 0.6-1.0 kcal/mol, G.C about 1.8-2.2 kcal/mol")


if __name__ == "__main__":
    main()
