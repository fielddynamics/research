#!/usr/bin/env python3
"""
GP-10  Antechamber spectral selection and the coupled junction

Independent checks of every number stated in README.md: the isometry group,
the section moments and analytic band, mesh-aligned finite-volume cutoffs and
their refinement, the parity premise, the three-groove reflection and
transmission bounds in the exact segment and compliance models, the Born
character sum, the passage cutoffs and decay, the three-subdomain Schur
complement, the doorway overlaps and doublet splitting, and passivity and
reciprocity of the chain with their counterexamples; then the regression
suite in tests/ as one further check.
Prints PASS/FAIL per check and exits non-zero on any failure. ASCII only.

Run from this folder:  python verify_gp10_antechamber_junction.py
"""
import itertools
import math
import re
import subprocess
import sys

import numpy as np

import model as m

RESULTS = []


def check(name, ok):
    RESULTS.append(bool(ok))
    print("[%s] %s" % ("PASS" if ok else "FAIL", name))


def kof(f):
    return 2.0 * math.pi * f / m.C


# --- Theorem 1(a): isometries -----------------------------------------------
sides = sorted([m.W2_AC, m.H_AC, m.L_AC])
distinct = sides[1] - sides[0] > 0.1 and sides[2] - sides[1] > 0.1
y_excluded = abs(m.H_W - (m.H_AC - m.H_W)) > 0.5
kept = [np.diag(s) for s in itertools.product((1, -1), repeat=3) if s[1] == 1]
orders = [next(n for n in range(1, 25) if np.allclose(np.linalg.matrix_power(g, n), np.eye(3))) for g in kept]
check("T1a isometries lie in C2 x C2: hull box sides %.3f, %.3f, %.3f m distinct, y-flip moves the step "
      "(%.3f vs %.3f m); element orders %s" % (sides[0], sides[1], sides[2], m.H_W, m.H_AC - m.H_W, orders),
      distinct and y_excluded and len(kept) == 4 and set(orders) <= {1, 2})

# --- Theorem 1(b): moments and band ------------------------------------------
a, m1, m2, x2 = m.section_moments()
pts, wts = np.polynomial.legendre.leggauss(40)
qa = qm1 = qm2 = qx2 = 0.0
for (y0, y1, w) in ((0.0, m.H_W, m.W1_AC), (m.H_W, m.H_AC, m.W2_AC)):
    y = y0 + 0.5 * (y1 - y0) * (pts + 1)
    wy = 0.5 * (y1 - y0) * wts
    qa += w * wy.sum()
    qm1 += w * (wy * y).sum()
    qm2 += w * (wy * y * y).sum()
    qx2 += w ** 3 / 12 * wy.sum()
err = max(abs(a - qa), abs(m1 - qm1), abs(m2 - qm2), abs(x2 - qx2))
check("T1b moments A = %.6f m^2, M1 = %.6f m^3, M2 = %.6f m^4, X2 = %.6f m^4 (quadrature err %.1e)"
      % (a, m1, m2, x2, err), err < 1e-12 and abs(a - m.A_AC) < 1e-12)
fe, fol, fou = m.band()
check("T1b bounds: f_e1 <= %.4f, %.4f <= f_o1 <= %.4f Hz; band (48.74, 103.87) Hz conservatively rounded"
      % (fe, fol, fou), fe < 48.74 and fol > 103.87 and fe < fol < fou)
check("T1b overlap with GP-9's band (25.64162, 81.81427) Hz is (48.74, 81.81) Hz", fe < 48.74 and 81.81427 < fol)

# --- Finite-volume refinement ----------------------------------------------
table = []
for r in (1, 2, 3, 4):
    lam, vec, perm, mass, _ = m.section_fv(r)
    even, odd, perr = m.classify(lam, vec, perm, mass)
    table.append((r, m.hz(even[0]), m.hz(even[1]), m.hz(odd[0]), perr, abs(lam[0])))
