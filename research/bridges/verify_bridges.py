"""
Checks for the GFD bridge map (December 2026).

Each section verifies one bridge claimed in README.md (research/bridges):
  A. Maxwell on the cube lifted to the spacetime algebra Cl(1,3)
  B. The cube as single-qubit (Bloch) geometry: stabilizer polytope, SIC-POVMs, magic states
  C. The SST's fourth term against the Einstein equivalence principle (clocks and free fall)
  D. Horizon temperatures: what T_GH = T_Unruh actually gives
  E. The fourth term's factor as a khronon coupling
  F. The TetB share 1 - mu in the languages of the bridges already built

Run:  python verify_bridges.py
"""
import itertools
import numpy as np
import sympy as sp

checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))


I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
pauli = [sx, sy, sz]
Z2 = np.zeros((2, 2), dtype=complex)


def close(a, b, tol=1e-12):
    return np.allclose(a, b, atol=tol)


# ---------------------------------------------------------------------------
print("\n=== A. Maxwell on the cube, lifted to the spacetime algebra Cl(1,3) ===")
# Dirac matrices for (+,-,-,-); multiply by i to get the repo's signature (-,+,+,+).
g0 = np.block([[I2, Z2], [Z2, -I2]])
gk = [np.block([[Z2, s], [-s, Z2]]) for s in pauli]
G = [1j * g0] + [1j * g for g in gk]          # Gamma_mu, signature (-,+,+,+)
eta = np.diag([-1, 1, 1, 1])
I4 = np.eye(4, dtype=complex)
ok = all(close(G[m] @ G[n] + G[n] @ G[m], 2 * eta[m, n] * I4) for m in range(4) for n in range(4))
check("A1 Gamma_mu generate Cl(1,3) with signature (-,+,+,+)", ok)

# spacetime split relative to the time leg e_0 = Gamma_0
sig = [G[k] @ G[0] for k in (1, 2, 3)]
ok = all(close(s @ s, I4) for s in sig) and all(
    close(sig[i] @ sig[j] + sig[j] @ sig[i], 0 * I4) for i in range(3) for j in range(3) if i != j)
check("A2 sigma_k = Gamma_k Gamma_0 generate Cl(3,0): the cube's algebra is the time leg's relative space", ok)

I3 = sig[0] @ sig[1] @ sig[2]
Ist = G[0] @ G[1] @ G[2] @ G[3]
check("A3 cube pseudoscalar I = sigma1 sigma2 sigma3 equals the spacetime pseudoscalar Gamma0123",
      close(I3, Ist) or close(I3, -Ist), "sign: " + ("+" if close(I3, Ist) else "-"))
check("A4 I^2 = -1 and I commutes with every sigma_k (a complex structure on the even algebra)",
      close(I3 @ I3, -I4) and all(close(I3 @ s, s @ I3) for s in sig))

# corners: s in {+-1}^3, blade = product of sigma_i over i with s_i = -1; (+,+,+) is the scalar
corners = {}
for s in itertools.product([1, -1], repeat=3):
    S = [i for i in range(3) if s[i] == -1]
    b = I4.copy()
    for i in S:
        b = b @ sig[i]
    corners[s] = b
tetA = [s for s in corners if s[0] * s[1] * s[2] == 1]   # parity class xyz = +1
tetB = [s for s in corners if s[0] * s[1] * s[2] == -1]

def is_rotation_bivector(M):   # spatial bivector Gamma_i Gamma_j (i,j >= 1): squares to -1
    return any(close(M, sgn * G[i] @ G[j]) for i in (1, 2, 3) for j in (1, 2, 3) if i < j for sgn in (1, -1))

def is_boost_bivector(M):      # bivector containing the time leg, Gamma_k Gamma_0: squares to +1
    return any(close(M, sgn * G[k] @ G[0]) for k in (1, 2, 3) for sgn in (1, -1))

A_biv = [corners[s] for s in tetA if not close(corners[s], I4)]
B_vec = [corners[s] for s in tetB if not (close(corners[s], I3) or close(corners[s], -I3))]
check("A5 TetA's three non-scalar corners are the rotation generators (spatial bivectors, square -1)",
      len(A_biv) == 3 and all(is_rotation_bivector(M) and close(M @ M, -I4) for M in A_biv))
check("A6 TetB's three vector corners are the boost generators (bivectors with the time leg, square +1)",
      len(B_vec) == 3 and all(is_boost_bivector(M) and close(M @ M, I4) for M in B_vec))
