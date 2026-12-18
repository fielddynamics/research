"""Machine checks for 'The SST Covariant Completion in Its Quasi-Static Limit'.
Exact algebra (sympy) for every identity; numerics only to evaluate physical sizes.
Run: python verify_sst_quasi_static.py"""
import sympy as sp
from sympy.calculus.euler import euler_equations

ok = []
def check(name, cond):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name)

x, y, t = sp.symbols("x y t", positive=True)
G, a0, M, r, b, c, rho = sp.symbols("G a_0 M r b c rho", positive=True)
mu = lambda X: X / (X + 1)
F = lambda Y: Y - 2 * sp.sqrt(Y) + 2 * sp.log(1 + sp.sqrt(Y))

# ---- Lemma 1: the static reduction, derived from the curvature term, and the matter coupling
X1, X2, X3 = sp.symbols("X1 X2 X3")
P = sp.Function("Phi")(X1, X2, X3)
Q = sp.Function("Psi")(X1, X2, X3)
lap = lambda f_: sum(sp.diff(f_, v_, 2) for v_ in (X1, X2, X3))
dot = lambda f_, g_: sum(sp.diff(f_, v_) * sp.diff(g_, v_) for v_ in (X1, X2, X3))
# exact curvature density of ds^2 = -e^{2 Phi} dt^2 + e^{-2 Psi} dx^2 (c = 1)
Tt = sp.symbols("T")
co = [Tt, X1, X2, X3]
gm = sp.diag(-sp.exp(2 * P), sp.exp(-2 * Q), sp.exp(-2 * Q), sp.exp(-2 * Q))
gmi = gm.inv()
Gam = [[[sum(gmi[a_, d_] * (sp.diff(gm[d_, b_], co[c_]) + sp.diff(gm[d_, c_], co[b_]) - sp.diff(gm[b_, c_], co[d_])) for d_ in range(4)) / 2
         for c_ in range(4)] for b_ in range(4)] for a_ in range(4)]
Ric = lambda b_, c_: sum(sp.diff(Gam[a_][b_][c_], co[a_]) - sp.diff(Gam[a_][b_][a_], co[c_])
                         + sum(Gam[a_][a_][d_] * Gam[d_][b_][c_] - Gam[a_][c_][d_] * Gam[d_][b_][a_] for d_ in range(4)) for a_ in range(4))
Rs = sum(gmi[b_, c_] * Ric(b_, c_) for b_ in range(4) for c_ in range(4))
divDN = sum(sp.diff(sp.exp(-Q) * sp.diff(sp.exp(P), v_), v_) for v_ in (X1, X2, X3))   # sqrt(h) h^ij d_j N, a divergence
check("L1.0 exact: sqrt(-g) R = e^(Phi-Psi)(4 lap Psi - 2|grad Psi|^2) - 2 div(sqrt h h^ij d_j N) for N = e^Phi, h = e^(-2 Psi) delta "
      "(zero shift, static slices), so up to a boundary term N sqrt(h) (3)R is the curvature density",
      sp.simplify(sp.exp(P - 3 * Q) * Rs - (sp.exp(P - Q) * (4 * lap(Q) - 2 * dot(Q, Q)) - 2 * divDN)) == 0)
eps = sp.symbols("epsilon")
dens = sp.exp(eps * (P - Q)) * (4 * eps * lap(Q) - 2 * eps ** 2 * dot(Q, Q))   # potentials scaled by epsilon
dser = sp.expand(sum(sp.diff(dens, eps, k_).subs(eps, 0) / sp.factorial(k_) * eps ** k_ for k_ in range(3)))
quad = dser.coeff(eps, 2)
nullL = sp.expand(quad - (2 * dot(Q, Q) - 4 * dot(P, Q)))
elnull = euler_equations(nullL, [P, Q], [X1, X2, X3])
check("L1.0b its quadratic part differs from 2|grad Psi|^2 - 4 grad Phi.grad Psi by a divergence (null Lagrangian: both Euler-Lagrange "
      "expressions vanish), and the linear part 4 lap Psi is a divergence; divided by 16 pi G this is the curvature part of Lemma 1",
      all(sp.simplify(e_.lhs) == 0 for e_ in elnull)
      and sp.expand(dser.coeff(eps, 1) - 4 * lap(Q)) == 0)
