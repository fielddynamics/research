# Interaction energy of four cells in one receiving field

[Python verifier](verify_receiver_energy.py) · [Numerical results](receiver-energy.json) · [Diagram PDF](receiver-energy.pdf) · [Four input signals](FOUR_READS.md)

**Conclusion.** The five-cell Hamiltonian supports an attractive collective response. Under the helium-only energy convention below, sharing a receiver lowers the four-cell energy by **at most 1.660 MeV**, compared with the measured 14.437 MeV of additional binding. An asymmetric configuration can increase that attraction at fixed size. No rearrangement of the packets in this model can close the gap.

![Measured binding differences and shape-dependent upper bound](receiver-energy.png)

## What is native and what was added

The [Stage IX cell](../hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py) has 36 complex amplitudes and Hermitian matrix $h$. Use one matched link per occupied port of the [four-neighbor receiver](FOUR_READS.md). Write $L_i=F_i W F_{i+4}^\dagger$ for the bond from neighbor $i$ to the receiver, with $W$ either the full or the filtered [Flower kernel](../hadamard-null-cone-vortex-flywheel/closure-audit/flower-pair/solve_flower_pair.py). For receiver amplitude $y$ and neighbor amplitudes $x_i$ the energy is

$$
E=y^\dagger h y+\sum_i x_i^\dagger h x_i
-2\operatorname{Re}\sum_i y^\dagger L_i x_i .
$$

There is no position, nuclear force or separate conserved helium inventory in this expression. In particular, if the receiver starts empty, the interaction term starts at zero. Closed evolution conserves the total energy. Comparing minima tests how much lowering is available if energy can leave during formation. It does not establish capture.

To compare spatial configurations, assign each neighbor a unit spatial wave packet $\phi_i$ with Gram matrix $S_{ij}=\langle\phi_i,\phi_j\rangle$. Allow the receiver to respond in their full span. This is an **added overlap assumption**. The bonds and internal weights are unchanged. In the spatial extension replace $h$ on the receiver by $I\otimes h$ and $L_i$ by $\phi_i\otimes L_i$. Choosing identical packets recovers the native star plus uncoupled spectator coordinates. Orthogonal packets give separate copies of the one-neighbor problem. We use one unit of total squared norm per alpha, freely shared across the graph. No occupancy constraints or Pauli exclusion are imposed on this field calculation.

## 1. Interaction between the local reads

Below the isolated cell's lowest eigenvalue, $z<\lambda_0=\min\operatorname{eig}h$, the receiver can be eliminated from the eigenvalue equation. Completing the square in $E-z\|\psi\|^2$ gives the effective matrix

$$
D_{ij}(z,S)=\delta_{ij}(h-zI)
-S_{ij} L_i^\dagger (h-zI)^{-1} L_j .
$$

This is an energy-dependent interaction. Its first term is diagonal in the neighbor label. The second contains both the response of an individual neighbor and the cross terms between different neighbors. The ground value $\lambda(S)$ obeys $\lambda(S)\ge z$ exactly when $D(z,S)$ is positive semidefinite. The verifier checks the ground eigenvector and the smallest eigenvalue of this reduced matrix independently.

For orientation, project each neighbor onto the isolated cell's normalized lowest eigenvector and use the full kernel at the compact four-neighbor eigenvalue. The positive response matrix before the minus sign has diagonal 0.051750 and common off-diagonal 0.031864. Its common eigenvalue is 0.147341, compared with 0.019886 for each of the three contrasts. These numbers characterize a projected response at one energy. The bounds below use the full matrices.

## 2. Two bounds independent of the chosen arrangement

Let $\lambda_n$ denote the lowest eigenvalue of the native star with $n$ active neighbors. For every Gram matrix of unit packets,

$$
\boxed{\lambda_n\le\lambda(S)\le\lambda_1.}
$$

For the first inequality, start with the native star tensor the identity in packet space. Restrict each neighbor to its own packet, leaving the receiver unrestricted. This compression cannot lower the minimum Rayleigh quotient. For the second, excite only one neighbor and the corresponding receiver packet. The one-link minimum is a permitted trial state. Both endpoints are attained by identical and orthogonal packets respectively.

The extra binding relative to $n$ independently responding cells therefore satisfies

$$
0\le Q_n(S)=n E_*[\lambda_1-\lambda(S)]\le n E_*[\lambda_1-\lambda_n],
$$

where $E_*>0$ converts model energy to MeV. The factor $n$ follows from the total norm convention. The lower bound is itself a failure for Be-8. An attraction-only minimum cannot give the observed negative binding relative to two alphas for any positive conversion. This model lacks a two-alpha continuum and cannot predict the resonance width.

### Which shape gains the most?

