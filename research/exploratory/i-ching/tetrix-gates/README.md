# The 21 gates of the hexagram register

**[Tetrix synthesis](../tetrix-synthesis/)** · [Eight layers, 21 gates and the test at 192](../tetrix-synthesis/Tetrix-synthesis.pdf) · [38 study summaries](../tetrix-synthesis/trials.csv)

[Illustrated study](Hexagrams-and-MeV.pdf) · [Gate atlas](gate-atlas.png) · [All 21 gates](linear_gates.csv) · [64 addresses](addresses.csv) · [Mass test](#mass-test) · [Reproduce](#reproduce)

**Why 21?** Each gate sets aside 16 of the 64 hexagrams. Two different gates always share exactly four of those 16. Subtract the common background and the resulting patterns are orthogonal. Together they give a basis for all the contrasts preserved by the threefold rotation.

![All 21 gate patterns on the same eight-by-eight trigram grid, grouped as one coarse, four middle and sixteen fine](gate-atlas.png)

## How to read the atlas

Choose three coefficients from the four-element field, with at least one nonzero. The resulting equation specifies a gate. Multiplying them all by the same nonzero field element leaves the gate unchanged. This lets us set the **last nonzero coefficient** to one. The number of choices to its left gives the three groups.

| Gate equation over $\mathbb F_4$ | Free coefficients | Gates | Weight per gate |
|---|---|---:|---:|
| $w_1=0$ | None | 1 | $1$ |
| $a w_1+w_2=0$ | $a$ | 4 | $s$ |
| $a w_1+b w_2+w_3=0$ | $a,b$ | 16 | $1$ |

The atlas labels each group by these normalized forms. Within each group the masks follow the row order of [linear_gates.csv](linear_gates.csv), read left to right and then down. The CSV normalizes the **first** nonzero coefficient instead, encoding the field unit as digit 2. Both conventions give the same masks. For example, the first large square has code 200.

The middle Hadamard projector selects exactly the second group. The signed trace on this basis is therefore the coupling polynomial

$$
\boxed{f(4,s)=1+4s+16}.
$$

At $s=-1,0,+1$ the trace is 13, 17 and 21 respectively. The middle signal vanishes on **17 different gates**. The height ordering picks out the coarse one. Silence alone cannot select it.

**Mass test.** Counting four child positions for each of the 48 occupied hexagrams gives 192. The nuclear calculation tests an additional assumption that each position corresponds to one nucleon. The term lowered error slightly near 192 but increased it across the full sample. The finite geometry result holds independently of that assumption.

## From the I Ching to the boundary

[View the six-line diagram](hexagram-gate.png)

Use the [repository convention](https://github.com/fielddynamics/research/blob/667e9777801c2dd4f6e27e44c4080032f7fb5893/research/exploratory/i-ching/HEXAGRAMS_AND_THE_CLOSURE_READ.md). A solid line is one. Read the bottom three as a and the top three as b, both with weights 4,2,1 from bottom to top. These are six binary lines, with address values 0–63. They specify 64 patterns independently of their traditional sequence. Each paired digit is d = 2aᵢ+bᵢ. Pair lines (1,4), (2,5) and (3,6), in that order. Treat the line strings as text so that leading zeros survive.

The [Tetrix coordinates](https://github.com/fielddynamics/research/tree/667e9777801c2dd4f6e27e44c4080032f7fb5893/research/exploratory/i-ching/tetb-coordinates) are (4Vᵢ+2Vⱼ+Vₖ)/8 for the three digits i,j,k, using the four sign triples (+++),(+−−),(−+−),(−−+). Their component sum is (21−4h)/8 for h = a OR b. The height has only three bits and forgets which of 01,10,11 produced a one. Its population is 3 raised to the number of ones in h.

Filling h = 7,6,5,4 first gives 27+9+9+3 = 48. The excluded 16 have lines 1 and 4 both broken. Calling each occupied center four filled positions gives 192. Assigning one nucleon to each such position is a conjecture. Write χⱼ = (−1) raised to the bit in line j. The occupancy is the Boolean OR of lines 1 and 4, so its ordinary Walsh expansion is

    x = 3/4 − (χ₁ + χ₄ + χ₁χ₄)/4.

The three nonconstant characters cycle together. Under R(a,b) = (b,a XOR b), the 48 occupied addresses form 16 triples and the 16 reserved ones form five triples plus the fixed zero. This arithmetic does not identify a historical intention or a physical time direction.

## Proposition. The 21 centered gates span the invariant contrasts

Encode the digit 2a+b as a+bω in the field of four elements with ω²=1+ω. R is multiplication by ω. For a nonzero coefficient vector q in this three-dimensional space take the excluded set H_q = {w : q·w = 0}. Multiplying q by any nonzero scalar preserves this set. This gives 63/3 = 21 distinct choices. Here “linear gate” means this specific family of subspaces through zero. It does not cover all subsets of size 16.

Write b_q = 1/4 − 1_{H_q}, the occupied indicator with its average 3/4 subtracted. Each H_q has 16 points and two distinct such sets meet in four points since the two equations are independent. Thus

    ⟨b_q,b_r⟩ = |H_q ∩ H_r| − 4 = 12 [q = r projectively].

These vectors have zero sum and are invariant under R. There are 22 rotation orbits including zero, hence 21 independent contrasts after removing the common signal. The normalized b_q give an orthonormal basis. This is a finite projective geometry identity.

For the normalized symplectic Walsh kernel (−1)^(a·d+b·c)/8 on (a,b),(c,d), the transform of b_q is −2 on the three nonzero scalar multiples of the componentwise square of q and zero elsewhere. Indeed the binary exponent is the field trace of the product of one argument with the square of the other, summed over the digits. The sum over H_q vanishes outside its annihilator and equals 16 inside. Centering removes the zero frequency. The square in this statement matters for the chosen pairing.

Let J be the four-by-four uniform average and D = I ⊗ (I−J) ⊗ J. In Walsh coordinates D retains words whose third digit vanishes and whose second digit is nonzero. This selects four projective q, one for each possible first digit after normalizing the second. Of the remaining 17, one has only the first digit nonzero, and 16 have nonzero third digit. Consequently the restricted trace of I + (s−1)D is

    1 + 4s + 16.

The proposed face-first mask is the first-digit gate (200 in the file convention). It is the unique coarse gate. Its middle silence is shared by all 16 fine gates. Choosing it requires the height or coarse-scale assumption.

An exact inverse read also follows. If x is an inventory with total m and n_q is its sum on H_q, the coefficient along the normalized gate is (m/4 − n_q)/√12. Summing the squared coefficients over the four middle gates gives the squared middle power of the rotation-averaged inventory.

### Response on either side

The full middle power is xᵀDx. At the 48-center cut it vanishes. Removing the last complete quartet or adding the next one changes a single x entry by one. D has diagonal 3/16, so each gives the same power. If the read first averages the three rotations, the two cases differ. Removing one of the three height-4 centers changes three distinct first-digit regions by 1/3 under averaging. Power is 3(1/3)²(3/16) = 1/16. Adding one of the nine height-3 centers puts three changes of 1/3 in the same first-digit region with three distinct second digits. Their off-diagonal D entries are −1/16, giving 1/48. This is a 3 to 1 ratio of dimensionless powers. It is not an energy ratio. The script checks all twelve choices.

## Mass test

[Results chart](mass-results.png) · [Forecast scores](scores.csv) · [Mass data sources](SOURCES.md)

Use the repository's AME2020 extract and [Test 86](https://github.com/fielddynamics/research/tree/667e9777801c2dd4f6e27e44c4080032f7fb5893/research/nuclear/shell-closure-lab/test-86-three-neighbor) three-neighbor comparison. For mass number A imagine each occupied center taking four units. Finish one center before starting another. For a partial center use amplitude r/4 for r occupied units. The ordering among tied centers is unknown. Use a uniform average of the **power** over all permutations of the current layer. With L tied centers, m complete and one fractional entry f, the diagonal second moment is (m+f²)/L and the off-diagonal moment is ((m+f)²−m−f²)/(L(L−1)) for L>1. The script checks the formula by enumerating complete-center subsets around the cut.

For binding B use the measured double difference

    D_obs = B(Z,N) − B(Z−2,N) − B(Z,N−2) + B(Z−2,N−2).

The baseline combines the symmetry term, a fitted Wigner term and shell sharing. The added binding contribution is −g times the expected power. Apply the same double difference to it. Fit the shell and geometry coefficients together by absolute loss after the baseline Wigner fit. An unrestricted g below zero favors larger contrast. The penalty model enforces g ≥ 0. The prediction uses three other evaluated masses. The resulting error in D_obs equals that in the target binding. No absolute masses are derived from geometry alone.

The 1,732 standard Test 86 cases lose four targets above A=256. Training omits overlapping element ranges for each test band of ten Z values. A separate check excludes every training mass from the entire A=182–202 test range. The last check fits on 1,911 AME2016 stencils, using the earlier transfer study's refit of symmetry and Wigner coefficients, then checks 46 targets added in AME2020 with earlier neighbors. The data and several alternative hypotheses have been examined previously. These are retrospective comparisons with overlapping measurements.

| Mean absolute error in MeV | Cases | Shell | Face first | Rotation averaged | Penalty only |
|---|---:|---:|---:|---:|---:|
| Element holdouts | 1,728 | 0.311485 | 0.311972 | 0.312493 | 0.311838 |
| Target A = 192 | 8 | 0.225292 | 0.224506 | 0.225040 | 0.225292 |
| Center A = 192 | 7 | 0.181812 | 0.179346 | 0.181295 | 0.181812 |
| Mass holdout, centers 184–200 | 133 | 0.156612 | 0.155566 | 0.156151 | 0.156612 |
| Later evaluation | 46 | 0.433763 | 0.433671 | 0.434459 | 0.433763 |

The centered comparison uses A = 190,192,192,194. The fitted face-first g was negative in 10 of 11 element folds, including both folds covering those seven targets. Enforcing a penalty for contrast set g to zero in both. The small local reduction in error cannot support a binding reward for silence. The tip-first, Hamming-only and uniformly shared layer controls appear in scores.csv.

## How different are neighboring nuclei?

For each available five-mass sequence at constant N−Z, increment Z and N by two together. Define C(A) = 2B(A)−B(A−4)−B(A+4). The local excess is C(192)−[C(188)+C(196)]/2. This removes a smooth cubic trend along the chain. Five of eight excesses are positive and only three centers exceed both adjacent C values. Os-192 gives +0.523433 MeV and Pt-192 gives −1.082760 MeV. The mean is +0.0177 MeV and median +0.2451 MeV. These are differences of curvatures. They are not direct binding energies or decay rates. The two-neutron and two-proton variants step by two mass units. The sigma estimate in boundary.csv assumes independent mass errors and is descriptive only.

Any additive correction depending only on A makes exactly the same change to every chain centered at 192. Comparing two chains cancels it identically. The next discriminating observable would need an independently specified assignment of proton and neutron content to the gates.

## Reproduce

Run `sh check.sh` with Python 3.10+, NumPy, SciPy and Matplotlib. Run from this directory in a checkout containing the [nuclear shell lab](../../../nuclear/shell-closure-lab/). The scripts read the tables under data/, the 2016 table from Test 91 and the model from Test 86. They write all outputs here. [hexagrams.py](hexagrams.py) builds addresses and tied-layer moments, [gates.py](gates.py) checks the basis, [local.py](local.py) computes the mass differences, [forecast.py](forecast.py) fits all models, [atlas.py](atlas.py) draws the masks and [plot.py](plot.py) generates the illustrated overview. Keep digit columns as text to preserve leading zeros.
