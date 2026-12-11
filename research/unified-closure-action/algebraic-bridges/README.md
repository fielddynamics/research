# Algebraic audit of the four GFD bridges

[Dependency graph](../../../proofs/DAG.md) · [Expanded B1–B8 review](expanded/REPORT.md) · [72-node supplement audit (PDF)](72-node-supplement/GFD-72-node-audit.pdf)

## The common variational structure

The exterior and bound laws admit the same construction in three variables. Let \(x\geq0\) be the normalized drive, \(\beta=0\) the exterior regime, and \(\beta=1\) the bound regime. Write

\[
r=\frac{\mu}{1-\mu},\qquad x_\beta(r)=r+\beta r^2,\qquad
w=1+r,\qquad q_\beta(r)=\frac{x_\beta(r)}{w}.
\]

At the stationary point, \(q=x(1-\mu)\) is the magnitude of the correction field. Both potentials are normalized to vanish at zero drive.

| Regime | Correction at stationarity | Vector work \(W_\beta(q)\) | Clock potential \(V_\beta(1-1/w)\) |
| --- | --- | --- | --- |
| Exterior | \(q=\mu=x/(1+x)\) | \(-q-\ln(1-q)\), \(0\leq q<1\) | \(w-w^{-1}-2\ln w\) |
| Bound | \(q=r=(\sqrt{1+4x}-1)/2\) | \(q^2/2+q^3/3\), \(q\geq0\) | \((w-1)^3/3\) |

