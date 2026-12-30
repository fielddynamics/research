# Does field closure generate a determinant?

**A single Origin can resolve all 21 directions in a five-unit network. The measured field responses still survive the loss of one direction.** This is the key distinction between having enough information to reconstruct a determinant and observing a native physical quantity that obeys its law.

We tested the 64-address chambers, the 3+1 Origin, free and constrained evolution, the TIME circulation, the real nonlinear oscillator and a localized disturbance on two finite lattices. The solver contains no fitted value of G. Results below concern the dimensionless model.

## What the two research folders require

The [gravity series](https://github.com/fielddynamics/research/tree/main/research/gravity) provides a sequence of experimental tests. Studies 1–5 distinguish balancing seven classes from balancing all 28 loads. Studies 6–12 examine routing, timing, memory and phase recovery. [Study 13](https://github.com/fielddynamics/research/tree/main/research/gravity/free-read) gives a particularly useful alternative to changing the instrument between launches. Studies 14–17 address the extra information needed for coherent powers. [Studies 18–22](https://github.com/fielddynamics/research/tree/main/research/gravity/aperture-source) describe how a signed aperture can be excited. The orientation of one tetrahedron supplies an alternating sign. Detecting an oriented volume of 21 independent fields requires another argument.

The [G from topology matrix construction](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/g_matrix_synthesis.md) uses the three weights $I_s=P_1+sP_4+P_{16}$ on disjoint grade projectors. Thus $\det(\alpha^{I_s})=\alpha^{17+4s}$. The [closure climb](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/g_from_the_closure_climb.md) asks why the endpoint sets the exponent and the mean divided by the start sets the prefactor. [Proof 26](https://github.com/fielddynamics/research/blob/main/proofs/recursive-field-closure-response/PROOF_26.md) and [Proof 35](https://github.com/fielddynamics/research/tree/main/proofs/hadamard-gravity) state the physical premises needed to reach Paper 07.

We used the more stringent acceptance test in [Atomic inverse reconstruction, sections 2, 6 and 7](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/ATOMIC_INVERSE_RECONSTRUCTION.md). If a scalar response P is invariant under independent unitary basis changes, multiplies under serial composition and gives $|t|^2$ when one direction has gain t and the rest are transparent, singular value decomposition forces

$$
P(K)=\prod_{j=1}^{21}\sigma_j^2=|\det K|^2.
$$

This law makes a risky prediction. Blocking **any** one direction must kill the response. Even an arbitrary change of basis cannot save it. Simultaneous agreement alone does not imply that law. For example, a single common random gate of success probability p makes all 21 directions succeed together with probability p.

## Block a direction and let the others settle

Let X insert the 21 real Walsh columns into B₀ and Y insert them into A₁ on the resolved periodic pair at zero crystal momentum and unit coupling. For the vacuum $U(t)=\exp(-itH)$ and $K=Y^T U(t)X$. For a real unit vector c impose a constraint for the full history, with

$$
P_c=I-Xcc^TX^T,\qquad K_c=Y^T\exp(-itP_c H P_c)P_c X.
$$

The generator is Hermitian. The field remains in the allowed subspace and conserves power. Since $K_cc=0$, the determinant vanishes identically. At time one each constrained transfer has numerical rank 20. We use 21 equal trials, counting the missing input as zero, without rescaling the other 20. The second basis is a real orthonormal discrete cosine transform of the first.

| Observable at time 1 | Unblocked | 21 Singer clamps | 21 rotated clamps |
|---|---:|---:|---:|
| Received contrast power | 0.030289 | 0.027239–0.030300 | 0.022733–0.030417 |
| Total second-site power | 0.057124 | 0.050180–0.057109 | 0.046244–0.057451 |
| Power in four Origin components | 0.003931 | 0.003264–0.003862 | 0.002540–0.003963 |
| Inward power current | 0.070074 | 0.061234–0.075775 | 0.055554–0.074135 |
| Squared determinant | 2.383 × 10⁻⁶³ | 0 | 0 |

The last four digits of ranges are rounded. These particular powers and currents fail the deletion criterion. We also [re-solved the nonlinear carrier](CHARGE28.md) after each clamp. The fixed-power response to varying the contact energy stays positive under every single clamp with positive long-wave curvature. Singer index 14 destabilizes the uniform solution. Its stationary value is excluded from that comparison. A change of contact strength has zero static phase charge by common phase symmetry. An externally imposed phase force still sees a long-range pole. Neither probe has an established identification with mass.

## Why free return does not multiply the two projected determinants

At the midpoint split the state with $P=YY^T$. In this reciprocal vacuum the B₀ return obeys

$$
X^T U(2t)X=K^T K+X^T U(t)(I-P)U(t)X.
$$

The transpose appears because this is another forward time interval. The first term is what remains if the instrument discards everything outside the A₁ register halfway through. For $t=1$ the mean return power is **0.533853** in free evolution and **0.001931** after filtering. The two base-ten log determinant powers are −13.537 and −125.246. Some of the complement never left the initial site. The two amplitudes interfere. This checks the composition premise at a specific proposed interface. The complete unitary field preserves its full volume.

## A constructive read from one scalar Origin

The archive's three-unit result uses a different 36-coordinate cell and a four-chamber encoding. With the engine's 132-coordinate cell and a single B₀ launch, our [rank proof](READ28.md) finds four visible directions at zero momentum and twenty at a three-unit neighbor. A repeated port offset makes the signed Yang Hui pattern invisible. Four distinct offsets still admit an odd symmetry fixing any chosen scalar detector. **Five units suffice and are minimal for this cyclic wiring and one scalar detector.** Each unit contains two cells. The ten-cell example has 1,320 complex coordinates and offsets $(1,2,-2,-1)$ modulo five.

We then joined the observability test to an actual link. In this separate ring experiment X launches on the first cell of unit zero in chamber B. Y selects the second cell of unit one in chamber A. The scalar detector d is on the first cell of unit two. For times $m\Delta$, $m=1,\ldots,21$, stack rows $d^T U(m\Delta)$ into L. Let $M=LY$ be the independently measured response of the detector to receiver launches. Pass 21 distinct inputs through the link for time t.

- If we keep only the receiver subspace at t, the measured matrix is $F=L YY^T U(t)X=MK$. A calibrated instrument recovers $|\det F|^2/|\det M|^2=|\det K|^2$ whenever M is invertible.
- Free propagation instead gives $F_{\mathrm{free}}=LU(t)X$. The complement reaches the same scalar detector. Applying the identical calibration to this record tests whether the field isolated the receiver on its own.

| Sample spacing | log₁₀ calibrated power with filter | log₁₀ calibrated power free | Condition number of M |
|---|---:|---:|---:|
| 1 | −150.720 | −9.845 | 9,179 |
| π/2 | −150.720 | −10.840 | 1,689 |
| π | −150.720 | −8.856 | 3,650 |

These are the five-unit link results at $t=1$. The two-cell determinant belongs to different geometry. Ratios used complex phase records across 21 launches, plus the receiver calibration. This protocol does not compress a complete transfer matrix into a single scalar sample. In nine trials over three link times and three sample spacings, the filtered ratio agrees with the independently calculated link value within 0.00001 in base-ten logarithm. We cross-checked the unit-spacing case with independent real-space sparse evolution. Small singular values make these ideal noiseless diagnostics. The ratio removes clock sensitivity only after the filter has isolated the desired subspace.

## Does the topology ratio survive measured losses?

The proposed grade counts give $17/13$ for equal weights. As a sensitivity test, define the actual logarithmic loss operator $D=-\log_{10}(K^\dagger K)$ on full-rank samples. Test the extension $\det(10^{-D I_s})$, whose negative base-ten logarithm is $\mathrm{tr}(D I_s)$ even when D and the grades do not commute. This is a diagnostic choice. We do not assume the field uses it.

Write $a,b,c$ for the traces of D in the one, four and sixteen dimensional grades. The ratio of the outer to the signed logarithmic losses is

$$
R=\frac{a+c}{a-b+c},\qquad R=\frac{17}{13}\iff \frac{a+c}{17}=\frac{b}{4}
$$

when the denominator is nonzero. Thus equal losses in all 21 directions are unnecessary. Equality of two group means suffices. At time 1 on the periodic pair the three traces are 2.611857, 11.094995 and 48.916057. The measured ratio is **1.274405**. Over 71 samples from 0.5 through 4 it ranges from 1.21919 to 1.36338. The ratio of prescribed mask slopes in [Study 27](TRANSMISSION27.md) remains exactly 17/13 because those masks count directions. The two tests measure different things.

## What the five mechanisms achieved

1. **Recursive registration.** [Parent detail analysis](TREE28.md) exhibits orthogonal launches with the same 64 received tile powers and all the same complex parent sums. Repeating one launch in place of the other drops the determinant to zero. Interfering inputs in pairs lets 441 controlled powers reconstruct the full Gram matrix. Accounting for shared directions via successive Schur complements then gives the determinant.
2. **Directional circulation.** [Winding reversal](WINDING28.md) leaves the preferred direction of the prescribed cycle unchanged at the sampled clocks. At unit time even the best possible cycle carries at most 15.24% of projected power on either winding.
3. **A clock selected by TIME.** [Current-triggered reads](TIME28.md) avoid calibrating a time against α. With ±1% perturbations the geometric mean powers at the first returns are 0.002234 and 0.000712. A third common phase revolution comes close per gain but overshoots the target product by 85.5%. Absolute phase depends on the frequency reference.
4. **Coupling to the soft mode.** [Energy and phase tests](CHARGE28.md) distinguish a reciprocal material response, a vanishing static phase charge for that perturbation and a nonzero response to an imposed phase force. The [Green response analysis](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/CLOSURE_INFORMATION_AND_GREEN_RESPONSE.md) calls for the source and probe to follow from one energy. Neither the trace count nor a Gaussian determinant supplies that coupling.
5. **Sustained source and acceleration.** [Unforced releases](FALL28.md) have zero long-time mean net phase source on the two finite domains by a relative energy bound. At time 0.8 the mixed launch shifts two otherwise matched accelerations by −0.004065 and −0.002951. The symmetric pole launch gives the same shift for the pair. The test addresses a transient near the launch and leaves a far-field limit open.

## Independent AQUAL check

We reused the [Study 25 trial potential](AQUAL25.md) and [AQUAL geometry](AQUAL23.md). The scalar at a site is the imaginary perturbation projected on its carrier divided by the carrier power. Each edge contributes the difference in that potential multiplied by the average of the two endpoint gains $g/(1+g)$, with g the local root-mean-square edge difference over four bonds. The calculation sums outward flux over nested cuts. This is a diagnostic on top of the unforced evolution, with no AQUAL force applied to it.

| Launch on 83 cells | Flux through layers 0–1 at time 4 | Flux through layers 0–2 at time 4 | Mean through layers 0–1 over 0–4 | Mean through layers 0–2 over 0–4 |
|---|---:|---:|---:|---:|
| Signed | +0.001433 | −0.00002557 | +0.0004085 | −0.00000858 |
| Pole | −0.018294 | +0.00066529 | −0.0082726 | +0.00043039 |
| Mixed | −0.006665 | +0.00023678 | −0.0032426 | +0.00017516 |
| Static unit-source control | 1 | 1 | 1 | 1 |

The unit-source solution verifies the flux calculation in the static case. All three free launches reverse sign between cuts, including in the four-unit averages. The largest absolute change of the three inner flux histories between 41 and 83 cells is below 0.000009. This excludes a stationary exterior with a single enclosed source and no intervening sources for this trial potential during the tested interval. Other potentials and asymptotic limits require separate tests.

## The next discriminating experiment

The ring gives an explicit target for a physical read. Seek a local register that suppresses the unwanted paths **during free dynamics**, stores the independent residuals between grades and couples to a reciprocal matter response. Test it with the two indistinguishable parent records, a duplicated column, and rotated clamps. Require its response to vanish for every missing direction, remain unchanged when only the sampling reference is changed, and have the independently measured source and probe normalization. A mechanism that passed would supply new physical evidence for the conditional determinant rule. The measured responses here do not pass.

## Reproduction and scope

See [README](README.md) for commands and the standalone viewer. [The pin solver](det28.js) and [the spectral calculation](det28_data.py) use separate integration methods. The [five-unit calculation](history28.py) compares Fourier propagation to direct sparse evolution. [The flux check](flux28.py) uses the same three launches as the packet test. All energies, clock times and accelerations are in engine units. These tests concern the tree-level mechanism. The extra one-loop factor discussed in [G from topology](https://github.com/fielddynamics/research/tree/main/research/g_from_topology) has not been derived or inserted.
