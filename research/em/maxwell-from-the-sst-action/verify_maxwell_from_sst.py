"""Verify the electromagnetic field equations of the SST action.

The SST's electromagnetic term is  -1/4 e^{-2 Phi/c^2} F_{mu nu} F^{mu nu},
with Phi the metric's potential: g_00 = -(1 + 2 Phi/c^2), g_ij = (1 - 2 Phi/c^2) delta_ij.
Units: Heaviside-Lorentz with c = 1 in the symbolic parts (Phi then means Phi/c^2).
Each check prints PASS or FAIL; the script exits non-zero on any failure.
"""
import sys
import numpy as np
import sympy as sp

checks = []
def check(name, ok):
    checks.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name)

t, x, y, z = sp.symbols('t x y z', real=True)
X = (t, x, y, z)
Phi = sp.Function('Phi')(x, y, z)           # static potential (units of c^2)
eps = sp.exp(-2 * Phi)                      # the SST factor e^{-2 Phi/c^2}
A = [sp.Function(f'A{m}')(*X) for m in range(4)]   # A_mu, lower index
J = [sp.Function(f'J{m}')(*X) for m in range(4)]   # J^mu, upper index

def zero(e):
    """True when e vanishes identically (expand first, simplify if needed)."""
    e = sp.expand(e)
    return e == 0 or sp.simplify(e) == 0

def F_low(A):
    return sp.Matrix(4, 4, lambda m, n: sp.diff(A[n], X[m]) - sp.diff(A[m], X[n]))

def lagrangian(gdiag, A):
    """sqrt(-g) [ -1/4 eps F_{mn} F^{mn} + J^m A_m ] for a diagonal metric."""
    g = sp.diag(*gdiag); gi = g.inv()
    F = F_low(A)
    Fup = gi * F * gi
    FF = sum(F[m, n] * Fup[m, n] for m in range(4) for n in range(4))
    sqrtg = sp.sqrt(-g.det())
    return sqrtg * (-sp.Rational(1, 4) * eps * FF + sum(J[m] * A[m] for m in range(4))), g, gi, sqrtg

def euler_lagrange(L, field):
    return sp.diff(L, field) - sum(sp.diff(sp.diff(L, sp.diff(field, v)), v) for v in X)

# 1. Covariant field equation:  d_m( sqrt(-g) eps F^{m n} ) = -sqrt(-g) J^n  (signature -+++)
gdiag = [-(1 + 2 * Phi), 1 - 2 * Phi, 1 - 2 * Phi, 1 - 2 * Phi]
L, g, gi, sqrtg = lagrangian(gdiag, A)
F = F_low(A); Fup = gi * F * gi
ok = True
for n in range(4):
    el = euler_lagrange(L, A[n])
    covariant = sum(sp.diff(sqrtg * eps * Fup[m, n], X[m]) for m in range(4)) + sqrtg * J[n]
    ok &= zero(el - covariant)
check('1  varying A gives d_m(sqrt(-g) e^{-2Phi} F^{mn}) = -sqrt(-g) J^n', ok)

# 2. Bianchi identity is untouched by the factor: d_[l F_mn] = 0 identically
ok = all(sp.simplify(sp.diff(F[m, n], X[l]) + sp.diff(F[n, l], X[m]) + sp.diff(F[l, m], X[n])) == 0
         for l in range(4) for m in range(4) for n in range(4))
check('2  F = dA gives the homogeneous equations dF = 0, independent of e^{-2Phi}', ok)

# 3. Charge conservation follows from the antisymmetry of F^{mn}
div = sum(sp.diff(sum(sp.diff(sqrtg * eps * Fup[m, n], X[m]) for m in range(4)), X[n]) for n in range(4))
check('3  d_n d_m(sqrt(-g) e^{-2Phi} F^{mn}) = 0, so d_n(sqrt(-g) J^n) = 0', sp.expand(div) == 0)