r4 = table[-1]
inside = all(t[1] <= fe and fol <= t[3] <= fou for t in table)
check("FV r=4 (mesh-aligned): even %.2f, %.2f Hz; odd %.2f Hz; every level inside the T1b bounds"
      % (r4[1], r4[2], r4[3]), inside and all(t[5] < 1e-8 for t in table))
drift = max(abs(table[-1][i] - table[-2][i]) for i in (1, 2, 3))
mono = all(table[i + 1][j] >= table[i][j] for i in range(3) for j in (1, 2, 3))
check("FV refinement r=3 -> 4 moves each cutoff by <= %.3f Hz, monotonically upward" % drift, drift < 0.06 and mono)
check("FV exact reflection: parity error <= %.1e on every mode" % max(t[4] for t in table),
      max(t[4] for t in table) < 1e-10)
_, vs, _, ms, xys = m.section_fv(2)
_, va, _, ma, xya = m.section_fv(2, hw_west=100.0 * m.INCH)
sym_min = m.probe_overlaps(vs[:, 1:8], ms, xys).min(axis=1).max()
asym_min = m.probe_overlaps(va[:, 1:8], ma, xya).min(axis=1).min()
check("T1b necessity: symmetric section, every mode blind to the odd or the even probe (%.1e); W wainscot "
      "3 in lower, every mode sees both (>= %.4f)" % (sym_min, asym_min), sym_min < 1e-12 and asym_min > 1e-3)

# --- Theorem 2: three grooves ----------------------------------------------
rng = np.random.default_rng(10)
worst_ratio, worst_t, n_cases, maxerr = 0.0, -1.0, 0, 0.0
for f in np.linspace(5.0, 130.0, 60):
    k = kof(f)
    for name in ("segment", "compliance"):
        for _ in range(4):
            mm, eta = m.grooves(k, name, pitch=rng.uniform(m.GROOVE_B + 0.02, 1.2), lead=rng.uniform(0.05, 0.6))
            s = m.scatter(mm, m.A_AC, m.A_AC)
            maxerr = max(maxerr, abs(np.linalg.det(mm) - 1), np.linalg.norm(mm.conj().T @ m.J @ mm - m.J),
                         np.linalg.norm(s.conj().T @ s - np.eye(2)), abs(s[0, 1] - s[1, 0]))
            worst_ratio = max(worst_ratio, abs(s[0, 0]) ** 2 / math.tanh(eta) ** 2)
            worst_t = max(worst_t, 1 / math.cosh(eta) ** 2 - abs(s[1, 0]) ** 2)
            n_cases += 1
check("T2a %d cascades (exact segments and compliances): det 1, J-unitary, S unitary and symmetric (err %.1e)"
      % (n_cases, maxerr), maxerr < 1e-10)
check("T2a R <= tanh^2(sum eta), T >= sech^2(sum eta) at every position (max R/bound %.4f)" % worst_ratio,
      worst_ratio <= 1 + 1e-10 and worst_t <= 1e-10)
vals = []
for f in (20.0, 50.0):
    for name in ("segment", "compliance"):
        vals.append(math.tanh(m.grooves(kof(f), name)[1]) ** 2)
check("T2a application: R <= %.3f%% / %.3f%% at 20 Hz, %.2f%% / %.2f%% at 50 Hz (segment / compliance)"
      % tuple(100 * v for v in vals), vals[0] < 4.2e-3 and vals[2] < 2.4e-2)
kd = [math.pi / 3, 2 * math.pi / 3, math.pi, math.pi / 2]
f3 = [abs(sum(np.exp(2j * j * t) for j in range(3))) / 3 for t in kd]
check("T2b Born sum |F3| = 0, 0 at kd = pi/3, 2pi/3; 1 at kd = pi; 1/3 at pi/2",
      f3[0] < 1e-14 and f3[1] < 1e-14 and abs(f3[2] - 1) < 1e-14 and abs(f3[3] - 1 / 3) < 1e-14)