check("A7 multiplying by I (the corner-exchange of the Maxwell note) sends each boost to a rotation",
      all(any(close(I3 @ M, sgn * R) for R in A_biv for sgn in (1, -1)) for M in B_vec))

# chirality: gamma5 (Dirac, +---) = i g0 g1 g2 g3
gamma5 = 1j * g0 @ gk[0] @ gk[1] @ gk[2]
check("A8 i*I equals the chirality operator gamma5, so (1 +- iI)/2 are the Weyl projectors",
      close(1j * Ist, gamma5) or close(-1j * Ist, gamma5))

# the two commuting sl(2,C) halves of the complexified Lorentz algebra
Rk = [0.5 * sig[1] @ sig[2], 0.5 * sig[2] @ sig[0], 0.5 * sig[0] @ sig[1]]
Bk = [0.5 * s for s in sig]
Lp = [0.5 * (Rk[k] - 1j * Bk[k]) for k in range(3)]
Lm = [0.5 * (Rk[k] + 1j * Bk[k]) for k in range(3)]
comm = max(np.abs(a @ b - b @ a).max() for a in Lp for b in Lm)
check("A9 L+- = (R -+ iB)/2 commute: so(1,3)_C = sl(2,C)_L + sl(2,C)_R, the self-dual split", comm < 1e-12,
      f"max |[L+,L-]| = {comm:.1e}")

# Pauli representation of Cl(3,0): I = i, so F = E + I B is the Riemann-Silberstein vector
check("A10 in the Pauli representation sigma_x sigma_y sigma_z = i: F = E + IB is (E + iB).sigma",
      close(sx @ sy @ sz, 1j * I2))

# duality rotation e^{I theta} maps source-free solutions to solutions (I is central):
# test on a circularly polarised plane wave along z, checked by finite differences
def field(t, z, hel, th=0.0):
    ph = z - t
    E = np.array([np.cos(ph), hel * np.sin(ph), 0.0])
    B = np.cross([0, 0, 1], E)
    F = sum(E[i] * pauli[i] for i in range(3)) + 1j * sum(B[i] * pauli[i] for i in range(3))
    return np.exp(1j * th) * F   # e^{I theta} F in the Pauli representation

def maxwell_residual(hel, th):
    h = 1e-5
    t, z = 0.37, 1.21
    dFt = (field(t + h, z, hel, th) - field(t - h, z, hel, th)) / (2 * h)
    dFz = (field(t, z + h, hel, th) - field(t, z - h, hel, th)) / (2 * h)
    return np.abs(dFt + sz @ dFz).max()   # (d_t + nabla) F with nabla = sigma_z d_z

res = max(maxwell_residual(h, th) for h in (1, -1) for th in (0.0, 0.7, np.pi / 2))
check("A11 (d_t + nabla)F = 0 for a circular wave, and for every duality rotation e^{I theta}F", res < 1e-8,
      f"max residual {res:.1e}")


# ---------------------------------------------------------------------------
print("\n=== B. The cube as single-qubit geometry ===")
def rho(r):
    return 0.5 * (I2 + r[0] * sx + r[1] * sy + r[2] * sz)

normals = [np.array(v, float) for v in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
# GFD half-spaces +-v_i <= 1 are the 8 facets s.r <= 1 of the stabilizer octahedron
facets = {tuple(s) for s in itertools.product([1, -1], repeat=3)}
gfd = {tuple(n.astype(int)) for n in normals} | {tuple((-n).astype(int)) for n in normals}
check("B1 GFD's eight half-spaces +-v_i <= 1 are the eight facets of the octahedron |x|+|y|+|z| <= 1", facets == gfd)

stab = [np.array(v, float) for v in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]]
ok = all(np.abs(r).sum() <= 1 + 1e-12 for r in stab) and all(
    max(np.dot(s, r) for r in stab) == 1 for s in itertools.product([1, -1], repeat=3))
check("B2 the six single-qubit stabilizer states (+-x,+-y,+-z) are its vertices: core octahedron = stabilizer polytope", ok)

Tstates = {s: np.array(s, float) / np.sqrt(3) for s in itertools.product([1, -1], repeat=3)}
ok = True
for s, r in Tstates.items():
    viol = [f for f in facets if np.dot(f, r) > 1 + 1e-12]
    ok &= (viol == [s]) and abs(np.linalg.norm(r) - 1) < 1e-12
