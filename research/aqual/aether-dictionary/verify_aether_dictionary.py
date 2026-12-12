"""Verification for the Einstein-aether dictionary of the SST.

Exploration, Gravity Field Dynamics (GFD). Run: python verify_aether_dictionary.py
Needs sympy and numpy.
"""
import math

import numpy as np
import sympy as sp

PASSED = []


def check(label, ok, detail=""):
    PASSED.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {label}" + (f": {detail}" if detail else ""))


x, r, y, b = sp.symbols("x r y b", positive=True)
c1, c2, c4, c14 = sp.symbols("c1 c2 c4 c14", positive=True)
mu = x / (1 + x)

# ---------------------------------------------------------------- A. dictionary
print("A. The SST as a corner of the Einstein-aether / khronometric family")
c3 = -c1
c13, c14e, c123 = c1 + c3, c1 + c4, c1 + c2 + c3
check("A1 c13 = 0 gives a luminal tensor mode", sp.simplify(1 / (1 - c13)) == 1, "c_T^2 = 1/(1 - c13) = 1")
alpha_eff = 2 * (1 - mu)            # f_BB = -2f, f' = 2a(mu - 1)  =>  f_BB' = 4a(1 - mu) = 2*alpha_eff*a
check("A2 f'(a) = 2a(mu - 1) gives c14_eff = 2(1 - mu)", sp.simplify(alpha_eff - 2 / (1 + x)) == 0,
      "twice the TetB share")
GN = sp.simplify(1 / (1 - alpha_eff / 2))
check("A3 G_N/G = 1/(1 - c14/2) equals 1/mu", sp.simplify(GN - 1 / mu) == 0, "the constitutive boost g_t = g_s/mu")
check("A4 the ghost-free window 0 < c14 < 2 is 0 < 1 - mu < 1",
      sp.limit(alpha_eff, x, 0) == 2 and sp.limit(alpha_eff, x, sp.oo) == 0,
      "c14 -> 2 only as x -> 0 (pure TetB), -> 0 as x -> oo")
cS2 = c123 * (2 - c14e) / (c14e * (1 - c13) * (2 + c13 + 3 * c2))
check("A5 c2 = 0 gives a non-propagating aether scalar", sp.simplify(cS2.subs(c2, 0)) == 0,
      "the khronon fluid of the khronon proof, Theorem 1")
a2 = c14 / (2 - c14) * (c14 / c2 + 2 * c14 - 1)
lim = sp.simplify(sp.limit(c2 * a2, c2, 0))
check("A6 the alpha2 pole matches the khronon proof", sp.simplify(lim - (-c14 ** 2 / (c14 - 2))) == 0,
      f"c2*alpha2 -> {lim}, the repo's lambda*alpha2 -> -alpha^2/(alpha - 2)")
a1 = sp.simplify(-8 * (c3 ** 2 + c1 * c4) / (2 * c1 - c1 ** 2 + c3 ** 2))
check("A7 alpha1 = -4 c14 at c13 = 0", sp.simplify(a1 + 4 * c14e) == 0)
earth = float((-4 * alpha_eff).subs(x, 4.94e7))
check("A8 alpha1 read pointwise at 1 AU", abs(earth) < 1e-5, f"-8(1 - mu) = {earth:.2e} (bound ~1e-5)")
GC = (2 - c14e) / (2 + c13 + 3 * c2)
check("A9 G_cosmo/G_N at c13 = c2 = 0 is mu", sp.simplify(GC.subs(c2, 0).subs(c4, alpha_eff - c1) - mu) == 0)

# ---------------------------------------------------------------- B. generator
print("\nB. The odds generator r + b r^2 = x")
check("B1 b = 0 gives the drained law", sp.simplify((r / (1 + r)).subs(r, x) - mu) == 0)
check("B2 b = 1 gives the bound law x(1 - mu)^2 = mu",
      sp.simplify((r / (1 + r)) / (1 / (1 + r)) ** 2 - (r + r ** 2)) == 0)
gen = r + b * r ** 2
ex = sp.factor(sp.simplify(gen.subs(r, 1 / r) - 1 / gen))
check("B3 the TetA/TetB exchange (x -> 1/x, r -> 1/r) holds only at b = 0", sp.simplify(ex.subs(b, 0)) == 0 and
      sp.simplify(ex.subs(b, 1)) != 0, f"defect = {ex}")
