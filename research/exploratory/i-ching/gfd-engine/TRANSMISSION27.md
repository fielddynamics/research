# Does native transmission give the Paper 07 coupling?

**The 21 contrasts are real features of the address algebra. The tested dynamics do not enforce the proposed serial transmission law.** We can recover the factor 17/13 with a chosen readout. Retaining the measured mixing breaks the product rule, even if an external controller supplies the proposed cycle.

[Paper 07 v7, Result 1](https://github.com/fielddynamics/research/blob/main/papers/07-dual-tetrad-topology-field-origin/v7/Dual_Tetrad_Gravity_And_The_Field_Origin.tex#L987-L1075) proposes the dimensionless tree-level strength

$$
\gamma_e=\frac{Gm_e^2}{\hbar c}
=\frac{(3+1)^2+1}{3(3+1)+1}\,\alpha^{1+4+16}
=\frac{17}{13}\alpha^{21}.
$$

The target is $1.749756\times10^{-45}$ with CODATA 2022 α, or $1.749832\times10^{-45}$ with the paper's $28/3837$. The two numbers are benchmarks. We use neither to construct the Hamiltonian, choose probes or find power peaks. This study tests the tree-level mechanism and leaves the loop model aside.

## A falsifiable prediction

[Proof 35](https://github.com/fielddynamics/research/blob/main/proofs/hadamard-gravity/README.md) supplies a physical question we can test. Let C move each contrast to its successor in a 21-cycle and let D multiply each by a complex amplitude. Then

$$
(CD)^{21}=\left(\prod_{j=0}^{20}D_{jj}\right)I.
$$

A single blocked input must extinguish **every** return. For an intensity perturbation of the outer grades, the slope of returned power is 17 times its unperturbed value. The signed slope on a transparent reference is 13. Their quotient gives the desired factor times the power product. The geometric mean power must still equal α.

We first let the engine propagate freely, then deliberately supply the cycle and restart the signal after every hop. For a positive control we additionally discard all off-diagonal amplitudes. These are different experiments.

| Test at model time 1 | Result | Meaning |
|---|---:|---|
| Native power on the prescribed forward edges | 4.533% | Reverse edges carry exactly as much |
| Native power off the diagonal | 82.479% | The proposed diagonal device mixes inputs |
| Native squared determinant | 2.383 × 10⁻⁶³ | Product of squared singular values |
| Routed slope divided by 13 | 1.764 × 10⁻²⁷ | All 21 single-block trials leave power |
| Forced diagonal slope divided by 13 | 4.951 × 10⁻⁵⁸ | Every single block extinguishes the return |

The slope rows use an equal incoherent input mixture. The exact integer calculation in [Serial read](SERIAL27.md) shows why the discrepancy persists near zero time. The routed power and every single-block power start at order 42. The forced diagonal power starts at order 66. The [squared determinant](GRAVITY_UNITS.md) starts at order 142. These are three distinct functions of time.

## From the six lines to 21 inputs

Each chamber retains four faces with sixteen subchannels each. In the [I Ching register](README.md) the six binary lines label 64 addresses. Grouping them into three ordered pairs gives (face, channel, subchannel). This encoding makes the calculation reproducible. It makes no historical claim about the order in which the text was composed.

The Chinese Pascal or Yang Hui subset table $P_{ij}=1_{j\subseteq i}$ is the parity of the binomial coefficient for the six-bit indices. Summing over common submasks gives

$$
(P\,\mathrm{diag}((-2)^{|j|})P^T)_{ik}
=\sum_{j\subseteq i\cap k}(-2)^{|j|}
=(-1)^{|i\cap k|}.
$$

Here $|j|$ counts set bits. After a digit permutation this is the threefold Walsh matrix for the four-element field. The 63 nonconstant frequencies group into triples under common multiplication by a nonzero field element. Summing each triple and dividing by $\sqrt{192}$ gives an orthonormal 64 by 21 matrix Q. Ordering triples by the last nonzero slot gives grade sizes 1, 4, 16. The [construction](singer27.py) verifies the cyclic order separately, including its physical address permutation.

The outer grades define a projector E of trace 17. Then $\mathrm{tr}(2E-I)=17-4=13$. These traces select masks. In [Contrasts](CHANNEL27.md) the invariant sectors for this projection have dimensions 1, 6, 4 and 10. Even though a four-dimensional sector exists, the four middle-grade contrasts are not that invariant sector.

## An obstruction at every read time

Use the resolved periodic pair, four ports, unit hopping and zero crystal momentum. The two cells each have 132 complex coordinates. Let H be the real symmetric vacuum Hamiltonian and let

$$
A(t)=[\exp(-itH)]_{A_1,B_0},\qquad K(t)=Q^T A(t)Q.
$$

Exchanging sites and chambers and reversing the three polar Origin components leaves H invariant. This exchanges the two measured chambers without changing their internal labels. Transposition also leaves the propagator invariant. Together these facts give $A=A^T$ and $K=K^T$ for every time.

For any single cycle of length 21, the forward and reverse edges are disjoint. The sums of squared amplitudes on those two sets are equal. Consequently

$$
\sum_j |K_{C(j),j}|^2\le \tfrac12\|K\|_F^2.
$$

This rules out any nonzero one-way shift times a diagonal in the same real basis at the two ends. It does not exclude different input and output bases, a driven protocol, a nonreciprocal carrier or an additional direction register. The proof concerns this particular vacuum response. A directed read would need its own dynamics.

## A joint read that works with mixing

There is a way to keep the entire measured K and still recover the trace factor. Launch all 21 independent contrasts in separate trials, retain complex phases, then measure the squared volume of the columns. Equivalently, apply K to the highest exterior power of the contrast space. For a diagonal intensity mask Y and small e, multiplicativity of determinants gives

$$
F_Y(e)=|\det(K\sqrt{I+eY})|^2
      =|\det K|^2\det(I+eY),\qquad
F'_Y(0)=|\det K|^2\mathrm{tr}(Y).
$$

This holds even for a mixing matrix. Taking the E slope over the transparent U slope therefore gives

$$
B_{\mathrm{joint}}=\frac{17}{13}|\det K|^2
=\frac{17}{13}\left(\prod_{i=1}^{21}\sigma_i(K)^2\right).
$$

At time 1 a five-point numerical derivative gives 17.000000 for the normalized E slope and 13.000000 for the reference. The calibrated result is **3.1160 × 10⁻⁶³**. Its geometric mean power before calibration is 0.00104221. The measured α is about 0.00729735. Individual gains need not be equal for the product rule to hold.

This is a possible collective measurement, with a precise extra assumption. An alternating multilinear observable of 21 vectors in 21 dimensions must be proportional to their determinant. Repeating any one vector in another slot kills the signal, just as blocking a column does. The current solver propagates one complex field. The 24-word sign pattern is a single vector in that field. There is no established detector that performs the alternating measurement on 21 distinct inputs or couples it to the oscillator. The engine computes this quantity as a diagnostic.

## Can the clock select the value?

The product $V=|\det K|^2$ is a candidate observable. It is invariant under orthonormal basis changes inside fixed subspaces. It differs from the product of individual column powers when the received columns overlap. Keeping all 64 output components instead gives $\det[(AQ)^\dagger(AQ)]$.

| Read rule | Time | log₁₀ V |
|---|---:|---:|
| Unit model time | 1 | −62.623 |
| Signed Yang Hui power peak | 1.549424 | −48.513 |
| Mean projected power peak | 1.816799 | −46.099 |
| First target crossing found by fitting V | 1.899080 | −44.757 |
| Double model time | 2 | −43.389 |

The first two power maxima detected by their respective derivative scans were stable under fourfold step refinement. These clock proposals adapt the [peak protocol](CLOCK24.md) to the same vacuum link. The grade product crosses the measured-α benchmark near 1.89908, 2.22115 and 2.27318. The grid may miss additional crossings. At the first one, moving 0.01 later raises V by 40%. Changing to the orientation frame leaves 13.5% of the target. Applying the joint read and fitting $V=\alpha^{21}$ moves the first match to 1.89121.

A different way to see the exponent is to weaken all four link amplitudes by a factor h. A single hop is linear in h to leading order. Where its integrated 21 by 21 coefficient has full rank, the determinant power scales as $(h^2)^{21}$. At time 1 the final halving gives slopes close to 21 for V and 1 for both mean and signed power against squared hopping. This explains how a 21st power can appear without identifying a per-link electromagnetic coupling.

## What survives in the other tests?

- [Prefactor](RANK27.md) uses the dual tetrad's scalar and triplet. Equal weights plus a shared extra scalar give 17/13. On an open resolved link at time 0.5 even the upper bound on the full to spatial power ratio is below 1.176.
- [Fine structure](ALPHA27.md) reconstructs a candidate 137 measurements on 132 independent amplitudes. Its additional fraction requires a weighting rule. The local Origin power depends on launch and time.
- [Vortex](ROTOR27.md) tests a circulating background and its reversal. Mean gain rises, yet the normalized product falls by more than six orders of magnitude at time 1. The signed launch mixes strongly.
- [Source](SOURCE27.md) finds a rank-one long-range susceptibility under imposed phase forcing of the real oscillator. The signed Yang Hui state has **zero** overlap with that pole. The AQUAL flux law needs an independently normalized source, a compatible field and a reciprocal coupling to probes.

The most direct next experiment is to **measure transfer from a localized, freely evolving excitation to the identified soft phase mode**. Use the five nonzero overlap components as a positive drive control and the signed pattern as a null control. Remove the external drive, track the integrated source and outgoing flux through increasing radii, then compare matched probes with different internal states. A persistent response would still need the same coupling in source and probe experiments before it could determine $g^2/\kappa$ in the scalar action.

## Reproduce

Open GFD-Transmission.html to inspect the matrices. The Field Lab's Transmission track has one live experiment and seven saved scans. Run the checks in [README](README.md). The browser solver launches 21 states. Its amplitudes are checked for reciprocity and its powers against the independent Python eigensum at 74 times. A complex elimination with row pivoting verifies the singular-value product. Six further scripts check the counts, sector algebra, local coupling, serial derivative, vortex tangent flow and source susceptibility. The release includes their numerical evidence.