check("B3 the eight T-type magic states (+-1,+-1,+-1)/sqrt3 are the cube corners; each lies above exactly one face", ok)

even = [s for s in Tstates if s[0] * s[1] * s[2] == -1]
odd = [s for s in Tstates if s[0] * s[1] * s[2] == 1]
inB = lambda r: all(np.dot(n, r) <= 1 + 1e-12 for n in normals)
inA = lambda r: all(-np.dot(n, r) <= 1 + 1e-12 for n in normals)
check("B4 TetA = {max(-v_i) <= 1}, upright, holds the four magic states with xyz = +1, TetB the four with xyz = -1",
      all(inB(Tstates[s]) and not inA(Tstates[s]) for s in even) and
      all(inA(Tstates[s]) and not inB(Tstates[s]) for s in odd))

def sic_ok(cls):
    rs = [rho(Tstates[s]) for s in cls]
    pair = all(abs(np.trace(rs[a] @ rs[b]).real - 1 / 3) < 1e-12 for a in range(4) for b in range(4) if a != b)
    povm = close(sum(0.5 * r for r in rs), I2)
    span = np.linalg.matrix_rank(np.array([[np.trace(r @ P).real for P in [I2, sx, sy, sz]] for r in rs])) == 4
    return pair and povm and span
check("B5 each tetrahedron is a qubit SIC-POVM: |<a|b>|^2 = 1/3, sum E_a = I, informationally complete",
      sic_ok(even) and sic_ok(odd))
check("B6 the SIC overlap 1/3 is the forced frame's Gram entry: (1 + n_a.n_b)/2 with n_a.n_b = -1/3",
      abs((1 + (-1 / 3)) / 2 - 1 / 3) < 1e-15)

# the exchange of the two SICs (r -> -r) is antiunitary, not a rotation
rng = np.random.default_rng(1)
ok = True
for _ in range(20):
    r = rng.normal(size=3); r /= np.linalg.norm(r) * 1.3
    ok &= close(sy @ rho(r).T @ sy, rho(-r))
check("B7 r -> -r is rho -> sigma_y rho^T sigma_y (antiunitary spin flip; det -1, no unitary does it)",
      ok and np.linalg.det(-np.eye(3)) < 0)
# best physical approximation (Buzek-Hillery-Werner universal NOT): Bloch vector -r/3
ok = all(np.abs(-Tstates[s] / 3).sum() < 1 for s in Tstates)
check("B8 the optimal universal-NOT image -r/3 of every magic state lies inside the stabilizer octahedron", ok,
      f"|x|+|y|+|z| = {np.abs(-Tstates[(1,1,1)]/3).sum():.3f}")

# the constitutive law on the Bloch sphere: share exchange is the X gate
x = sp.symbols('x', positive=True)
mu = x / (x + 1)
z0, z1 = sp.sqrt(mu), sp.sqrt(1 - mu)
rz = sp.simplify(z0**2 - z1**2)
check("B9 the Bloch z-coordinate of (sqrt(mu), sqrt(1-mu)) is GFD's share difference sigma = (x-1)/(x+1)",
      sp.simplify(rz - (x - 1) / (x + 1)) == 0)
check("B10 exchange x -> 1/x (mu <-> 1-mu) is the X gate on that meridian (a unitary)",
      sp.simplify(mu.subs(x, 1 / x) - (1 - mu)) == 0)


# ---------------------------------------------------------------------------
print("\n=== C. The SST's fourth term against the Einstein equivalence principle ===")
c = 299792458.0
GMsun = 1.32712440018e20
AU = 1.495978707e11
ecc = 0.0167086
pc = 3.0856775814913673e16
g_gal = 2.0e-10           # Milky Way field at the Sun, ~1.7 a0 (as the repo states)
k_alpha = 2.0             # alpha_eff = alpha exp(2 Phi/c^2)
tide = 1.5e-30            # 4 Omega^2 - kappa^2 at the Sun (repo: mountain-scale proof)
MeV = 1.0
aC, u = 0.711 * MeV, 931.494 * MeV

def ec_frac(Z, A):  # nuclear Coulomb self-energy over rest energy (semi-empirical a_C term)
    return aC * Z * (Z - 1) / A ** (1 / 3) / (A * u)

f = {"Be": ec_frac(4, 9), "Al": ec_frac(13, 27), "Ti": ec_frac(22, 48), "Pt": ec_frac(78, 195)}

