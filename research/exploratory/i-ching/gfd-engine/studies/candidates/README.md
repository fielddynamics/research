# GFD research priorities after Study 28

Four reviewers assessed registration, topology, material coupling and independent verification. I ranked the candidates by evidence in the existing dynamics, number of extra assumptions and how decisively the next experiment could fail. The rankings are research priorities, not probabilities.

## 1. Nonlinear registration of the signed Yang Hui direction

**Best next experiment with the current engine.** The mechanism already in the solver can reveal information invisible to all the linear Origins. Whether it retains the specific information required by a determinant is open.

In the five-unit ring of Study 28, let eⱼ put the normalized signed Yang Hui pattern χ/√24 on chamber A of the second cell of unit j. Let U be the sum of these five vectors. The receiver Y consists of the 21 Singer directions on this chamber in unit 1. It contains e₁. All calculations use the resolved four ports with offsets (1,2,−2,−1).

The four states obtained by putting χ uniformly on each of the four chamber positions within a repeated unit span an invariant subspace of the linear Hamiltonian. Every Origin component vanishes on this subspace. Its restricted Hamiltonian is exactly

    1/36 × [108  −72    0   24]
           [−72  108    0    0]
           [  0    0  108  −72]
           [ 24    0  −72  108]

We verified the invariant subspace with integer matrices. Reflecting the sign of that entire subspace preserves power, quadratic energy and all subsequent linear Origin records. This is stronger than the ambiguity of a single scalar detector.

Take 20 orthonormal receiver columns perpendicular to e₁ and complete the frame with either of the following unit inputs, written in e₀,…,e₄ coordinates.

    f = (0, 0, −2, −1, −2)/3
    g = (2, 2,  0,  1,  0)/3 = f + 2U/3

They are related by the invisible reflection. Their multisets of pair radii agree, so the nonlinear contact energies also agree initially at every common launch amplitude. The receiver has squared determinant 0 for the first frame and 4/9 for the second, because their last columns project to 0 and (2/3)e₁. This concerns the prepared frames at the registration instant. It does not compute a new propagator determinant. The maximum linear Origin amplitude discrepancy across 17 snapshots and all ten cells was below 10⁻¹⁶.

For the nonlinear trial we evolved the differing column of each frame separately, with unit contact strength. At each sample we summed squared moduli over the four Origin components per cell and measured the absolute difference between the two runs. The first number below is the maximum across ten cells and times 0, 0.25, …, 4. The second uses the fixed first cell of unit 2.

| Launch amplitude | Largest sampled power difference | Fixed detector difference |
|---:|---:|---:|
| 0.125 | 1.449 × 10⁻⁹ | 5.291 × 10⁻¹¹ |
| 0.25 | 1.154 × 10⁻⁸ | 4.407 × 10⁻¹⁰ |
| 0.5 | 9.126 × 10⁻⁸ | 3.813 × 10⁻⁹ |
| 1 | 6.999 × 10⁻⁷ | 3.539 × 10⁻⁸ |

Tightening integration tolerance from 10⁻¹¹ to 10⁻¹³ preserved the reported differences within the script tolerance. A cubic difference is consistent with the interference of a linear field and an amplitude-squared force correction. Ordinary nonlinear mixing could account for this effect. The two launches also have different spatial profiles. These trials alone establish neither registration nor gravity.

**Next discriminating test.** Fix the detector, times and integrated observable before evaluation. Blind the trial labels. Vary the other 20 columns as well as the signed column. Include duplicate and rotated columns, equal-volume pairs with different local power profiles and unequal-volume pairs with matched local records. Compare contact strength zero with unit strength. For a process to register a frame it must retain some memory across inputs. A sequence of independent measurements summed after each reset cannot implement an alternating response. Reject a determinant law for the tested observable if it persists on a deficient frame, depends on basis at fixed volume, or follows local occupation alone.

## 2. Find the physical gravity source in parallel

**Highest priority for gravity itself.** A static long-range response needs a mode and a source that can excite it. On the real carrier of Study 28 a common phase change costs no energy. Each local phase-invariant source or probe has zero leading overlap with that mode. Two analytic overlaps of order k remove the 1/k² pole. The amplitude Hessian is B+D, where B is the phase Hessian and D is positive semidefinite. If B is positive semidefinite with just the common phase zero u, an amplitude zero would also need Du=0. Positive contact strength and an occupied pair exclude this on that branch.

Screen a dynamically stable, symmetry-distinct background for an additional low-energy collective mode. Check the full wave-vector range for instability. Only if a candidate survives, measure reciprocal source and probe derivatives of the same energy. In three dimensions, require the k²-scaled static response to approach a finite nonzero isotropic limit that factorizes across independently measured probe masses. Compare several directions, multiple probe types and increasing domains. Stop if the candidate is unstable, decouples from matter, or requires externally imposed phase forcing. AQUAL flux checks and acceleration tests then have a physical target. This is a harder and less certain project than the registration test.

## 3. Use the 3+1 Origin as a measurement control

In the restricted 42-dimensional problem comprising the receiver and its mirror, reflection leaves the scalar unchanged and reverses two polar components. One scalar history resolves 21 dimensions. Adding either sign-reversing component resolves 42 by exact derivative-rank checks. Adding only the reflection-even component leaves rank 21. With 21 equally spaced samples one time unit apart, all four components give a numerical condition number near 426, versus about 9,179 for scalar plus one odd component.

A second calculation checks an oriented intensity measurement |s+x|², with s the scalar and x one reversal-odd component. The real and imaginary parts of the unknown Hermitian input correlation matrix contain 903 and 861 parameters. Taylor rows of the intensity in those two blocks have full ranks modulo both 2003 and 2011. Thus in an ideal continuous history the correlation matrix is identifiable on that restricted input space. A pure launch is then fixed up to common phase. No experimentally practical noise bound follows. This read also requires a chosen orientation and is blind to the uniform signed sector when arbitrary complementary fields are allowed.

Use these controlled records to benchmark recovery, and test under added noise and off-register paths. Postpone any inference from the time-record determinant to a gravitational source.

## Lower priorities

Hold off on fitting TIME periods to α, forcing a one-way cycle, pinning index 14 to reach criticality, or adjusting the 17/13 ratio. These approaches either require an extra selector or encounter instability in the tested implementation. They can be revisited if a separate physical mechanism fixes the assumptions.

## Reproduction

The accompanying scripts use GFD Field Lab v28, commit e508371. The two matched-frame scripts intentionally use different pairs. The main result above uses matched28.py. The earlier priority28.py matches the quadratic energy only. The other controls are selection28.py for fixed local read leakage and lift28.py for intensity rank. Outputs are supplied alongside the scripts. The work is exploratory and leaves the engine unchanged.

Further reading includes the archive's [gravity series](https://github.com/fielddynamics/research/tree/main/research/gravity), [atomic registration theorem](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/ATOMIC_INVERSE_RECONSTRUCTION.md), and [Green response analysis](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/CLOSURE_INFORMATION_AND_GREEN_RESPONSE.md). See DET28, READ28, CHARGE28, FALL28 and INVARIANT16 in the v28 source for the underlying tests.