# 4. Flat background: Maxwell in a medium with permittivity eps and permeability 1/eps
phi_s = -A[0]                                   # A_0 = -phi in (-+++)
Evec = [-sp.diff(phi_s, v) - sp.diff(A[i + 1], t) for i, v in enumerate((x, y, z))]
Bvec = [sp.diff(A[3], y) - sp.diff(A[2], z), sp.diff(A[1], z) - sp.diff(A[3], x), sp.diff(A[2], x) - sp.diff(A[1], y)]
Lflat, *_ = lagrangian([-1, 1, 1, 1], A)
medium = eps * (sum(e**2 for e in Evec) - sum(b**2 for b in Bvec)) / 2 + sum(J[m] * A[m] for m in range(4))
check('4a flat background: -1/4 e^{-2Phi} F^2 = (e^{-2Phi}/2)(E^2 - B^2)', sp.simplify(Lflat - medium) == 0)
gauss = sp.expand(euler_lagrange(Lflat, A[0]))
D = [eps * e for e in Evec]
divD = sum(sp.diff(D[i], v) for i, v in enumerate((x, y, z)))
check('4b Gauss law: div(e^{-2Phi} E) = rho, with rho = J^0', sp.expand(gauss - (J[0] - divD)) == 0)
H = [eps * b for b in Bvec]
curlH = [sp.diff(H[2], y) - sp.diff(H[1], z), sp.diff(H[0], z) - sp.diff(H[2], x), sp.diff(H[1], x) - sp.diff(H[0], y)]
ok = True
for i in range(3):
    amp = sp.expand(euler_lagrange(Lflat, A[i + 1]))
    target = curlH[i] - sp.diff(D[i], t) - J[i + 1]
    ok &= sp.expand(amp + target) == 0
check('4c Ampere-Maxwell: curl(e^{-2Phi} B) - d_t(e^{-2Phi} E) = J', ok)

# 5. Weak-field metric: effective constitutive relation to first order in Phi
s = sp.symbols('s')  # bookkeeping order parameter
Phi_s = s * Phi
g1 = sp.diag(-(1 + 2 * Phi_s), *(3 * [1 - 2 * Phi_s])); gi1 = g1.inv(); sq1 = sp.sqrt(-g1.det())
F1 = F_low(A); G1 = sq1 * gi1 * F1 * gi1
# D^i ~ -G^{0i},  H_i ~ (1/2) eps_ijk G^{jk}, compare with E_i = F_{i0}... use ratios on test fields
eps_grav = sp.series(sp.simplify(-G1[0, 1] / F1[0, 1]), s, 0, 2).removeO()   # D^i = G^{0i}, E_i = -F_{0i}
mu_inv_grav = sp.series(sp.simplify(G1[2, 3] / F1[2, 3]), s, 0, 2).removeO()
check('5a GR alone: epsilon = 1 - 2Phi/c^2 to first order', sp.simplify(eps_grav - (1 - 2 * Phi_s)) == 0)
check('5b GR alone: 1/mu = 1 + 2Phi/c^2, so mu = epsilon (refractive index n = 1 - 2Phi/c^2)', sp.simplify(mu_inv_grav - (1 + 2 * Phi_s)) == 0)
eps_tot = sp.series(eps.subs(Phi, Phi_s) * eps_grav, s, 0, 2).removeO()
mu_tot = sp.series((1 - 2 * Phi_s) / eps.subs(Phi, Phi_s), s, 0, 2).removeO()
n2 = sp.series(eps_tot * mu_tot, s, 0, 2).removeO()
check('5c with the SST factor: epsilon*mu = (1 - 2Phi/c^2)^2, the GR refractive index, unchanged', sp.simplify(n2 - (1 - 4 * Phi_s)) == 0)
Z2 = sp.series(mu_tot / eps_tot, s, 0, 2).removeO()
check('5d with the SST factor: impedance^2 = mu/epsilon = 1 + 4Phi/c^2 (GR alone gives 1)', sp.simplify(Z2 - (1 + 4 * Phi_s)) == 0)

# 6. Coulomb law and the effective coupling: alpha_eff = alpha e^{+2Phi/c^2}
r, q, e0 = sp.symbols('r q epsilon_0', positive=True)
Er = q / (4 * sp.pi * e0 * r**2)
check('6a constant factor: div(e0 E) = q delta gives E = q/(4 pi e0 r^2)',
      sp.simplify(sp.diff(r**2 * e0 * Er, r)) == 0 and sp.simplify(4 * sp.pi * r**2 * e0 * Er - q) == 0)
P = sp.symbols('Phi_c', real=True)
alpha, hbar, c = sp.symbols('alpha hbar c', positive=True)
alpha_eff = alpha / sp.exp(-2 * P / c**2)
klog = sp.simplify(c**2 * sp.diff(sp.log(alpha_eff), P))
check('6b alpha_eff = alpha/e^{-2Phi/c^2}, so (c^2/alpha) d alpha/d Phi = 2', klog == 2)