For four identical Gaussian packets use the [earlier width](FOUR_READS.md) $b=1.393$ fm and $S_{ij}=\exp[-|R_i-R_j|^2/(4b^2)]$. Keep the centers' RMS distance $R$ from their centroid fixed.

**The regular tetrahedron minimizes the energy lowering** among these packet configurations. To prove this, note that the set $\{S:\lambda(S)\ge z\}$ is convex because $D(z,S)$ is affine in $S$. The graph has all 24 tetrahedral label symmetries, verified on each matrix. Averaging over permutations gives $S(\bar q)=(1-\bar q)I+\bar q\,\mathbf1\mathbf1^\top$, where $\bar q$ is the mean of the six off-diagonal overlaps. Thus $\lambda(S(\bar q))\ge\lambda(S)$. The mean squared separation is $8R^2/3$. Convexity of the exponential gives $\bar q\ge q_{\rm reg}=\exp[-2R^2/(3b^2)]$. The regular matrix $S(q_{\rm reg})$ is a convex mixture of $S(\bar q)$ and $I$. Since $\lambda(I)=\lambda_1$ is the maximum, $\lambda(S(q_{\rm reg}))\ge\lambda(S(\bar q))$. This proves the result. It does not establish the preferred shape of a nucleus.

At $R=2$ fm the full-kernel values are as follows. The kinetic column comes from a separate antisymmetrized calculation. The two columns should not be combined into a nuclear spectrum without deriving their common state and energy reference.

| Geometry | Receiver lowering, MeV | Kinetic exchange increment, MeV |
|---|---:|---:|
| Regular | 0.52624 | 34.34457 |
| Axis shortened, then rescaled | 0.53511 | 36.73800 |
| One apex displaced, then rescaled | 0.56251 | 37.60192 |

The conditional attraction increases by 0.03628 MeV for the displaced apex. The kinetic term increases by 3.25735 MeV. A permutation of the same four centers changes neither result. The compact limit of the receiver model is an upper bound, not a proposed equilibrium configuration of sixteen fermions.

## 3. Binding test without an oxygen calibration

The field equations do not fix an absolute MeV scale. As a trial, assign the one-link minimum the measured helium-4 binding relative to a zero-energy free reference, $E_*=B_\alpha/|\lambda_1|$, with $B_\alpha=28.295662378$ MeV. This gives 3.93916 MeV per model unit for the full kernel and 3.95378 for the filtered kernel. We used no oxygen mass or radius to set either value. A common shift in the Hamiltonian changes this calibration, so the scale is conditional.

| Quantity | Full | Filtered |
|---|---:|---:|
| $\lambda_0$ | −7.075280 | −7.075280 |
| $\lambda_1$ | −7.183173 | −7.156614 |
| $\lambda_2$ | −7.225745 | −7.189298 |
| $\lambda_3$ | −7.259473 | −7.215158 |
| $\lambda_4$ | −7.288515 | −7.237433 |
| Maximum $Q_4/E_*$ | 0.421371 | 0.323276 |

The [AME2020](https://doi.org/10.1088/1674-1137/abddaf) atomic mass excesses give $Q_n=n M_{\rm ex}(^4\mathrm{He})-M_{\rm ex}(^{4n}X)$ in consistent energy units. Electron counts balance. All entries below are in MeV.

| System | Measured extra binding | Full upper limit | Filtered upper limit |
|---|---:|---:|---:|
| Be-8 | −0.09184 | 0.33540 | 0.25845 |
| C-12 | 7.27475 | 0.90168 | 0.69441 |
| O-16 | 14.43667 | 1.65985 | 1.27816 |

**Sensitivity.** Counting the entire energy shift relative to uncoupled bare cells instead, and calibrating the bare cell to helium, gives 3.41111 MeV for the full four-neighbor star. This includes the cost of changing the individual receiver environment. Using Paper XI's $C$ directly for $E_*$ with the separated reference gives 0.91511 MeV. Forcing the compact three-neighbor lowering to match carbon instead predicts 13.39166 MeV at the compact oxygen endpoint but also +2.70602 MeV for compact Be-8. This last test changes the calibration and cannot repair the sign.

**Scope.** The exact constraint concerns the specified quadratic Hamiltonian, a fixed norm budget and the packet compression. It leaves nonlinear collective interactions, nuclear exchange and coupling to additional degrees of freedom open. The discriminating next calculation would require a mechanism that permits a two-alpha breakup while increasing the attraction for three and four alphas. Strengthening the same attractive term alone fails that sign test.

## Reproduction

Run `python verify_receiver_energy.py --plot` in this directory with NumPy, SciPy, SymPy and Matplotlib. The script uses both original Flower matrices. For each it tests all 24 permutations per reference shape, 100 random Gram matrices and 100 random four-center arrangements with matched regular controls. It reads the same [mass tables](LOADING_SCALE.md) as the loading analysis.