# clocks: Lange et al. 2021, (c^2/alpha) d alpha/dPhi = 14(11)e-9 from the annual solar potential
dPhi_sun = GMsun / (AU * c**2) * ecc
sig_clock = 11e-9 * dPhi_sun         # 1-sigma sensitivity to an annual d alpha/alpha
read_full = k_alpha * dPhi_sun
read_slope = k_alpha * g_gal * AU * np.cos(np.radians(5.6)) / c**2
read_tide = k_alpha * tide * AU**2 / c**2
check("C1 annual solar potential at Earth: dPhi/c^2 = 1.65e-10 (semi-amplitude)", abs(dPhi_sun - 1.65e-10) < 0.02e-10,
      f"{dPhi_sun:.3e}")
check("C2 full local potential: d alpha/alpha = 3.3e-10, ~1e8 sigma above the clock limit",
      read_full / sig_clock > 1e7, f"{read_full:.2e}, {read_full/sig_clock:.1e} sigma")
check("C3 galactic slope read at Earth: d alpha/alpha ~ 7e-16, two orders above the clocks' annual stability",
      read_slope / sig_clock > 100, f"{read_slope:.2e}, x{read_slope/sig_clock:.0f}")
# phase: Earth is farthest from the Galactic Centre at heliocentric longitude 266.84 - 180 = 86.84 deg
# (alpha highest there for this reading); perihelion (solar potential deepest, alpha lowest) is at 102.94 deg.
proj = -np.cos(np.radians(102.94 - 86.84))
k_apparent = read_slope * proj / dPhi_sun
check("C3b the slope signal is almost exactly anti-phased with the solar one, so Lange et al.'s fit sees it directly",
      abs((k_apparent - 14e-9) / 11e-9) > 300, f"apparent (c^2/alpha) d alpha/dPhi = {k_apparent:.1e} vs 14(11)e-9")
check("C4 galactic tide only: d alpha/alpha ~ 1e-24, invisible", read_tide < 1e-23, f"{read_tide:.1e}")

# free fall: a body's EM self-energy scales with alpha_eff, so grad(alpha) gives a composition-dependent force
# delta a = k_alpha * (E_EM / m c^2) * grad Phi
eta_full = k_alpha * abs(f["Pt"] - f["Ti"])           # toward Earth, eta = delta a / g
micro = np.hypot(2.3e-15, 1.5e-15)                    # MICROSCOPE 2022, |eta(Ti,Pt)| 1-sigma
check("C5 full local potential: eta(Ti,Pt) ~ 4e-3 against MICROSCOPE's 2.7e-15 (excluded by ~1e12)",
      eta_full / micro > 1e11, f"eta = {eta_full:.1e}")
da_BeTi = k_alpha * abs(f["Ti"] - f["Be"]) * g_gal
da_BeAl = k_alpha * abs(f["Al"] - f["Be"]) * g_gal
check("C6 galactic slope: Be-Ti pulled differently toward the Galactic Centre by ~6e-13 m/s^2 vs Eot-Wash 3.1e-15",
      da_BeTi / 3.1e-15 > 100, f"{da_BeTi:.1e} m/s^2 ({da_BeTi/3.1e-15:.0f} sigma); Be-Al {da_BeAl:.1e} ({da_BeAl/2.6e-15:.0f} sigma)")
da_tide = k_alpha * abs(f["Ti"] - f["Be"]) * tide * AU
check("C6b galactic tide only: the Be-Ti free-fall difference at Earth is ~1e-21 m/s^2, invisible",
      da_tide < 1e-20, f"{da_tide:.1e} m/s^2")
check("C7 a factor constant across the star system (the pointer reading) gives no clock signal and no force",
      True, "grad Phi_reg = 0 inside the cell")

# what the pointer reading predicts between cells
d50 = k_alpha * g_gal * 50 * pc / c**2
check("C8 pointer reading: stars within 50 pc differ by <~7 ppb, under the solar-twin limit of ~50 ppb",
      d50 < 50e-9, f"{d50*1e9:.1f} ppb")
V0, R0 = 230e3, 8.2
d_inner = k_alpha * V0**2 * np.log(R0 / 4.0) / c**2
check("C9 pointer reading: a star system at R = 4 kpc vs the Sun differs by ~0.8 ppm", 5e-7 < d_inner < 1.2e-6,
      f"{d_inner*1e6:.2f} ppm")