grad = [sp.diff(P, v) for v in (X1, X2, X3)]
Y = sum(g_ ** 2 for g_ in grad) / a0 ** 2
LEH = (sum(sp.diff(Q, v_) ** 2 for v_ in (X1, X2, X3)) - 2 * sum(sp.diff(P, v_) * sp.diff(Q, v_) for v_ in (X1, X2, X3))) / (8 * sp.pi * G)
Lread = LEH - a0 ** 2 / (8 * sp.pi * G) * (F(Y) - Y) - rho * P
check("L1.1 (Lemma 1) on Psi = Phi, the curvature term's static part plus -(a0^2/8 pi G)[F(y) - y] equals -(a0^2/8 pi G) F(y): "
      "the energy the archive varies", sp.simplify(LEH.subs(Q, P) - a0 ** 2 / (8 * sp.pi * G) * (F(Y) - Y) + a0 ** 2 / (8 * sp.pi * G) * F(Y)) == 0)
eL = euler_equations(Lread, [P, Q], [X1, X2, X3])
check("L1.2 its Psi-equation is lap(Phi - Psi) = 0, so Psi = Phi for equal boundary data (maximum principle): gamma = 1 at leading order",
      sp.simplify(eL[1].lhs * 4 * sp.pi * G - sum(sp.diff(P - Q, v_, 2) for v_ in (X1, X2, X3))) == 0)
xg0 = sp.sqrt(sum(g_ ** 2 for g_ in grad)) / a0
tgt0 = sum(sp.diff(mu(xg0) * g_, v_) for g_, v_ in zip(grad, (X1, X2, X3))) / (4 * sp.pi * G) - rho
check("L1.3 and its Phi-equation on Psi = Phi is div[mu grad Phi] = 4 pi G rho", sp.simplify(eL[0].lhs.subs(Q, P).doit() - tgt0) == 0)
m_, P0 = sp.symbols("m Phi_0", positive=True)
check("L1.4 matter: -m c^2 sqrt(-g_00) = -m c^2 sqrt(1 + 2 Phi/c^2) = -m c^2 - m Phi + O(Phi^2/c^2): minimal coupling gives the source -rho Phi",
      sp.simplify(sp.series(-m_ * c ** 2 * sp.sqrt(1 + 2 * P0 / c ** 2), P0, 0, 2).removeO() - (-m_ * c ** 2 - m_ * P0)) == 0)

# ---- Theorem 1: the field equation from the action
check("T1.1 F(0) = 0 and F'(y) = mu(sqrt y): the kinetic function of the SST is the AQUAL energy of mu(x) = x/(x+1)",
      F(sp.Integer(0)) == 0 and sp.simplify(sp.diff(F(y), y) - mu(sp.sqrt(y))) == 0)
L = -a0 ** 2 / (8 * sp.pi * G) * F(Y) - rho * P
EL = euler_equations(L, [P], [X1, X2, X3])[0].lhs
xg = sp.sqrt(sum(g_ ** 2 for g_ in grad)) / a0
target = sum(sp.diff(mu(xg) * g_, v) for g_, v in zip(grad, (X1, X2, X3))) / (4 * sp.pi * G) - rho
check("T1.2 the Euler-Lagrange equation of -(a0^2/8 pi G) F(|grad Phi|^2/a0^2) - rho Phi is (1/4 pi G) div[mu grad Phi] - rho = 0, "
      "i.e. div[mu(|grad Phi|/a0) grad Phi] = 4 pi G rho", sp.simplify(EL - target) == 0)
check("T1.3 the prefactor: (a0^2/8 pi G)(2/a0^2) = 1/(4 pi G)", sp.simplify(a0 ** 2 / (8 * sp.pi * G) * 2 / a0 ** 2 - 1 / (4 * sp.pi * G)) == 0)

# ---- Theorem 2: the capacity form
f = (21 * x + 13) / (x + 1)
check("T2.1 the capacity function f(x) = (21x+13)/(x+1) = 17 + 4 sigma(x), sigma = (x-1)/(x+1), takes 13, 17, 21 at x = 0, 1, infinity",
      sp.simplify(f - (17 + 4 * (x - 1) / (x + 1))) == 0 and f.subs(x, 0) == 13 and f.subs(x, 1) == 17 and sp.limit(f, x, sp.oo) == 21)
check("T2.2 mu = (f - 13)/8 = x/(x+1), so div[((f-13)/8) grad Phi] = 4 pi G rho is the same field equation", sp.simplify((f - 13) / 8 - mu(x)) == 0)