mub = (2 * x + 1 - sp.sqrt(4 * x + 1)) / (2 * x)
F1 = y + sp.sqrt(y) - sp.Rational(1, 6) * (4 * sp.sqrt(y) + 1) ** sp.Rational(3, 2) + sp.Rational(1, 6)
check("B4 the bound law's kinetic functional", sp.simplify(sp.diff(F1, y) - mub.subs(x, sp.sqrt(y))) == 0
      and F1.subs(y, 0) == 0, "F1(y) = y + sqrt(y) - (4 sqrt(y) + 1)^(3/2)/6 + 1/6, dF1/dy = mu_b")
shareB = sp.simplify(x * (1 - mub))
odds = sp.simplify(mub / (1 - mub))
check("B5 bound TetB share equals the bound odds", sp.simplify(shareB - odds) == 0, f"x(1 - mu_b) = {shareB}")
check("B6 drained TetB share equals mu and is capped at a0", sp.simplify(x * (1 - mu) - mu) == 0
      and sp.limit(x * (1 - mu), x, sp.oo) == 1)
check("B7 bound share grows like sqrt(x)", sp.limit(shareB / sp.sqrt(x), x, sp.oo) == 1)
vals = [float(sp.diff(mub, x).subs(x, v)) for v in (1e-3, 0.1, 1, 10, 1e3)]
check("B8 the bound law passes Flanagan's stability test", min(vals) > 0 and
      sp.simplify(sp.diff(shareB, x) - 1 / sp.sqrt(4 * x + 1)) == 0, "mu_b' > 0 and share' = 1/sqrt(1 + 4x) > 0")
check("B9 bound law at x = 1", abs(float(mub.subs(x, 1)) - ((1 + 5 ** .5) / 2) ** -2) < 1e-14, "mu_b(1) = phi^-2")

# ---------------------------------------------------------------- C. vorticity
print("\nC. Flux vorticity and the khronon's along-field inertia")
check("C1 mu' = (1 - mu)^2 for the drained law", sp.simplify(sp.diff(mu, x) - (1 - mu) ** 2) == 0,
      "the khronon proof's h_par = (1 - mu)^2 / 4 pi G")


def J(p):
    """Constitutive flux mu(|grad Phi|) grad Phi for two Newtonian masses (a0 = 1)."""
    g = np.zeros(3)
    for m, c in ((1.0, np.array([0.0, 0, 0])), (0.4, np.array([1.5, 0.6, 0]))):
        d = p - c
        g += -m * d / np.linalg.norm(d) ** 3
    xx = np.linalg.norm(g)
    return xx / (1 + xx) * g, g, xx


p0 = np.array([0.7, -0.9, 0.35])
h = 1e-5
curl = np.zeros(3)
jac = np.zeros((3, 3))
gx = np.zeros(3)
for i in range(3):
    e = np.zeros(3); e[i] = h
    jac[:, i] = (J(p0 + e)[0] - J(p0 - e)[0]) / (2 * h)
    gx[i] = (J(p0 + e)[2] - J(p0 - e)[2]) / (2 * h)
curl = np.array([jac[2, 1] - jac[1, 2], jac[0, 2] - jac[2, 0], jac[1, 0] - jac[0, 1]])
_, g0, x0 = J(p0)
pred = (1 / (1 + x0) ** 2) * np.cross(gx, g0)
check("C2 curl J = mu'(x) grad x x grad Phi, two-body field, by finite differences",
      np.allclose(curl, pred, rtol=1e-5, atol=1e-9), f"|curl J| = {np.linalg.norm(curl):.4e}")


def J1(p):
    g = -p / np.linalg.norm(p) ** 3
    xx = np.linalg.norm(g)
    return xx / (1 + xx) * g


jac1 = np.zeros((3, 3))
for i in range(3):
    e = np.zeros(3); e[i] = h
    jac1[:, i] = (J1(p0 + e) - J1(p0 - e)) / (2 * h)
curl1 = np.array([jac1[2, 1] - jac1[1, 2], jac1[0, 2] - jac1[2, 0], jac1[1, 0] - jac1[0, 1]])
check("C3 a single mass is curl-free", np.linalg.norm(curl1) < 1e-8 * np.linalg.norm(curl),
      f"|curl J| = {np.linalg.norm(curl1):.1e} against {np.linalg.norm(curl):.1e} for two masses")