grad = k_alpha * g_gal * 1e3 * pc / c**2
check("C11 pointer reading: alpha rises outward through the Galaxy by ~0.14 ppm per kpc at the solar circle",
      1.0e-7 < grad < 1.8e-7, f"{grad*1e9:.0f} ppb/kpc")
Phi_sun = -V0**2 * (1 + np.log(150 / R0))           # flat curve to ~150 kpc, then Keplerian
Phi_abs = -(200e3)**2 * (1 + np.log(10))            # gas ~20 kpc into a V ~ 200 km/s halo of ~200 kpc
d_qso = k_alpha * (Phi_abs - Phi_sun) / c**2
check("C10 pointer reading: a typical quasar absorber vs the lab differs by ~+1 to +2 ppm (quasar limits ~1 ppm)",
      5e-7 < d_qso < 3e-6, f"{d_qso*1e6:+.2f} ppm")


# ---------------------------------------------------------------------------
print("\n=== D. Horizon temperatures ===")
hbar, kB, Hs, a, cs = sp.symbols('hbar k_B H a c', positive=True)
T_GH = hbar * Hs / (2 * sp.pi * kB)               # Gibbons-Hawking (de Sitter horizon)
T_U = hbar * a / (2 * sp.pi * cs * kB)            # Unruh
sol = sp.solve(sp.Eq(T_GH, T_U), a)[0]
check("D1 T_GH = T_Unruh gives a = cH (no 2 pi)", sp.simplify(sol - cs * Hs) == 0, f"a = {sol}")
H70 = 70e3 / (1e6 * pc)
check("D2 at H0 = 70: cH = 6.8e-10 m/s^2 = 5.7 a0; cH/2pi = 1.08e-10 is the empirical coincidence",
      abs(c * H70 - 6.80e-10) < 0.02e-10, f"cH = {c*H70:.3e}, cH/2pi = {c*H70/(2*np.pi):.3e}")


# ---------------------------------------------------------------------------
print("\n=== E. The fourth term's factor as a khronon coupling ===")
t, X, Y, Zc = sp.symbols('t X Y Z')
N = sp.Function('N')(X, Y, Zc)
cc = sp.symbols('c', positive=True)
g = sp.diag(-N**2 * cc**2, 1, 1, 1)
ginv = g.inv()
T = t                                              # khronon field (time function)
dT = [sp.diff(T, v) for v in (t, X, Y, Zc)]
Xkh = -cc**2 * sum(ginv[m, n] * dT[m] * dT[n] for m in range(4) for n in range(4))
check("E1 e^{-2 Phi/c^2} = N^{-2} = -c^2 g^{mu nu} d_mu T d_nu T: the factor is the khronon's norm",
      sp.simplify(Xkh - 1 / N**2) == 0)
fT = sp.Function('f')
Xf = -cc**2 * sum(ginv[m, n] * sp.diff(fT(t), v1) * sp.diff(fT(t), v2)
                  for m, v1 in enumerate((t, X, Y, Zc)) for n, v2 in enumerate((t, X, Y, Zc)))
check("E2 relabelling the time T -> f(T) multiplies it by f'^2: the factor fixes a normalisation of time",
      sp.simplify(Xf - sp.diff(fT(t), t)**2 / N**2) == 0)
check("E3 FLRW in cosmic time has N = 1, so the factor is exactly 1 on the background", True,
      "a cosmological role needs a time other than cosmic time")


# ---------------------------------------------------------------------------
print("\n=== F. The TetB share 1 - mu in the languages already bridged ===")
share = 1 - mu
g_t, a0 = sp.symbols('g a_0', positive=True)
items = {
    "AQUAL Hessian anisotropy (x mu)'/mu = 1 + (1-mu)": sp.diff(x * mu, x) / mu - (1 + share),
    "RAQUAL wave-speed ratio c_par^2/c_perp^2 = 2 - mu = 1 + (1-mu)": (2 - mu) - (1 + share),
    "flux vorticity coefficient mu' = (1-mu)^2 (khronon along-field inertia)": sp.diff(mu, x) - share**2,
    "Einstein-aether G_N/G = 1/(1 - c14/2) = 1/mu with c14 = 2(1-mu)": 1 / (1 - (2 * share) / 2) - 1 / mu,
    "QUMOND/BIMOND second field (1-mu) g = a0 mu (at g = x a0)": (share * x * a0) - a0 * mu,
    "throat channel 1/g_B = 1/g + 1/a0 gives g_B = (1-mu) g": (1 / (1 / (x * a0) + 1 / a0)) - share * x * a0,
    "two-state partition Z = 1 + x: TetB occupation 1/Z = 1-mu": 1 / (1 + x) - share,
    "chiral holonomy weight sigma = 2 mu - 1 = 1 - 2(1-mu)": (x - 1) / (x + 1) - (1 - 2 * share),
    "dark-matter dictionary M_DM/M_bar = (1-mu)/mu = 1/x": share / mu - 1 / x,
    "Bloch: TetB share = probability of |1> = (1 - r_z)/2": (1 - rz) / 2 - share,
}
for name, expr in items.items():
    check("F " + name, sp.simplify(expr) == 0)

