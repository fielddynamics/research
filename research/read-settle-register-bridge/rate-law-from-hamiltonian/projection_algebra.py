"""Exact checks for 'The Local Settlement Rate Law as a Capacity-Weighted Gradient Flow'.

Every identity in the note, plus the audit checks that fix its scope:
the Hamiltonian (1) does not supply W, the linear drive is the k = 1 premise,
and the vector lift is not unique (its equilibrium is).

Run: python projection_algebra.py   (sympy)
These are checks of the algebra, not of the physical premises.
"""
import sympy as sp

checks = []


def check(name, cond):
    assert bool(cond), name
    checks.append(name)
    print("PASS", name)


b, x, kap, w0, n, m0, pb, k, lam = sp.symbols("b x kappa omega0 n m0 p_b k lam", positive=True)

W = -b - sp.log(1 - b)
V = W - x * b
flow = kap * (x * (1 - b) - b)
bstar = x / (1 + x)

# Work potential
check("W(0) = 0", sp.simplify(W.subs(b, 0)) == 0)
check("W'(b) = b/(1-b)", sp.simplify(sp.diff(W, b) - b / (1 - b)) == 0)
check("W''(b) = 1/(1-b)^2 > 0", sp.simplify(sp.diff(W, b, 2) - 1 / (1 - b) ** 2) == 0)

# Rate law as gradient flow with mobility kappa(1-b)
check("V_eff'(b) = b/(1-b) - x", sp.simplify(sp.diff(V, b) - (b / (1 - b) - x)) == 0)
check("gradient flow = kappa[x(1-b) - b]", sp.simplify(-kap * (1 - b) * sp.diff(V, b) - flow) == 0)
check("unique equilibrium b* = x/(1+x)", sp.solve(sp.Eq(flow, 0), b) == [bstar])
check("linearisation slope -kappa(1+x)", sp.simplify(sp.diff(flow, b) + kap * (1 + x)) == 0)
check("dissipation dV/dt = -kappa(1-b) V'^2",
      sp.simplify(sp.diff(V, b) * flow + kap * (1 - b) * sp.diff(V, b) ** 2) == 0)

# Theorem: W is fixed by requiring this flow (the logic runs from the flow to W)
Wf = sp.Function("W")
sol = sp.dsolve(sp.Eq(-(1 - b) * (Wf(b).diff(b) - x), x * (1 - b) - b), Wf(b), ics={Wf(0): 0})
# dsolve writes -b - log(b - 1) + i*pi, which equals W on [0, 1); compare values
check("matching the flow fixes W uniquely",
      all(abs(complex((sol.rhs - W).subs(b, v).evalf())) < 1e-12 for v in [0, sp.Rational(1, 7), sp.Rational(1, 2), sp.Rational(9, 10)]))

# Elimination recovers the AQUAL energy
Vstar = sp.simplify(V.subs(b, bstar))
check("V_eff(b*) = -x + ln(1+x)", sp.simplify(Vstar - (-x + sp.log(1 + x))) == 0)
y = sp.symbols("y", positive=True)
F = y - 2 * sp.sqrt(y) + 2 * sp.log(1 + sp.sqrt(y))
Eeff = x ** 2 / 2 + Vstar
check("x^2/2 + V_eff(b*) = F(x^2)/2", sp.simplify(Eeff - F.subs(y, x ** 2) / 2) == 0)
check("b* minimises V_eff (V'' > 0 at b*)", sp.simplify(sp.diff(V, b, 2).subs(b, bstar)) == (1 + x) ** 2)
check("envelope: dE/dx = x mu(x), the AQUAL current", sp.simplify(sp.diff(Eeff, x) - x * x / (1 + x)) == 0)

# Audit: the Hamiltonian H = omega(b) n + p_b^2/(2 m(b)) - x b does not contain W
H = w0 * (1 - b) * n + pb ** 2 * (1 - b) / (2 * m0) - x * b
check("fast-mode term gives only a constant force -omega0 n", sp.diff(w0 * (1 - b) * n, b) == -w0 * n)
check("at p_b = 0 the b-force from H is linear (no log term)",
      sp.simplify(sp.diff(H.subs(pb, 0), b, 2)) == 0)

# Audit: the linear drive is the k = 1 premise. Drive -x^k b gives odds x^k.
Vk = W - x ** k * b
bk = sp.solve(sp.Eq(sp.diff(Vk, b), 0), b)[0]
check("drive -x^k b gives odds b*/(1-b*) = x^k", sp.simplify(bk / (1 - bk) - x ** k) == 0)

# Audit: lattice-gas (Langmuir) entropy also gives b* = x/(1+x), with drive ln x,
# so the equilibrium alone does not fix the rate law or W.
FL = b * sp.log(b) + (1 - b) * sp.log(1 - b) - b * sp.log(x)
check("lattice-gas free energy has the same equilibrium",
      sp.solve(sp.Eq(sp.diff(FL, b), 0), b) == [bstar])

# Audit: the vector lift is not unique. lam(|q|p - |p|q) is isotropic,
# vanishes on aligned states, and leaves the equilibrium unchanged.
p = sp.Matrix(sp.symbols("p1:4", real=True))
q = sp.Matrix(sp.symbols("q1:4", real=True))
extra = lam * (q.norm() * p - p.norm() * q)
aligned = {q[i]: b * p[i] / p.norm() for i in range(3)}
check("extra term vanishes on aligned q = b p/|p|", sp.simplify(extra.subs(aligned)) == sp.zeros(3, 1))
qstar = {q[i]: p[i] / (1 + p.norm()) for i in range(3)}
base = (1 - q.norm()) * p - q
check("equilibrium p/(1+|p|) survives the extra term",
      sp.simplify((base + extra).subs(qstar)) == sp.zeros(3, 1))

# Vector law is itself a gradient flow of W(|q|) - p.q with mobility kappa(1-|q|)
r = q.norm()
Wv = -r - sp.log(1 - r)
grad = sp.Matrix([sp.diff(Wv - p.dot(q), qi) for qi in q])
check("vector law = -kappa(1-|q|) grad[W(|q|) - p.q]",
      sp.simplify(-(1 - r) * grad - base) == sp.zeros(3, 1))

print(f"\n{len(checks)}/{len(checks)} checks passed.")
