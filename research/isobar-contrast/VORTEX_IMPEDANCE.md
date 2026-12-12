# Four individual vortex impedances in an oxygen-16 model

[Python](verify_vortex_impedance.py) · [Numerical checks](vortex-impedance.json) · [Figure PDF](vortex-impedance.pdf) · [Previous settlement model](RETAINED_SETTLEMENT.md)

**Question.** What changes when each of four incoming cells has its own circular response, phase and boundary weight? A quarter-turn of one input distinguishes two otherwise equivalent neighbors. Reversing the turn swaps their local responses at the same total energy. The strongest circular configuration still lies above separation.

![Four local responses and the maximum contribution from circular polarizations](vortex-impedance.png)

## 1. Four local inputs and six mutual terms

The proposed correspondence between one alpha cluster and one vortex is a modeling assumption. The four centers are indexed by the tetrahedral directions $n_i=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$, each divided by $\sqrt3$. Assume one circular response transverse to each $n_i$, with independent handedness $\sigma_i=\pm1$, phase $\phi_i$ and local settlement $b_i$. Handedness labels internal circulation, not nuclear spin.

Choose $u_i$ tangent to $n_i$ and $v_i=n_i\times u_i$. Define

$$
h_i=(u_i+i\sigma_i v_i)/\sqrt2,\quad z_i=b_i e^{i\phi_i},\quad
X=[h_1\ h_2\ h_3\ h_4],\quad G=X^\dagger X.
$$

As in the [previous test](RETAINED_SETTLEMENT.md), interpret Paper XII's topological impedance as a dimensionless **squared drive** weight $\epsilon_i=2/17$. This conversion is an extra assumption. There are four diagonal weights, even when the fields interfere. The diverted squared drive is

$$
D=\left\|\sum_i\sqrt{\epsilon_i}h_i z_i\right\|^2
=\sum_i\epsilon_i b_i^2
+2\sum_{i<j}\sqrt{\epsilon_i\epsilon_j}\,b_i b_j
\operatorname{Re}\!\left(e^{i(\phi_j-\phi_i)}G_{ij}\right).
$$

The diagonal terms alone divert **11.76%** of the total for equal impedances. The six cross terms determine the change. The earlier 47.06% requires parallel, phase-aligned responses with equal amplitudes. A signed allocation $\epsilon\,\operatorname{Re}[\bar z_i(Gz)_i]/b_i^2$ in the JSON includes interference and can be negative. It does not change the positive individual impedance.

## 2. What the repository's linear propagation actually does

Use the [four-neighbor star](FOUR_READS.md) of five 36-coordinate cells with the existing [Flower interfaces](../hadamard-null-cone-vortex-flywheel/closure-audit/flower-pair/solve_flower_pair.py). Inject a transverse vector at a leaf's directional Origin and inspect the central Origin's scalar and three polar coordinates. The subgroup preserving that leaf permutes the other three. Its two-dimensional tangent representation is irreducible and occurs once at the receiving Origin. Symmetry thus forbids a scalar or longitudinal output from this drive and fixes the transverse map to a scalar multiple of the identity. All four leaves have the same multiplier.

For the full interface, writing $K$ for the 180-coordinate Hamiltonian, the projected moments of $K^j$ for $j=1,\dots,4$ vanish and the fifth is $-8/9$ times the tangent inclusion. The verifier clears denominators and checks both tangent vectors on each port using integer matrices. Hence the transverse transfer under $e^{-itK}$ starts at $it^5/135$, compared with the scalar input's third-order signal. For the filtered interface the link retains only a symmetric combination of face tiles. A transverse input stays in the nontrivial representation under free leaf evolution and cannot cross that link. The filtered signal vanishes identically.

This fixes the **relative** response directions for the full interface whenever its multiplier is nonzero. Normalizing the columns and imposing $2/17$ per port is separate from the propagation calculation. The static phases are controlled input labels. They are independent of the conserved action variables used in the previous note. Making those action angles interact directly would require checking their conservation again.

## 3. Handedness gives an exact limit

The circular projectors satisfy
$$
XX^\dagger=\tfrac12\sum_i(I-n_i n_i^T+i\sigma_i[n_i]_\times)
=\tfrac43 I+\tfrac i2\left[\sum_i\sigma_i n_i\right]_\times ,
$$
where $[w]_\times x=w\times x$. This uses $\sum n_i n_i^T=4I/3$. The largest eigenvalue of $G$ is therefore $\lambda=4/3+\|\sum_i\sigma_i n_i\|/2$. For *any* phases and amplitudes, $D/\|z\|^2\le\epsilon\lambda$.