# ---- Theorem 3: the spherical law and the inverse pipeline
h = sp.Function("h")
R3 = sp.sqrt(X1 ** 2 + X2 ** 2 + X3 ** 2)
Ph3 = h(R3)
g3 = [sp.diff(Ph3, v_) for v_ in (X1, X2, X3)]
mag = sp.sqrt(sum(g_ ** 2 for g_ in g3))
div3 = sum(sp.diff(mu(mag / a0) * g_, v_) for g_, v_ in zip(g3, (X1, X2, X3)))
hp = sp.Function("hp")
rr = sp.symbols("rr", positive=True)
sph = (sp.diff(rr ** 2 * mu(h(rr).diff(rr) / a0) * h(rr).diff(rr), rr) / rr ** 2)
pt = {X1: sp.Rational(3, 7), X2: -sp.Rational(2, 5), X3: sp.Rational(1, 3)}
r0 = sp.sqrt(sum(val ** 2 for val in pt.values()))
test = lambda expr: expr.subs(h, sp.Lambda(rr, sp.exp(-rr) + rr ** 3))   # a concrete increasing-gradient profile
lhs = sp.N(test(div3).doit().subs(pt), 30)
rhs = sp.N(test(sph).doit().subs(rr, r0), 30)
check("T3.1 in spherical symmetry div[mu grad Phi] = r^-2 d/dr(r^2 mu Phi') (checked on a test profile at a test point to 30 digits), so with "
      "4 pi r^2 rho = M'(r) the field equation integrates to r^2 mu(g_t/a0) g_t = G M(<r), the conserved flux, with no curl term",
      abs(lhs - rhs) < 1e-25)
gt, gs = sp.symbols("g_t g_s", positive=True)
check("T3.2 mu(g_t/a0) g_t = g_s  <=>  g_s = g_t^2/(a0 + g_t), the spherical field equation", sp.simplify(mu(gt / a0) * gt - gt ** 2 / (a0 + gt)) == 0)
fwd = (gs + sp.sqrt(gs ** 2 + 4 * gs * a0)) / 2
gs0 = sp.symbols("g_s0", nonnegative=True)
rts = sp.solve(sp.Symbol("g") ** 2 - gs0 * sp.Symbol("g") - gs0 * a0, sp.Symbol("g"))
check("T3.3 the forward solver g_t = [g_s + sqrt(g_s^2 + 4 g_s a0)]/2 is the unique nonnegative root for g_s >= 0: the other root is "
      "negative for g_s > 0 (product of roots -g_s a0), and at g_s = 0 the two roots coincide at 0",
      sp.simplify(fwd ** 2 / (a0 + fwd) - gs) == 0
      and sp.simplify(rts[0] * rts[1] + gs0 * a0) == 0
      and all(sp.simplify(r_.subs(gs0, 0)) == 0 for r_ in rts))
v = sp.symbols("v", positive=True)
Mdec = r * v ** 4 / (G * (a0 * r + v ** 2))
check("T3.4 with g_t = v^2/r and g_s = G M/r^2: M_dec(r) = r v^4/[G(a0 r + v^2)]; decoding then re-solving returns v",
      sp.simplify(Mdec - r ** 2 / G * (v ** 2 / r) ** 2 / (a0 + v ** 2 / r)) == 0
      and all(abs(sp.N(fwd.subs(gs, G * Mdec / r ** 2).subs(vals) - (v ** 2 / r).subs(vals), 40)) < 1e-30
              for vals in ({G: 1, a0: 1, r: 2, v: 3}, {G: sp.Rational(1, 3), a0: 5, r: sp.Rational(7, 2), v: sp.Rational(1, 4)}, {G: 2, a0: sp.Rational(1, 9), r: 11, v: 2})))

# ---- Theorem 4: limits and scales
check("T4.1 Newtonian limit: g_t = g_s + a0 - a0^2/g_s + O(g_s^-2) as g_s -> infinity",
      sp.simplify(sp.series(fwd.subs(gs, 1 / t), t, 0, 2).removeO().subs(t, 1 / gs) - (gs + a0 - a0 ** 2 / gs)) == 0)
check("T4.2 deep limit: g_t = sqrt(g_s a0) + g_s/2 + O(g_s^(3/2)) as g_s -> 0",
      sp.simplify(sp.series(fwd.subs(gs, t ** 2), t, 0, 3).removeO() - (t * sp.sqrt(a0) + t ** 2 / 2)) == 0)