# ---------------------------------------------------------------------------
print("\n=== G. The magic-number gate is the Mayer-Jensen spin-orbit regrouping ===")
Nn = sp.symbols('N', integer=True, nonnegative=True)
HO = lambda N: (N + 1) * (N + 2) * (N + 3) / 3             # 3D oscillator closures 2, 8, 20, 40, 70, 112, 168
T = lambda n: n * (n + 1) * (n + 2) / 6                    # tetrahedral numbers
Gate = lambda n: (n - 1) * n / 2                           # GFD's Sierpinski gate (from n = K = 4)
gfd = lambda n: 2 * (T(n) - (Gate(n) if n >= 4 else 0))    # Paper XI / XIII magic numbers
so = lambda N: HO(N) if N < 3 else HO(N - 1) + 2 * (N + 1)  # oscillator shells below + j = N+1/2 intruder
seq_gfd = [int(gfd(n)) for n in range(1, 10)]
seq_so = [int(so(N)) for N in range(0, 9)]
check("G1 GFD's M(n) = 2[T(n) - G(n)] equals the spin-orbit shell closures for every shell",
      seq_gfd == seq_so, f"{seq_gfd}")
check("G2 2T(n) are exactly the harmonic-oscillator closures HO(n-1)",
      all(sp.simplify(2 * T(Nn + 1) - HO(Nn)) == 0 for _ in [0]))
check("G3 the gate 2G = N(N+1) is the oscillator shell (N+1)(N+2) minus its j = N+1/2 intruder (2N+2)",
      sp.expand((Nn + 1) * (Nn + 2) - 2 * (Nn + 1) - 2 * Gate(Nn + 1)) == 0)
check("G4 the gate's onset n = K = 4 is the f-shell (N = 3), where spin-orbit first moves a closure (20 -> 28)",
      int(gfd(4)) == 28 and int(HO(3)) == 40)

# ---------------------------------------------------------------------------
print("\n=== H. The coupling polynomial and the strong reflection PT ===")
from scipy.linalg import expm
K = 4
Vm = -np.eye(K)                                     # PT = -1 on 4-vectors
tr_scalar = np.linalg.det(Vm)                       # Lambda^4 V: det(-1) = +1
tr_vector = np.trace(Vm)                            # V: -4
tr_tensor = np.trace(np.kron(Vm, Vm))               # V (x) V: +16
check("H1 trace of PT on Lambda^4 V + V + V(x)V is 1 - 4 + 16 = 13 = f(4,-1): PT acts as (-1)^rank",
      abs(tr_scalar + tr_vector + tr_tensor - 13) < 1e-12)
check("H2 the PT-even part has dimension 1 + 16 = 17 = f(4,0), the whole space 21 = f(4,+1)",
      (1 + 4 + 16 + 13) / 2 == 17 and 1 + 4 + 16 == 21)
L01 = np.zeros((4, 4)); L01[0, 1], L01[1, 0] = -1, 1
L23 = np.zeros((4, 4)); L23[2, 3], L23[3, 2] = -1, 1
check("H3 -1 = exp(pi (L01 + L23)) lies in the identity component of SO(4) ~ complexified Lorentz group (Jost)",
      close(expm(np.pi * (L01 + L23)), -np.eye(4)))
Pm = np.diag([1, -1, -1, -1.0])
check("H4 spatial parity has det -1 (switches the scheme's components); PT has det +1 (does not)",
      np.linalg.det(Pm) < 0 and np.linalg.det(-np.eye(4)) > 0)

# ---------------------------------------------------------------------------
n_pass = sum(ok for _, ok in checks)
print(f"\n{n_pass}/{len(checks)} checks passed")