f_null = m.C / (6 * m.GROOVE_PITCH)
s_null = m.scatter(m.grooves(kof(f_null), "segment")[0], m.A_AC, m.A_AC)
check("T2b first Born null at %.2f Hz: exact-segment transmission %.7f, a null of reflection, not of S21"
      % (f_null, abs(s_null[1, 0]) ** 2), abs(s_null[1, 0]) ** 2 > 0.99999)
lo = []
for f in (0.25, 1.0):
    s_seg = m.scatter(m.grooves(kof(f), "segment")[0], m.A_AC, m.A_AC)
    s_cmp = m.scatter(m.grooves(kof(f), "compliance")[0], m.A_AC, m.A_AC)
    lo.append(abs(s_seg[0, 0]) / abs(s_cmp[0, 0]))
ratio = (2 * m.A_AC + m.GROOVE_DA) / (m.A_AC + m.GROOVE_DA)
check("T2 model choice: at low frequency the open-faced groove reflects %.4f times the compliance-only model "
      "((2A + dA)/(A + dA) = %.4f): the series inertance is the same order" % (lo[0], ratio),
      abs(lo[0] - ratio) < 2e-3 * ratio)
w = np.exp(2j * math.pi / 3)
fourier = np.array([[w ** (p * q) for q in range(3)] for p in range(3)]) / math.sqrt(3)
proj = np.eye(3) - np.outer(fourier[0], fourier[0].conj())
check("T2b I - P0 is a rank-2 projector on C^3; the single-mode device acts on C^2",
      np.linalg.matrix_rank(proj) == 2 and np.allclose(proj @ proj, proj))
s_inf = m.scatter(m.shunt(1e12), m.A_AC, m.A_AC)
check("T2 necessity: an unbounded admittance (closed stub at its pole) gives |S21| = %.1e" % abs(s_inf[1, 0]),
      abs(s_inf[1, 0]) < 1e-10)
s14 = [q for q in range(21) if q % 3]
f14 = [sum(np.exp(2j * math.pi * q * dd / 21) for q in s14) / 14 for dd in (0, 7, 14)]
check("T2b GP-4 aliases: F14(0) = 1, F14(7) = F14(14) = -1/2",
      abs(f14[0] - 1) < 1e-13 and abs(f14[1] + 0.5) < 1e-13 and abs(f14[2] + 0.5) < 1e-13)

# --- Theorem 3: passages ----------------------------------------------------
fmax = m.C / (2 * m.H_PASS_MAX)
f1, f2 = m.passage_cutoff(m.W_P1, m.H_P1), m.passage_cutoff(m.W_P2, m.H_P2)
e50, e82 = m.evanescent(50, m.L_P2, m.W_P2, m.H_P2), m.evanescent(81.81, m.L_P2, m.W_P2, m.H_P2)
check("T3 cutoffs: %.2f Hz for any passage with both sides <= 48.6 in; P1 %.2f, P2 %.2f Hz (illustrative)"
      % (fmax, f1, f2), fmax > 138.9 and f1 > fmax and f2 > fmax)
check("T3 decay across P2: %.2e at 50 Hz, %.2e at 81.81 Hz" % (e50, e82), e50 < 8e-4 and e82 < 1.6e-3)

# --- Theorem 4: three subdomains ------------------------------------------
worst_sing, worst_full, worst_ctrl, worst_sym = 0.0, 0.0, 1.0, 0.0
for seed in range(5):
    dd = m.ThreeDomains(seed)
    for lam in dd.global_eigs[1:7]:
        sv = np.linalg.svd(dd.reduced(lam), compute_uv=False)
        svf = np.linalg.svd(dd.full(lam), compute_uv=False)
        worst_sing = max(worst_sing, sv[-1] / sv[0])
        worst_full = max(worst_full, svf[-1] / svf[0])
        s_ac = dd.maps(lam)[1]
        worst_sym = max(worst_sym, np.linalg.norm(s_ac - s_ac.T))
    for lo, hi in zip(dd.global_eigs[1:6], dd.global_eigs[2:7]):
        sv = np.linalg.svd(dd.reduced(0.5 * (lo + hi)), compute_uv=False)
        worst_ctrl = min(worst_ctrl, sv[-1] / sv[0])