| Circulation split | Largest eigenvalue | Diverted fraction ceiling | Compact release ceiling (MeV) |
|---|---:|---:|---:|
| 4 + 0 | $4/3$ | 15.69% | −4.264 |
| 3 + 1 | $7/3$ | 27.45% | −2.076 |
| 2 + 2 | $4/3+2/\sqrt3$ | 29.27% | −1.738 |
| Parallel control | 4 | 47.06% | +1.544 |

The work uses $s^2=\|z\|^2-D$, $H(s)=s^2/2-s+\ln(1+s)$ and the individual costs $W(b)=-b-\ln(1-b)$. Maximize $\sum_i[b_i-W(b_i)]-H(s)$ over $0\le b_i<1$. The reference is four separated copies with $J_1=0.283501784$ work each and scale $E_*=28.295662378/J_1$ MeV. At fixed phases the energy is strictly convex because the residual quadratic form is positive and $H$ is increasing and convex. Replacing $s^2$ by its lower bound $(1-\epsilon\lambda)\sum b_i^2$ gives a symmetric optimization with a unique equal-share solution and an upper bound on release. Flat top eigenvectors attain the bound in the 4 + 0 and 2 + 2 classes. The 3 + 1 value is a ceiling only.

Solving for zero release requires **at least 38.65%** diverted drive. The 2 + 2 optimum costs 1.738 MeV relative to separated inputs. The model permits separation at zero cost. It gives no bound oxygen state from these circular responses.

## 4. An exact mirror effect

Take $\sigma=(+,+,-,-)$ and $u_i=(s_{ix},-s_{iy},0)/\sqrt2$ with $s_i=\sqrt3 n_i$. A top phase vector is $(1,-1,e^{-i\pi/6},-e^{-i\pi/6})$. In this phase convention the transformed Gram matrix has $G'_{12}=G'_{34}=1/3$, $G'_{13}=G'_{24}=1/\sqrt3+i/3$ and $G'_{14}=G'_{23}=1/\sqrt3-i/3$.

Shift input 1 by $\delta$. Conjugating and exchanging 3 and 4 sends $\delta$ to $-\delta$ without changing the real energy. Uniqueness swaps the two corresponding equilibrium shares. More precisely, subtracting their two interior stationarity equations with $g=s/(1+s)$ gives

$$
\left[\frac1{(1-b_3)(1-b_4)}+g(1-2\epsilon/3)\right](b_3-b_4)
=\frac{2\epsilon g}3 b_1\sin\delta .
$$

The bracket is positive. The sign of the local difference follows the phase shift.

| Shift | Vortex 1 | Vortex 2 | Vortex 3 | Vortex 4 | Compact release (MeV) |
|---|---:|---:|---:|---:|---:|
| 0° | 0.46159 | 0.46159 | 0.46159 | 0.46159 | −1.738 |
| +90° | 0.45106 | 0.45844 | 0.45898 | 0.45481 | −3.358 |
| −90° | 0.45106 | 0.45844 | 0.45481 | 0.45898 | −3.358 |
| 180° | 0.44007 | 0.45542 | 0.45232 | 0.45232 | −4.966 |

These are internal response variables. Connecting them to an observable requires an independent readout.

## 5. Which changes could fix the energy?

For any positive semidefinite boundary matrix with the four fixed diagonal entries $\epsilon$, its largest eigenvalue is at most its trace $4\epsilon$. Thus even arbitrary tilts and perfect alignment cannot exceed the parallel control at this calibration. If a fraction $f$ of each boundary weight enters a common channel orthogonal to the circular outputs, a necessary condition for positive release is $4f+(1-f)(4/3+2/\sqrt3)>3.284954$, or $f>52.71\%$. This condition alone does not establish binding.

There is a stronger restriction if the local impedances themselves can vary during compression. Keep the isolated reference and the local work unchanged. For any nonnegative residual receiver cost, each local work is bounded above by $\max_b[b-W(b)]=1-\ln 2$. Thus

$$Q_n\le nE_*[1-\ln 2-J_1].$$

| System | Ceiling even at zero receiver cost | AME2020 extra binding | Minimum shortfall |
|---|---:|---:|---:|
| Carbon-12 | 6.992 MeV | 7.275 MeV | 0.283 MeV |
| Oxygen-16 | 9.322 MeV | 14.437 MeV | 5.114 MeV |

The numbers rely on the helium-only energy convention. The ceiling holds even if all diverted drive can be used to eliminate the receiver penalty. The next discriminating calculation is the change in the local vortex work when the four cells interact directly. A term that adds binding must be referenced to separated cells and checked against the two-alpha threshold. A passive redistribution alone cannot supply the missing work.

## Reproduce

Run **python verify_vortex_impedance.py --plot** in this directory with NumPy, SciPy, SymPy and Matplotlib. The script checks all 16 handedness choices, 192 random phase configurations, 181 phase settings in the mirror test, exact tangent moments and 121 propagation times per interface. The analytic bounds cover the continuous phase and amplitude ranges.