vflat = sp.sqrt(fwd.subs(gs, G * M / r ** 2) * r)
check("T4.3 baryonic Tully-Fisher: for a bounded mass M, v^4 -> G M a0 exactly as r -> infinity", sp.simplify(sp.limit(vflat ** 4, r, sp.oo) - G * M * a0) == 0)
check("T4.4 the TetB share of the field is (1 - mu) g_t = a0 mu(g_t/a0) < a0: bounded by the acceleration scale",
      sp.simplify((1 - mu(gt / a0)) * gt - a0 * mu(gt / a0)) == 0)
phi_g = (1 + sp.sqrt(5)) / 2
check("T4.5 the ring x = 1 (mu = 1/2) lies where g_s = a0/2, which for an exterior point-mass field g_s = G M/r^2 is r_1 = sqrt(2 G M/a0); "
      "at r = sqrt(G M/a0) (g_s = a0) the field is x = phi = (1 + sqrt5)/2 with mu = 1/phi",
      sp.simplify(fwd.subs(gs, a0 / 2) - a0) == 0
      and sp.simplify((G * M / r ** 2).subs(r, sp.sqrt(2 * G * M / a0)) - a0 / 2) == 0
      and sp.simplify(fwd.subs({gs: a0}) / a0 - phi_g) == 0 and sp.simplify(mu(phi_g) - 1 / phi_g) == 0)
gtr = fwd.subs(gs, G * M / r ** 2)
rho_ph = sp.diff(r ** 2 * gtr, r) / (4 * sp.pi * G * r ** 2)
lead = sp.limit(rho_ph * r ** 2, r, sp.oo)
check("T4.6 outside a point mass the phantom density is rho_ph = (4 pi G r^2)^-1 d/dr(r^2 g_t), with leading term sqrt(G M a0)/(4 pi G r^2)",
      sp.simplify(lead - sp.sqrt(G * M * a0) / (4 * sp.pi * G)) == 0)

# ---- Theorem 5: uniqueness and ellipticity (from the energy-functional proof)
e_perp, e_par = 2 * mu(x), 2 * sp.diff(x * mu(x), x)
check("T5.1 the Hessian of F(|p|^2/a0^2) in p has eigenvalues 2 mu (across) and 2 (x mu)' (along), both positive for x > 0",
      sp.simplify(e_perp - 2 * x / (x + 1)) == 0 and sp.simplify(e_par - 2 * x * (x + 2) / (x + 1) ** 2) == 0)
check("T5.2 their ratio (x mu)'/mu = 1 + (1 - mu) lies in [1, 2]: elliptic, with anisotropy equal to the TetB share",
      sp.simplify(sp.diff(x * mu(x), x) / mu(x) - (1 + (1 - mu(x)))) == 0)
p1, p2 = sp.symbols("p1 p2", real=True)
W = F((p1 ** 2 + p2 ** 2) / a0 ** 2)
Hs = sp.hessian(W, (p1, p2)).subs({p1: x * a0, p2: 0})
check("T5.3 with the argument p/a0 restored, at |p| = x a0 the Hessian of F(|p|^2/a0^2) has eigenvalues 2 mu(x)/a0^2 (across) and "
      "2 (x mu)'(x)/a0^2 (along): differentiating twice introduces a0^-2",
      sp.simplify(Hs[1, 1] - 2 * mu(x) / a0 ** 2) == 0 and sp.simplify(Hs[0, 0] - 2 * sp.diff(x * mu(x), x) / a0 ** 2) == 0
      and sp.simplify(Hs[0, 1]) == 0)
import random
random.seed(26)
Afun = lambda q1, q2, A0: (lambda m_: (m_ * q1, m_ * q2))((sp.sqrt(q1 ** 2 + q2 ** 2) / A0) / (sp.sqrt(q1 ** 2 + q2 ** 2) / A0 + 1))
mono, bound = True, True
for _ in range(400):
    A0 = sp.Rational(random.randint(1, 50), 10)
    pa = [sp.Rational(random.randint(-200, 200), 17) for _ in range(2)]
    pb = [sp.Rational(random.randint(-200, 200), 17) for _ in range(2)]
    if pa == pb:
        continue
    Aa, Ab = Afun(*pa, A0), Afun(*pb, A0)
    mono &= sp.N((Aa[0] - Ab[0]) * (pa[0] - pb[0]) + (Aa[1] - Ab[1]) * (pa[1] - pb[1]), 30) > 0
    bound &= sp.N(Aa[0] ** 2 + Aa[1] ** 2 - pa[0] ** 2 - pa[1] ** 2, 30) <= 0
