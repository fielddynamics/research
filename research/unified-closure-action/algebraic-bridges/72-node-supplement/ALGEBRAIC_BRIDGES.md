# Gravity Field Dynamics (GFD) - Cross-Domain Algebraic Bridges (B1-B8)

Author: Stephen Nelson (fielddynamics.org | ORCID 0009-0008-6190-3269)

This document records the eight exact cross-domain algebraic theorems (`B1` through `B8`)
that unify the discrete 64-address Triforce/Walsh ledger, Proof 27 collective settlement,
the four-term covariant SST action, the locked Hassan-Rosen bimetric potential, and the
CMB recombination sector inside the 51-node zero-cycle DAG (`proofs/dag_manifest.json`).

---

## Bridge 1: Regime-Duality Polynomial & Legendre-Fenchel Induction Duals

Unifying the drained exterior galactic law (`b = 0`, `mu_0 = x/(1+x)`) and the interior
nuclear bound law (`b = 1`, `x(1 - mu_1)^2 = mu_1`) in odds `r = mu/(1 - mu)` via
`x = r + b*r^2` and `f_b = 17 + 4*(2*mu_b - 1)` yields:

1. **Unified Capacity-to-Field Rational Law:**
   `x = ((f_b - 13) * [(21 - f_b) + b*(f_b - 13)]) / (21 - f_b)^2`
2. **Fenchel-Moreau Involution:**
   `F_b*(mu) = V_b(mu)` and `F_b(y) + V_b(mu) = mu * y` for both `b in {0, 1}`.
3. **Exact Algebraic Cancellation in the Nuclear Induction Dual (`b = 1`):**
   For `zeta = L_b'(x) = x * mu_b(x)`:
   - At `b = 0`: `L_0*(zeta) = (1/2)*zeta*(x* - 1) + x* - ln(1 + x*)`, `x* = (zeta + sqrt(zeta^2 + 4*zeta))/2`.
   - At `b = 1`: `(1 + r)` cancels identically in `zeta_1 = r(1 + r) * (r/(1 + r)) = r^2`, giving
     the exact algebraic binomial `L_1*(zeta) = (1/2)*zeta^2 + (2/3)*zeta^(3/2)`.

## Bridge 2: Graded Subcycle Spectral Determinant & Compton-Clock Compounding

Parameterizing the three Triforce prefix detail projectors `(D_1, D_2, D_3)` of invariant
ranks `(1, K, K^2) = (1, 4, 16)` by parity label `s in {+1, 0, -1}` via
`J_s = P_0 + sqrt(alpha)*D_1 + (sqrt(alpha))^s * D_2 + sqrt(alpha)*D_3` yields:

`det_{im(Q - P_0)}(J_s^dagger J_s) = alpha^(1 + s*K + K^2) = alpha^f(K, s)`

giving `alpha^21` (TetA), `alpha^17` (Origin), and `alpha^13` (TetB) at `K = 4`, with
`sqrt(det_{+1} * det_{-1}) = alpha^17` and `det_{+1} / det_{-1} = alpha^8 = alpha^(2^D)`.
Taking the logarithmic generator connects directly to the CMB Compton-clock limit
`lim_{N -> oo} (1 - 2*eta/N)^N = exp(-2/pi)` with 2-sphere tiling fraction `eta = 1/pi`.

## Bridge 3: Causal Foliation Characteristic Cone Anisotropy

For the causal timelike-foliation scalar completion `L_causal ~ (A(y)/a_0^2)*(u . dPhi)^2 - F(y)`
with minimal kinetic coefficient `A(x^2) = (x*mu(x))' = x(x + 2)/(x + 1)^2`, the transverse
characteristic speed `v_perp^2 / c^2 = mu(x)/A(x^2) = (x + 1)/(x + 2)` satisfies:

`c^2 / v_perp^2 - 1 = (A(x^2) - mu(x)) / mu(x) = 1 / (x + 1) = 1 - mu(x)`

identically equal to the TetB chamber share (`0` in drainless local systems where `mu = 1`;
approaching `1`, i.e. `v_perp -> c/sqrt(2)`, in the deep field).

## Bridge 4: Teleparallel Auxiliary Clock Map & Proof 27 Settlement Potential

Proof 27's convex settlement potential `W(b) = -b - ln(1 - b)` (`b_* = x/(1 + x)`) and the
teleparallel two-connection auxiliary clock ratio `w = N / N_hat = 1 + x` are linked by
the exact Mobius reciprocal `w = (1 - b)^(-1)`:

`-(y/w) - w + (1/w) + 2*ln(w) = -y*(1 - b) - 1/(1 - b) + 2*W(b) + 2 - (1 - b) = F(y) - y`.

## Bridge 5: Polar Time-Leg Schur Complement & Rank-3 Susceptibility Spectrum

Decomposing `R^4 = span(1_4) (+) V` (`V = 1_4^perp`, `dim V = 3`) via `P = I_4 - (1/4)*J_4`,
the cross-face susceptibility `Dq_*(z) = P/(1 + R) - (z z^T)/(R*(1 + R)^2)` (`R = ||z||_2 > 0`)
has exact spectrum:
- `0` on the Field Origin mode `1_4` (multiplicity 1),
- `1/(1 + R)^2` along the radial polar mode `z` (multiplicity 1),
- `1/(1 + R)` on the 2D transverse shear plane `u in V, u . z = 0` (multiplicity 2),
with `det(Dq_*|_V) = 1/(1 + R)^4 > 0`.

## Bridge 6: Drained Dirichlet-to-Neumann (DtN) Boundary Functional

On any spherical closure boundary `Sigma_R` enclosing baryonic mass `M_bar`:
1. Conserved constitutive flux: `M_const(R) = (R^2 / G) * mu(x(R)) * g_t(R) = M_bar` identically.
2. Renormalized Newtonian pointer mass: `M_grav(R) = M_bar / mu(x(R)) = M_bar + (a_0 * R^2 / G) * mu(x(R))`.
3. Phantom surface layer density: `sigma_eff = (M_grav - M_const)/(4*pi*R^2) = (a_0 / 4*pi*G) * mu(x(R))`.

## Bridge 7: Bimetric Time-Leg Lock (UV-to-IR Matching Solution)

Evaluating the locked Hassan-Rosen bimetric potential `V_GFD(S) = e_0(S) + 16*e_2(S) + e_4(S)`
along the timelike foliation coframe ratio `S = diag(w, 1, 1, 1)` (`w = 1 + x`) yields:

`V_GFD(diag(w, 1, 1, 1)) = 1 + 16*(3*w + 3) + w = 49*(1 + w)`

with `V_GFD(I) = 98 = 2*V_0` (`V_0 = 49 = (D + K)^2`). Hence the normalized shift above
the Field Origin equals `x` identically: `Omega_HR = (V_GFD(S) - V_GFD(I))/V_0 = x`.

## Bridge 8: TetB-Projected Gauge Coupling & Zero Local Atomic-Clock Shift

Coupling the vector/Maxwell sector to the TetB-projected mountain potential
`Phi_TetB = (1 - mu_bar) * Phi_bar` yields `Phi_TetB = 0` (`k_alpha = 0`) identically inside
all drainless bound systems (`mu_bar = 1`), while recovering `Phi_TetB -> Phi_bar` in the deep
cosmological regime (`x -> 0+`).
