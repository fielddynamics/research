"""Why the SST adds F(y) - y and not F(y): 30 checks.

The question: the papers write the SST with F(y) in the action, and Proof 13
(revision 2) writes H(y) = F(y) - y. Which is right, and does anything change?

The checks start from no assumption about the answer. They compute what the
curvature term R/16 pi G contributes when Phi is the metric's own clock
potential (the lapse), what the papers did when they varied the action, what
each candidate added function gives, and what the real SPARC data say.

Run:  python -m pytest -q test_sst_added_function.py
"""
from functools import lru_cache
from pathlib import Path
import re

import numpy as np
import sympy as sp
from sympy.calculus.euler import euler_equations

ROOT = Path(__file__).resolve().parents[2]

y, x, t, s = sp.symbols("y x t s", positive=True)
G, a0, M, r, rho = sp.symbols("G a_0 M r rho", positive=True)
X1, X2, X3 = sp.symbols("X1 X2 X3")
XS = (X1, X2, X3)


def mu(v):
    return v / (v + 1)


def F(v):
    return v - 2 * sp.sqrt(v) + 2 * sp.log(1 + sp.sqrt(v))


P = sp.Function("Phi")(*XS)     # clock potential (lapse)
Q = sp.Function("Psi")(*XS)     # ruler potential
grad = lambda f: [sp.diff(f, v) for v in XS]
dot = lambda f, g: sum(sp.diff(f, v) * sp.diff(g, v) for v in XS)
lap = lambda f: sum(sp.diff(f, v, 2) for v in XS)
Y = dot(P, P) / a0**2
XG = sp.sqrt(dot(P, P)) / a0
K = a0**2 / (8 * sp.pi * G)
# static curvature part of sqrt(-g) R / 16 pi G at second order (checked in B)
CURV = (dot(Q, Q) - 2 * dot(P, Q)) / (8 * sp.pi * G)


def weighted_poisson(weight):
    """(1/4 pi G) div[weight grad Phi] - rho, the target Phi-equation."""
    return sum(sp.diff(weight * gc, v) for gc, v in zip(grad(P), XS)) / (4 * sp.pi * G) - rho


@lru_cache(maxsize=None)
def full_equations(name):
    """Euler-Lagrange equations of curvature + added term + matter, varying Phi AND Psi."""
    added = {"F": F(Y), "F/2": F(Y) / 2, "F-y": F(Y) - Y, "none": 0}[name]
    L = CURV - K * added - rho * P
    eP, eQ = euler_equations(L, [P, Q], XS)
    return eP.lhs, eQ.lhs


def on_diagonal(expr):
    return sp.simplify(expr.subs(Q, P).doit())


# ---------------------------------------------------------------- A. ingredients
def test_01_F_is_the_energy_of_mu():
    assert F(sp.Integer(0)) == 0
    assert sp.simplify(sp.diff(F(y), y) - mu(sp.sqrt(y))) == 0


def test_02_F_already_contains_newton_at_high_acceleration():
    assert sp.limit(F(y) / y, y, sp.oo) == 1


def test_03_F_deep_field_is_two_thirds_y_to_three_halves():
    assert sp.limit(F(y) / y**sp.Rational(3, 2), y, 0) == sp.Rational(2, 3)


def test_04_mu_runs_from_zero_to_one():
    assert sp.limit(mu(x), x, 0) == 0 and sp.limit(mu(x), x, sp.oo) == 1


# ------------------------------------------- B. curvature already contains Newton
def test_05_exact_curvature_density_of_the_static_metric():
    T = sp.symbols("T")
    co = [T, *XS]
    g = sp.diag(-sp.exp(2 * P), sp.exp(-2 * Q), sp.exp(-2 * Q), sp.exp(-2 * Q))
    gi = g.inv()
    Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], co[c]) + sp.diff(g[d, c], co[b]) - sp.diff(g[b, c], co[d]))
                 for d in range(4)) / 2 for c in range(4)] for b in range(4)] for a in range(4)]
    ric = lambda b, c: sum(sp.diff(Gam[a][b][c], co[a]) - sp.diff(Gam[a][b][a], co[c])
                           + sum(Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a] for d in range(4))
                           for a in range(4))
    R = sum(gi[b, c] * ric(b, c) for b in range(4) for c in range(4))
    div = sum(sp.diff(sp.exp(-Q) * sp.diff(sp.exp(P), v), v) for v in XS)
    assert sp.simplify(sp.exp(P - 3 * Q) * R - (sp.exp(P - Q) * (4 * lap(Q) - 2 * dot(Q, Q)) - 2 * div)) == 0


