"""Numerical checks of the vector settlement law q' = kappa[(1-|q|)p - q] (units a0 = 1).

For drives across five decades and random starts in the unit ball:
- trajectories stay in the open ball,
- they converge to q* = p/(1+|p|),
- E(q) = -|q| - ln(1-|q|) - p.q decreases monotonically (gradient flow).
A modified field with the extra isotropic term lam(|q|p - |p|q) reaches the same
equilibrium by a different path, which shows the lift is not unique.

Run: python verify_rate_law.py   (numpy)
"""
import numpy as np

rng = np.random.default_rng(20261213)
checks = []


def check(name, cond):
    assert bool(cond), name
    checks.append(name)
    print("PASS", name)


def field(q, p, lam=0.0):
    r = np.linalg.norm(q)
    return (1 - r) * p - q + lam * (r * p - np.linalg.norm(p) * q)


def energy(q, p):
    r = np.linalg.norm(q)
    return -r - np.log(1 - r) - p @ q


def integrate(q0, p, lam=0.0, kappa=1.0):
    x = np.linalg.norm(p)
    dt = 0.02 / (1 + x)            # resolve the decay rate kappa(1+x)
    steps = int(40 / (kappa * dt))  # direction relaxes at rate kappa, magnitude at kappa(1+x)
    q = q0.copy()
    traj = [q.copy()]
    for _ in range(steps):
        k1 = field(q, p, lam)
        k2 = field(q + dt / 2 * kappa * k1, p, lam)
        k3 = field(q + dt / 2 * kappa * k2, p, lam)
        k4 = field(q + dt * kappa * k3, p, lam)
        q = q + dt * kappa * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        traj.append(q.copy())
    return np.array(traj)


for x in [0.01, 0.1, 1.0, 10.0, 100.0]:
    for trial in range(4):
        d = rng.normal(size=3)
        p = x * d / np.linalg.norm(d)
        u = rng.normal(size=3)
        q0 = rng.uniform(0, 0.95) * u / np.linalg.norm(u)
        traj = integrate(q0, p)
        qs = p / (1 + x)
        radii = np.linalg.norm(traj, axis=1)
        E = np.array([energy(q, p) for q in traj])
        ok = (radii.max() < 1
              and np.allclose(traj[-1], qs, atol=1e-8)
              and np.all(np.diff(E) <= 1e-12))
        check(f"x={x:g} start {trial}: in ball, converges to p/(1+|p|), energy monotone", ok)

# Rates at the equilibrium: magnitude kappa(1+x), direction kappa (Jacobian eigenvalues)
for x in [0.1, 1.0, 10.0]:
    p = np.array([x, 0.0, 0.0])
    qs = p / (1 + x)
    h = 1e-6
    J = np.array([(field(qs + h * e, p) - field(qs - h * e, p)) / (2 * h) for e in np.eye(3)]).T
    ev = np.sort(np.linalg.eigvals(J).real)
    check(f"x={x:g}: Jacobian eigenvalues -(1+x), -1, -1", np.allclose(ev, [-(1 + x), -1, -1], atol=1e-6))

# Non-uniqueness of the lift: same endpoint, different path
p = np.array([1.0, 0.0, 0.0])
q0 = np.array([0.0, 0.6, 0.0])
a = integrate(q0, p, lam=0.0)
b = integrate(q0, p, lam=2.0)
check("lam = 2 field reaches the same equilibrium", np.allclose(b[-1], p / 2, atol=1e-8))
check("lam = 2 field follows a different path",
      np.max(np.abs(a[: len(b) // 4] - b[: len(b) // 4])) > 1e-2)

print(f"\n{len(checks)}/{len(checks)} checks passed.")