check("T4 reduced and full secular matrices singular at the global eigenvalues (rel. sv <= %.1e, %.1e); "
      "Antechamber map symmetric (%.1e)" % (worst_sing, worst_full, worst_sym),
      worst_sing < 1e-6 and worst_full < 1e-6 and worst_sym < 1e-10)
check("T4 control: regular midway between eigenvalues (rel. sv >= %.2e)" % worst_ctrl, worst_ctrl > 1e-4)
dd = m.ThreeDomains(0)
foster = -np.inf
for lam0 in (0.1, 0.25, 0.4):
    h = 1e-6
    ds = (dd.maps(lam0 + h)[1] - dd.maps(lam0 - h)[1]) / (2 * h)
    foster = max(foster, np.max(np.linalg.eigvalsh(0.5 * (ds + ds.T))))
a_ii = dd.l2[np.ix_(dd.ac_int, dd.ac_int)]
ainv = np.linalg.inv(a_ii - 0.5 * np.min(np.linalg.eigvalsh(a_ii)) * np.eye(len(dd.ac_int)))
r2, cs = np.random.default_rng(7), 0.0
for _ in range(200):
    v1 = dd.l2[np.ix_(dd.ac_int, [0, 1])] @ r2.normal(size=2)
    v2 = dd.l2[np.ix_(dd.ac_int, [7, 8])] @ r2.normal(size=2)
    cs = max(cs, (v1 @ ainv @ v2) ** 2 / ((v1 @ ainv @ v1) * (v2 @ ainv @ v2)))
check("T4 Foster: largest eigenvalue of dS/dlam = %.4f < 0; mediator Cauchy-Schwarz ratio <= %.4f"
      % (foster, cs), foster < 0 and cs <= 1 + 1e-12)

# --- Theorem 5: doorway ----------------------------------------------------
pts, wts = np.polynomial.legendre.leggauss(24)
xq = 0.5 * (m.DOOR_X2 - m.DOOR_X1) * pts + 0.5 * (m.DOOR_X2 + m.DOOR_X1)
wxq = 0.5 * (m.DOOR_X2 - m.DOOR_X1) * wts
zq, wzq = 0.5 * m.DOOR_Z2 * (pts + 1), 0.5 * m.DOOR_Z2 * wts
qerr, classes = 0.0, set()
for n in itertools.product(range(5), range(3), range(3)):
    if n == (0, 0, 0):
        continue
    g = m.overlap(n)
    gq = m.kc_norm(n) * np.sum(wxq * np.cos(n[0] * math.pi * xq / m.L_KC)) * np.sum(
        wzq * np.cos(n[2] * math.pi * zq / m.H_KC))
    qerr = max(qerr, abs(g - gq))
    if abs(g) > 1e-4:
        classes.add(tuple(q % 2 for q in n))
check("T5a overlap closed form against quadrature (err %.1e); %d of 8 parity classes couple" % (qerr, len(classes)),
      qerr < 1e-13 and len(classes) == 8)
ratios, dark, bright, degen = [], 0.0, 0.0, 0.0
for k in range(4):
    degen = max(degen, abs(m.kc_freq((2, 2, k)) - m.kc_freq((4, 1, k))))
    g = np.array([m.overlap((2, 2, k)), m.overlap((4, 1, k))])
    ratios.append(abs(g[0] / g[1]))
    ev, evec = np.linalg.eigh(np.outer(g, g))
    dark = max(dark, abs(ev[0]) / (g @ g), abs(g @ evec[:, 0]) / math.sqrt(g @ g))
    bright = max(bright, abs(ev[1] - g @ g) / (g @ g))