def test_06_its_quadratic_part_is_the_curvature_lagrangian():
    e = sp.symbols("e")
    dens = sp.exp(e * (P - Q)) * (4 * e * lap(Q) - 2 * e**2 * dot(Q, Q))
    ser = sp.expand(sum(sp.diff(dens, e, k).subs(e, 0) / sp.factorial(k) * e**k for k in range(3)))
    rest = sp.expand(ser.coeff(e, 2) - (2 * dot(Q, Q) - 4 * dot(P, Q)))
    assert all(sp.simplify(q.lhs) == 0 for q in euler_equations(rest, [P, Q], XS))   # a divergence
    assert sp.simplify(CURV - sp.expand(2 * dot(Q, Q) - 4 * dot(P, Q)) / (16 * sp.pi * G)) == 0


def test_07_on_equal_potentials_curvature_is_the_newtonian_energy():
    assert sp.simplify(CURV.subs(Q, P) + K * Y) == 0          # = -(a0^2/8 pi G) y


def test_08_curvature_alone_is_newton():
    eP, eQ = full_equations("none")
    assert sp.simplify(eQ * 4 * sp.pi * G - lap(P - Q)) == 0   # Psi = Phi
    assert sp.simplify(on_diagonal(eP) - weighted_poisson(1)) == 0


def test_09_curvature_term_depends_on_the_clock_potential():
    eP_curv = euler_equations(CURV, [P, Q], XS)[0].lhs
    assert sp.simplify(eP_curv) != 0                           # cannot be skipped when varying Phi


# ----------------------------------------------------- C. what the papers did
def test_10_varying_only_F_reproduces_the_papers_equation():
    eP = euler_equations(-K * F(Y) - rho * P, [P], XS)[0].lhs
    assert sp.simplify(eP - weighted_poisson(mu(XG))) == 0


def _text(rel):
    return re.sub(r"\s+", " ", (ROOT / rel).read_text(encoding="utf-8", errors="ignore"))


def test_11_RAR_letter_varies_only_the_F_term():
    assert "variation of the $F(y)$ term with respect to $\\Phi$" in _text(
        "papers/letter-radial-acceleration-relation-sparc/letter.tex")


def test_12_L3_supplement_writes_F_and_calls_Phi_the_metric_potential():
    txt = _text("papers/letter-3-field-closure-of-tetrad-frame/Supplementary/supplementary_covariant_completion.tex")
    assert "\\frac{a_0^2}{8\\pi G}\\,F(y)" in txt
    assert "The potential $\\Phi$ is not a new field" in txt
    assert "g_{00} = -(1 + 2\\Phi/c^2)" in txt


# ------------------------------------------- D. adding F literally (as written)
def test_13_literal_F_gives_weight_one_plus_mu():
    eP, eQ = full_equations("F")
    assert sp.simplify(eQ * 4 * sp.pi * G - lap(P - Q)) == 0
    assert sp.simplify(on_diagonal(eP) - weighted_poisson(1 + mu(XG))) == 0


XF = ((s - 1) + sp.sqrt((s - 1)**2 + 8 * s)) / 4                # (1 + mu) x = s
XF2 = ((2 * s - 2) + sp.sqrt((2 * s - 2)**2 + 24 * s)) / 6      # (1 + mu/2) x = s
XH = (s + sp.sqrt(s**2 + 4 * s)) / 2                            # mu x = s


def test_14_spherical_roots_solve_their_flux_laws():
    assert sp.simplify((1 + mu(XF)) * XF - s) == 0
    assert sp.simplify((1 + mu(XF2) / 2) * XF2 - s) == 0
    assert sp.simplify(mu(XH) * XH - s) == 0


def test_15_literal_F_halves_gravity_near_a_star():
    assert sp.limit(XF / s, s, sp.oo) == sp.Rational(1, 2)


def test_16_literal_F_loses_flat_rotation_curves():
    assert sp.limit(XF / s, s, 0) == 1                     # deep field: plain Newton, Keplerian fall-off


def test_17_no_choice_of_G_rescues_literal_F():
    # Doubling G restores the strong field, but the deep field is then Keplerian with 2G:
    # v^2 -> 2GM/r, so the rotation speed falls to zero instead of levelling off.
    v4 = (r * a0 * XF.subs(s, 2 * G * M / (r**2 * a0)))**2
    assert sp.limit(v4, r, sp.oo) == 0                     # no flat speed, v -> 0


def test_18_earths_year_would_be_root_two_years():
    GM, rE = 1.32712440018e20, 1.495978707e11
    sN = GM / rE**2 / 1.2e-10
    xf = float(XF.subs(s, sN))
    assert abs(np.sqrt(sN / xf) - np.sqrt(2)) < 1e-6       # period ratio = sqrt(g_N/g)