For drive vector \(\mathbf x\), the work functional is \(\|\mathbf x\|^2/2-\mathbf x\cdot\mathbf q+W_\beta(\|\mathbf q\|)\). Minimizing aligns \(\mathbf q\) with \(\mathbf x\) and gives \(W_\beta'(q)=x\). The envelope derivative of the reduced energy is \(x-q=x\mu\), so the reduced energy is precisely \(L_\beta(x)\) with \(L_\beta(0)=0\). The bound work cost is exactly the cubic odds cost \(C_1(q)\). The radial and transverse response eigenvalues of the bound correction are \(1/(1+2q)\) and \(1/(1+q)\), respectively. [Proof 27](https://github.com/fielddynamics/research/blob/main/proofs/collective-tetrad-settlement/PROOF.md#5-derivation-of-the-work-potential-and-aqual)

Define the clock functional \(J_\beta(x,w)=-x^2/w-V_\beta(1-1/w)\) for \(w\geq1\). For any \(w\) and \(q=q_\beta(w-1)\), the following identity holds for the full auxiliary functionals:

\[
\boxed{
J_\beta(x,w)
=2W_\beta(q)-2xq-\frac{(x-wq)^2}{w}.
}
\]

Indeed, \(V_\beta(1-1/w)+2W_\beta(q)=wq^2\), as seen by substitution in either row of the table. The square vanishes at \(x=x_\beta(w-1)\), which simultaneously maximizes \(J_\beta\) over \(w\) and minimizes the reduced work term over \(q\). The two eliminations give the same \(L_\beta\). The bound clock is explicitly

\[
J_1(x,w)=-\frac{x^2}{w}-\frac{(w-1)^3}{3},\qquad
w_*=\frac{1+\sqrt{1+4x}}{2}.
\]

This extends the clock representation algebraically. The repository identifies \(w=N/\hat N\) on its exterior branch. Applying that identification in a gravitational action for the bound branch requires an independent lapse and constraint analysis. [Two-connection model, Route 2](https://github.com/fielddynamics/research/blob/main/research/two-connection-dual-chamber/README.md#route-2-the-clock-factor-as-a-field-how-to-put-it-in-an-action)

## 1. Capacity and induction duals

From \(f_\beta=17+4(2\mu_\beta-1)=13+8\mu_\beta\), the physical range \(0\leq\mu_\beta<1\) gives \(13\leq f_\beta<21\). The exact capacity law is

\[
x=\frac{(f_\beta-13)[21-f_\beta+\beta(f_\beta-13)]}{(21-f_\beta)^2}.
\]

For \(\beta=0\) this reduces to \((f_0-13)/(21-f_0)\). For \(\beta=1\) the expression in brackets is \(8\). Normalize \(V_\beta(0)=0\) and extend \(V_\beta\) by \(+\infty\) outside \([0,1)\). Its derivative on the interior is \(x_\beta(\mu)^2\), which is strictly increasing and proves strict convexity. The divergence at \(\mu=1\) makes the extended potential lower semicontinuous there. Fenchel–Moreau then gives \(V_\beta^{**}=V_\beta\). For \(F_\beta=V_\beta^*\), \(L_\beta(x)=F_\beta(x^2)/2\) on the radial half-line, and \(\zeta=L_\beta'(x)=x\mu_\beta(x)\).

- Exterior. The stationary odds are \(r=(\zeta+\sqrt{\zeta^2+4\zeta})/2\), with \(x_*=r\) and \(L_0^*(\zeta)=r^2/2+r/(1+r)-\ln(1+r)\).
- Bound. The flux cancellation gives \(\zeta=r^2\), \(x_*=\sqrt{\zeta}+\zeta\), and \(L_1^*(\zeta)=\zeta^2/2+2\zeta^{3/2}/3\). Equivalently, \(L_1(x_*)=\zeta^{3/2}/3+\zeta^2/2\).

Both dual formulas include \(\zeta=0\) by continuity.

## 2. Projector determinant and clock normalization

I rebuilt the 64-address prefix projectors and the order-three group average. Exact integer matrix products verify that the invariant detail projectors are mutually orthogonal and have ranks \(1,4,16\). On the 21-dimensional invariant contrast space let \(T_s=\exp[(\ln\alpha)(D_1+sD_2+D_3)/2]\) for \(\alpha>0\). The squared determinant is \(\Delta_s=\alpha^{1+4s+16}\). Thus \(\Delta_{+1}\Delta_{-1}=\Delta_0^2\) and \(\Delta_{+1}/\Delta_{-1}=\alpha^8\). For \(0<\alpha<1\) the middle grade in \(s=-1\) has amplitude gain \(\alpha^{-1/2}>1\). Physical use of the determinant requires a law selecting these grade gains. [Proof 26](https://github.com/fielddynamics/research/blob/main/proofs/recursive-field-closure-response/PROOF_26.md#6-the-proposed-gravitational-read-and-its-exact-conditional-value)

The product limit is \(\lim_{N\to\infty}(1-2/(\pi N))^N=e^{-2/\pi}\). To derive it from the graded operator would require a rule giving the attenuation per clock cycle from the grade transfer. There is also a clock normalization to resolve. With \(\epsilon_H=-\dot H/H^2>0\), the local cycle count per unit \(\ln a\) is \(\omega_C/H\). Per unit \(|\ln H|\) it is \(\omega_C/(\epsilon_H H)\). In the standard matter- and radiation-dominated backgrounds \(\epsilon_H=3/2\) and \(2\), respectively.

In future-directed time a per-cycle multiplier \(1-2\eta H/\omega_C\) implies \(d\ln S_g/d\ln a=-2\eta\) in the continuum limit, with \(S_g\) the multiplicative correction to \(g_s\). The CMB note's proposed \(S_g=(H/H_0)^{-2\eta}\) implies \(d\ln S_g/d\ln a=+2\eta\epsilon_H\). A prescription for the direction and cosmological normalization of clock compounding, or a derivation of the update in \(\ln H\), is needed to get the proposed exponent. [Compton-to-CMB synthesis, §10](https://github.com/fielddynamics/research/blob/main/research/cmb/compton_to_cmb_synthesis.md#10-the-bridge-compton-oscillation-integrates-to-hubble-scaling)

## 3. Characteristic cone and chamber vacancy

Freeze the foliation vector and linearize the scalar around a locally static background of nonzero spatial gradient. The spatial principal tensor is \(\mu I+x\mu'\hat{\mathbf x}\hat{\mathbf x}^{\mathsf T}\). With time-kinetic coefficient \(A=\mu+x\mu'\), its longitudinal and transverse speeds satisfy \(v_\parallel=c\) and \(v_\perp^2/c^2=\mu/A\).

\[
\frac{c^2}{v_\perp^2}-1
=(1-\mu_\beta)\frac{1+\beta r}{1+2\beta r}.
\]

This gives \(c^2/v_\perp^2-1=1-\mu_0\) in the exterior field. The fractional deficit in the squared speed itself is \((1-\mu_0)/(2-\mu_0)\). Both regimes approach \(v_\perp/c=1/\sqrt{2}\) as \(x\to0^+\) through static nonzero-gradient backgrounds. At \(x=0\), \(A=\mu=0\), the direction ceases to be defined, and the principal part is degenerate. A cone on a homogeneous recombination background or in the coupled scalar, metric, and khronon system requires its own principal-symbol calculation. [Preferred-frame proof](https://github.com/fielddynamics/research/tree/main/proofs/sst-khronon-preferred-frame)

## 4. Exterior clock and variable elimination

With \(b=q_0=1-1/w\), the clock and settlement stationarity give the same normalized vacancy \(1-b=1/w\). The square identity above specifies the exact off-shell difference. The exterior clock curvature at its regular stationary branch is \(J_{0,ww}=-2x/(1+x)^2\). At \(x=0\) the optimizing clock is the boundary point \(w=1\), with zero curvature, or a supremum as \(w\downarrow 1\) if the domain is open. Elimination of the algebraic clock for \(x>0\) means this auxiliary variable carries no independent scalar initial data. The count of modes and the gravitational lapse constraints of the two-connection action remain separate problems. [Two-connection model, Route 2](https://github.com/fielddynamics/research/blob/main/research/two-connection-dual-chamber/README.md#route-2-the-clock-factor-as-a-field-how-to-put-it-in-an-action)

## Implication for directional flywheel settlement

The previous isotropic clipping model can distinguish the two responses. In that model \(m(x)=\mathbb E[\min(x,T)]\) and \(q(x)=(3/x^2)\int_0^x y\,m(y)\,dy\), where \(T\) is a normalized clipping threshold. Invert by \(m(x)=(2q+xq')/3\) and obtain the threshold density \(-m''(x)\). The bound law gives the normalized density

\[
\rho_1(t)=\frac{8+20t}{3(1+4t)^{5/2}}.
\]

Both regimes need density \(8/3\) at zero threshold. The exterior density \(2(t+4)/[3(1+t)^4]\) has finite mean \(2/3\). The bound density has tail \((5/24)t^{-3/2}\) and infinite mean. In the clipping model, any fixed finite set of thresholds saturates at large drive. Capping a bound distribution at \(M\) reproduces its exact response through \(x=M\), then ultimately saturates at \(3\mathbb E[\min(T,M)]/2\sim(5/4)\sqrt{M}\) as the cap grows. An exact flywheel calculation using this mechanism needs an effective distribution with unbounded support, for example through a continuum limit or a singular map from internal mode parameters to thresholds. This gives a target for a calculation of the resonance and readout spectrum.

## Verification and provenance

Run the Python file verify_bridges.py with SymPy, NumPy, and SciPy. It performs exact symbolic and integer-matrix checks, then independently solves the flux equation and integrates the Lagrangian at 32 points across the two regimes. It generates results.json. The supplied equations were the starting hypotheses for portions of this audit. The accessible workspace and default branch did not expose the named ZIP, the 47-node manifest, the unified-action document at the supplied path, or its 66-check runner. The original node count, acyclicity, and reported 66 checks remain unverified.