# ---------------------------------------------------------------- D. audit
print("\nD. Audit of the summary document's other claims")
pts = []
tips = [np.array([math.cos(math.pi / 2 + k * math.pi / 3), math.sin(math.pi / 2 + k * math.pi / 3)]) for k in range(6)]
lines = [(tips[0], tips[2]), (tips[2], tips[4]), (tips[4], tips[0]), (tips[1], tips[3]), (tips[3], tips[5]), (tips[5], tips[1])]
pts = [tuple(np.round(t, 9)) for t in tips]
segs = []
for la in lines:
    on = [la[0], la[1]]
    for lb in lines:
        if lb is la:
            continue
        M = np.array([la[1] - la[0], lb[0] - lb[1]]).T
        if abs(np.linalg.det(M)) < 1e-12:
            continue
        t = np.linalg.solve(M, lb[0] - la[0])
        if 1e-6 < t[0] < 1 - 1e-6 and 1e-6 < t[1] < 1 - 1e-6:
            on.append(la[0] + t[0] * (la[1] - la[0]))
    on = sorted({tuple(np.round(q, 9)) for q in on}, key=lambda q: np.dot(np.array(q) - la[0], la[1] - la[0]))
    for q in on:
        if q not in pts:
            pts.append(q)
    segs += [tuple(sorted((pts.index(on[i]), pts.index(on[i + 1])))) for i in range(len(on) - 1)]
n = len(pts)
A = sp.zeros(n)
for a_, b_ in set(segs):
    A[a_, b_] = A[b_, a_] = 1
lam = sp.symbols("l")
cp = sp.expand((lam * sp.eye(n) - A).det())
claim = sp.expand(lam * (lam + 2) * (lam ** 2 - 2 * lam - 4) * (lam ** 2 - lam - 3) ** 2 * (lam ** 2 + lam - 1) ** 2)
check("D1 hexagram {6/2} graph: 12 vertices, 18 edges, stated characteristic polynomial",
      n == 12 and len(set(segs)) == 18 and cp == claim)
T = lambda k: k * (k + 1) * (k + 2) // 6
Gt = lambda k: 0 if k < 4 else k * (k - 1) // 2
M = [2 * (T(k) - Gt(k)) for k in range(1, 10)]
check("D2 magic-number formula", M[:7] == [2, 8, 20, 28, 50, 82, 126], f"M(1..9) = {M}")
alpha, G, me, hbar, c = 7.2973525643e-3, 6.67430e-11, 9.1093837139e-31, 1.054571817e-34, 299792458
ratio = G * me ** 2 / (hbar * c) / (17 / 13 * alpha ** 21)
check("D3 (17/13) alpha^21 without the one-loop factor is 0.12% off", abs(ratio - 1) > 1e-3,
      f"G m_e^2/hbar c over (17/13) alpha^21 = {ratio:.6f}; with (1 + alpha/2pi): {ratio / (1 + alpha / 2 / math.pi):.7f}")
av, as_, aa, ac, ap = 9 * 3 ** .5, 293 / 17, 23.25, 0.707, 12.0
ame = {"O16": (8, 16, 7.97621), "Ca40": (20, 40, 8.55130), "Fe56": (26, 56, 8.79032), "Ni62": (28, 62, 8.79455),
       "Zr90": (40, 90, 8.70997), "Sn120": (50, 120, 8.50451), "Pb208": (82, 208, 7.86745)}
res = {}
for k, (Z, A_, be) in ame.items():
    N = A_ - Z
    d = ap / A_ ** .5 if Z % 2 == 0 and N % 2 == 0 else 0
    res[k] = (av * A_ - as_ * A_ ** (2 / 3) - ac * Z * (Z - 1) / A_ ** (1 / 3) - aa * (N - Z) ** 2 / A_ + d) / A_ - be
check("D4 the stated residual band (-0.035 to +0.059 MeV/A) does not reproduce", max(res.values()) > 0.059,
      ", ".join(f"{k} {v:+.3f}" for k, v in res.items()))
nu = lambda X: (np.sqrt(1 + 4 * X) - 1) / (2 * X)
As = np.arange(16, 241)
Dd = np.array([np.mean([nu(k ** (2 / 3)) for k in range(1, A_ + 1)]) for A_ in As])
coef = np.polyfit(As ** (-1 / 3), Dd, 2)[1]
check("D5 areal scaling gives surface/volume ~1.38 (3/2 asymptotically); data ~1.10-1.13", coef > 1.25,
      f"fitted {coef:.3f}; the A^-1/3 shape is right, the size is ~22% high")
check("D6 208 has more than one reading", 3 * 4 ** 3 + 4 ** 2 == 13 * 16 == 208, "3K^3 + K^2 = f(4,-1) K^2 = 208")

print(f"\n{sum(PASSED)}/{len(PASSED)} checks passed")