check("T5b doublets (2,2,k)/(4,1,k) degenerate at the survey (%.1e Hz); dark shift and flux 0 (%.1e); "
      "bright shift |g|^2 (%.1e)" % (degen, dark, bright), degen < 1e-12 and dark < 1e-14 and bright < 1e-12)
check("T5b |g(2,2,k)/g(4,1,k)| = %.4f for k = 0..3 (spread %.1e)" % (ratios[0], max(ratios) - min(ratios)),
      max(ratios) - min(ratios) < 1e-12 and abs(ratios[0] - 1.5859) < 5e-5)
splits = [m.doublet_split_bound(k) for k in range(4)]
check("T5b survey tolerance allows splits up to %.4f, %.4f, %.4f, %.4f Hz (k = 0..3) at %.2f, %.2f, %.2f, %.2f Hz"
      % tuple(splits + [m.kc_freq((2, 2, k)) for k in range(4)]), 0.02 < max(splits) < 0.04)

# --- Theorem 6: chain ------------------------------------------------------
uerr = rerr = 0.0
for f in np.linspace(2.0, 150.0, 150):
    s = m.full_chain(kof(f))
    uerr = max(uerr, np.linalg.norm(s.conj().T @ s - np.eye(2)))
    rerr = max(rerr, abs(s[0, 1] - s[1, 0]))
check("T6 lossless chain: unitary (%.1e) and symmetric (%.1e) at 150 frequencies" % (uerr, rerr),
      uerr < 1e-9 and rerr < 1e-9)
nmax, absorbed, lerr, jdef = 0.0, 0.0, 0.0, np.inf
for f in np.linspace(2.0, 150.0, 150):
    k = kof(f)
    s = m.full_chain(k, y_extra=-0.05j * m.A_AC)
    nmax = max(nmax, np.linalg.norm(s, 2))
    absorbed = max(absorbed, 1 - np.min(np.linalg.eigvalsh(s.conj().T @ s)))
    lerr = max(lerr, abs(s[0, 1] - s[1, 0]))
    b = m.shunt(k * m.GROOVE_V - 0.05j * m.A_AC)
    jdef = min(jdef, np.min(np.linalg.eigvalsh(b.conj().T @ m.J @ b - m.J)))
check("T6 passive loss: M^H J M - J >= 0 (min eig %.1e); ||S|| <= %.6f; up to %.1f%% absorbed; reciprocal (%.1e)"
      % (jdef, nmax, 100 * absorbed, lerr), jdef > -1e-12 and nmax <= 1 + 1e-12 and absorbed > 1e-3 and lerr < 1e-9)
s_gain = m.scatter(m.shunt(0.05j * m.A_AC), m.A_AC, m.A_AC)
s_nr = m.scatter(np.array([[1.0, 0.0], [0.0, 1.3]], dtype=complex), m.A_AC, m.A_AC)
check("T6 necessity: reversed loss is gain (||S|| = %.4f); det M = 1.3 gives |S12| = %.4f, |S21| = %.4f"
      % (np.linalg.norm(s_gain, 2), abs(s_nr[0, 1]), abs(s_nr[1, 0])),
      np.linalg.norm(s_gain, 2) > 1.01 and abs(abs(s_nr[0, 1]) - abs(s_nr[1, 0])) > 0.05)
check("T6 validity: the 1D chain is a physical approximation only below %.2f Hz (King's Chamber E-W cutoff)"
      % (m.C / (2 * m.L_KC)), abs(m.C / (2 * m.L_KC) - 16.3787) < 1e-3)

# --- Regression suite -------------------------------------------------------
proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                      capture_output=True, text=True)
mt = re.search(r"(\d+) passed", proc.stdout)
npass = int(mt.group(1)) if mt else 0
check("regression suite tests/: %d pytest cases passed, none failed" % npass, proc.returncode == 0 and npass >= 60)

print("\n" + "=" * 78)
print("GP-10: %d/%d checks passed" % (sum(RESULTS), len(RESULTS)))
sys.exit(0 if all(RESULTS) else 1)