# 7. 1D wave in the factor alone (flat metric): arrival time and reflection
N, L1 = 4000, 40.0
xs = np.linspace(0, L1, N); dx = xs[1] - xs[0]; dt = 0.5 * dx
def run(dlnZ, width):
    """FDTD, eps = 1/mu = Z^{-1}: a smooth step of ln Z by dlnZ at x = 20."""
    lnZ = dlnZ * 0.5 * (1 + np.tanh((xs - 20) / width))
    epsx = np.exp(-lnZ); mux = 1 / epsx
    pulse = lambda u: np.exp(-(u / 1.5) ** 2) * np.cos(2 * np.pi * u)   # carrier of wavelength 1 in an envelope
    E = pulse(xs - 10); Hh = -pulse(xs[:-1] + dx / 2 - 10 + dt / 2)          # right-moving pulse (Z = 1 region)
    epsh = 0.5 * (epsx[1:] + epsx[:-1]); muh = 1 / epsh
    steps = int(round(16 / dt))
    for _ in range(steps):
        Hh += dt / (muh * dx) * (E[1:] - E[:-1])
        E[1:-1] += dt / (epsx[1:-1] * dx) * (Hh[1:] - Hh[:-1])
    return E, steps * dt
E0, T = run(0.0, 0.01)
E1, _ = run(0.2, 0.01)
peak0 = xs[np.argmax(np.abs(E0))]; peak1 = xs[np.argmax(np.abs(E1) * (xs > 20))]
check('7a the pulse arrives at the same place with or without the factor (speed c)', abs(peak0 - peak1) < 0.1)
refl = np.max(np.abs(E1 * (xs < 17)))
fresnel = abs((np.exp(0.2) - 1) / (np.exp(0.2) + 1))
check('7b a sharp change in the factor reflects (Z2-Z1)/(Z2+Z1) of the wave', abs(refl - fresnel) / fresnel < 0.05)
E2, _ = run(0.2, 2.0)
check('7c a gradual change (width 2 wavelengths) reflects almost nothing (geometric optics)', np.max(np.abs(E2 * (xs < 17))) < 0.01 * fresnel)

# 8. Size of the effect at Earth: annual solar swing vs the clock bound
dPhi = 1.65e-10              # Delta Phi/c^2 of the Sun at Earth over the year (Lange et al. 2021)
k_bound, k_err = 14e-9, 11e-9  # (c^2/alpha) d alpha/d Phi = 14(11) x 10^-9 (Lange et al. 2021)
print(f'   predicted annual d alpha/alpha if Phi is the local solar potential: {2*dPhi:.2e}')
print(f'   this coupling k = 2 against the measured k = {k_bound:.1e} +/- {k_err:.1e}: {(2-k_bound)/k_err:.1e} sigma')
check('8  k = 2 lies far outside the clock bound if Phi in the factor is the local solar potential', (2 - k_bound) / k_err > 1e6)

# 9. Other readings of Phi in the factor, sized against the clocks' annual sensitivity
amp_bound = (k_bound + 2 * k_err) * dPhi                      # ~2-sigma annual amplitude in d alpha/alpha
c_, AU = 2.998e8, 1.496e11
g_gal = (230e3) ** 2 / (8.2e3 * 3.0857e16)                  # Sun's galactic acceleration, V = 230 km/s, R = 8.2 kpc
slope = 2 * g_gal * AU / c_ ** 2                             # host slope read at Earth over the year (order-one projection)
tide = 2 * 0.5 * 1.5e-30 * AU ** 2 / c_ ** 2                 # galactic tide GM/r_J^3 = 1.5e-30 s^-2 (mountain-scale proof)
print(f'   clock sensitivity to an annual d alpha/alpha: ~{amp_bound:.1e}')
print(f'   host-galaxy slope read at Earth: d alpha/alpha ~ {slope:.1e}')
print(f'   host-galaxy tide only (freely falling frame): d alpha/alpha ~ {tide:.1e}')
check('9a reading only the host galaxy\'s potential still exceeds the clock sensitivity', slope > 10 * amp_bound)
check('9b reading only the host tide (slope removed by free fall) is far below it', tide < 1e-6 * amp_bound)

bad = [n for n, ok in checks if not ok]
print(f'\n{len(checks) - len(bad)}/{len(checks)} checks pass')
sys.exit(1 if bad else 0)