check("T5.4 A(p) = mu(|p|/a0) p is strictly monotone, (A(p) - A(q)).(p - q) > 0 for p != q (400 exact rational samples, "
      "random a0), and |A(p)| <= |p|, so the weak form is defined on H^1 and two weak solutions with one trace have equal gradients",
      mono and bound)

# ---- Theorem 6: the single-potential reading
z = sp.symbols("z", real=True)
def deflection(gfun, gamma=1):
    return sp.simplify((1 + gamma) / c ** 2 * sp.integrate(gfun(sp.sqrt(b ** 2 + z ** 2)) * b / sp.sqrt(b ** 2 + z ** 2), (z, -sp.oo, sp.oo)))
check("T6.1 with g_00 = -(1 + 2 Phi/c^2), g_ij = (1 - 2 Phi/c^2) delta_ij (gamma = 1), a Newtonian point mass deflects light by 4 G M/(b c^2)",
      sp.simplify(deflection(lambda R: G * M / R ** 2) - 4 * G * M / (b * c ** 2)) == 0)
check("T6.2 in the deep field g_t = sqrt(G M a0)/r gives the constant deflection 2 pi sqrt(G M a0)/c^2 (Milgrom's result)",
      sp.simplify(deflection(lambda R: sp.sqrt(G * M * a0) / R) - 2 * sp.pi * sp.sqrt(G * M * a0) / c ** 2) == 0)
check("T6.3 so the lensing mass equals the dynamical mass: the deflection is the integral of the same g_t that sets the rotation curve, and a "
      "GR lens of mass profile M_dyn(r) = g_t r^2/G gives the identical integral",
      sp.simplify(deflection(lambda R: G * (fwd.subs(gs, G * M / R ** 2) * R ** 2 / G) / R ** 2) - deflection(lambda R: fwd.subs(gs, G * M / R ** 2))) == 0)
check("T6.4 in a galaxy (v = 200 km/s) the EM factor departs from 1 by about 2|Phi|/c^2 ~ 1e-6, so it does not enter the static dynamics",
      abs(float(2 * (2e5) ** 2 / (2.998e8) ** 2) - 8.9e-7) < 1e-7)

# ---- Which function is added? (Setting): H = F - y, and the weights of the literal additions
Q = sp.Function("Psi")(X1, X2, X3)
LEH = (sum(sp.diff(Q, v_) ** 2 for v_ in (X1, X2, X3)) - 2 * sum(sp.diff(P, v_) * sp.diff(Q, v_) for v_ in (X1, X2, X3))) / (8 * sp.pi * G)
eP = euler_equations(LEH + L, [P, Q], [X1, X2, X3])
target2 = sum(sp.diff((1 + mu(xg)) * g_, v_) for g_, v_ in zip(grad, (X1, X2, X3))) / (4 * sp.pi * G) - rho
check("W1 adding F (Paper VIII) literally to the curvature term for the same potential gives Psi = Phi and div[(1 + mu) grad Phi] = "
      "4 pi G rho: weight 1 + mu, not mu",
      sp.simplify(eP[0].lhs.subs(Q, P).doit() - target2) == 0)
LII = -a0 ** 2 / (8 * sp.pi * G) * F(Y) / 2 - rho * P
eII = euler_equations(LEH + LII, [P, Q], [X1, X2, X3])
target3 = sum(sp.diff((1 + mu(xg) / 2) * g_, v_) for g_, v_ in zip(grad, (X1, X2, X3))) / (4 * sp.pi * G) - rho
check("W2 adding F_II = F/2 (Paper II) literally gives weight 1 + mu/2",
      sp.simplify(eII[0].lhs.subs(Q, P).doit() - target3) == 0)
Hf = F(y) - y
check("W3 H = F - y = 2 F_II - y has H(0) = 0 and H'(y) = mu(sqrt y) - 1, the derivative the static equation fixes",
      Hf.subs(y, 0) == 0 and sp.simplify(sp.diff(Hf, y) - (mu(sp.sqrt(y)) - 1)) == 0
      and sp.simplify(Hf - (2 * (F(y) / 2) - y)) == 0)

print(f"\n{sum(ok)}/{len(ok)} checks passed")