# -------------------------------------------------- E. Paper II's F/2
def test_19_F_over_two_gives_weight_one_plus_half_mu():
    eP, _ = full_equations("F/2")
    assert sp.simplify(on_diagonal(eP) - weighted_poisson(1 + mu(XG) / 2)) == 0


def test_20_F_over_two_gives_two_thirds_gravity_and_no_flat_curves():
    assert sp.limit(XF2 / s, s, sp.oo) == sp.Rational(2, 3)
    assert sp.limit(XF2 / s, s, 0) == 1


# -------------------------------------------------- F. the general rule
def test_21_any_added_function_A_gives_weight_one_plus_A_prime():
    c1, c2, c3 = sp.symbols("c1 c2 c3")
    A = lambda v: c1 * v + c2 * v**2 + c3 * v**sp.Rational(3, 2)
    eP, _ = euler_equations(CURV - K * A(Y) - rho * P, [P, Q], XS)
    Ap = sp.diff(A(y), y).subs(y, Y)
    assert sp.simplify(eP.lhs.subs(Q, P).doit() - weighted_poisson(1 + Ap)) == 0


def test_22_weight_mu_forces_A_equal_F_minus_y():
    A = sp.integrate(mu(sp.sqrt(t)) - 1, (t, 0, y))
    assert sp.simplify(A - (F(y) - y)) == 0


def test_23_F_minus_y_gives_the_papers_equation_with_full_variation():
    eP, eQ = full_equations("F-y")
    assert sp.simplify(eQ * 4 * sp.pi * G - lap(P - Q)) == 0      # gamma = 1 kept
    assert sp.simplify(on_diagonal(eP) - weighted_poisson(mu(XG))) == 0


def test_24_F_minus_y_keeps_newton_and_flat_curves():
    assert sp.limit(XH / s, s, sp.oo) == 1
    v4 = (r * a0 * XH.subs(s, G * M / (r**2 * a0)))**2
    assert sp.simplify(sp.limit(v4, r, sp.oo) - G * M * a0) == 0


def test_25_total_energy_is_F_and_the_added_part_is_negative():
    yy = np.linspace(1e-6, 50, 400)
    Fn = yy - 2 * np.sqrt(yy) + 2 * np.log1p(np.sqrt(yy))
    assert np.all(Fn >= 0) and np.all(Fn - yy <= 0)               # H = F - y <= 0, curvature + H = F >= 0


# ------------------------------------------------------- G. the data
def _sparc():
    d = np.genfromtxt(ROOT / "papers/letter-radial-acceleration-relation-sparc/supplementary/sparc_rar.csv",
                      delimiter=",", names=True, dtype=None, encoding=None)
    return d["g_bar_ms2"] / 1.2e-10, d["g_obs_ms2"]


def _residual(xf):
    sb, go = _sparc()
    xr = sp.lambdify(s, xf, "numpy")(sb)
    res = np.log10(go / (1.2e-10 * xr))
    return res.mean(), res.std()


def test_26_F_minus_y_reproduces_the_published_SPARC_numbers():
    m, sd = _residual(XH)
    assert round(m, 3) == -0.027 and round(sd, 3) == 0.181


def test_27_literal_F_misses_SPARC_by_a_factor_of_three():
    m, _ = _residual(XF)
    assert m > 0.5                     # predicted pull too weak by 10**0.52 = 3.3 on average
    assert m > _residual(s)[0]         # worse even than plain Newton without a0


# --------------------------------------- H. the framework's own later proofs
def test_28_proof_14_already_finds_f_equal_a0_squared_F_minus_y():
    txt = _text("proofs/sst-covariant-time-leg/sst_covariant_time_leg.tex")
    assert "f(a) = a_0^2\\big[F(y) - y\\big]" in txt
    a = sp.symbols("a", positive=True)
    f = a0**2 * (F(a**2 / a0**2) - a**2 / a0**2)
    assert sp.simplify(1 + sp.diff(f, a) / (2 * a) - mu(a / a0)) == 0   # Blanchet-Marsat mu_total


def test_29_khronon_and_mountain_scale_proofs_use_F_minus_y():
    assert "f(a) = a_0^2[F(y) - y]" in _text("proofs/sst-khronon-preferred-frame/sst_khronon_preferred_frame.tex")
    assert "[F(\\bar y) - \\bar y]" in _text("proofs/sst-mountain-scale/sst_mountain_scale.tex")


def test_30_proof_13_revision_2_writes_H_equal_F_minus_y():
    assert "H(y)&=F(y)-y" in _text("proofs/sst-quasi-static-limit/sst_quasi_static.tex")
