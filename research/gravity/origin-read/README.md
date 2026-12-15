# 11 · Which circulations reach the Origin?

[Five-page report](origin.pdf) · [Independent graph and Walsh construction](origin.py) · [Rational certificate](certificate.py) · [29 checks](test_origin.py) · [Test log](checks.txt) · [All shift triples](shifts.csv)

## Question and assumptions

Study 10 retained amplitude in three auxiliary ports. It also explored applying a sign to each port on reuse. Here we ask whether fixed free evolution can implement the sign and whether a central detector can read the circulation. A spatial phase labels a link between cells. A storage sign multiplies a state at a chosen time. These operations have different mathematical roles.

The model uses two 36-coordinate Stage IX cells at unit hopping, the full port, a fixed Bloch wave vector and the Study 08 input on the first path port B1. Each of the four spectator labels from a comparison is recorded separately, by replication or repeated preparation. We retain the scalar and three directional coordinates of both Origins. The count 72 applies to one spectator trial. The four trials have a common complex reference. No value of G, alpha or a physical time scale is used.

## Results and second checks

- **[T] Walsh conventions.** The three digit transforms give the same 64 by 64 matrix as direct trace characters. The normalized geometric four-point Hadamard matrix and the field trace table differ by one row exchange. Edge area vectors give the same encoder as the tetrahedral Hodge star. Both 21-dimensional comparison projectors agree with Study 09, including the full-space invariance check.
- **[T] Input dependence.** The earlier Stage IX row-balanced winding excites the directional Origin in two links. The skew circulation encoded here has zero row and column sums. Its leading central read is in the fourth power of the full matrix when starting at B1. Starting at the adjacent A1 gives a third-order read. This observation concerns amplitudes on a particular preparation.
- **[T] Phase selection for a stated objective.** Of all four unit phases, the three balanced Hadamard contrast patterns, up to overall phase, uniquely maximize the minimum squared gain of the fourth moment on the four-dimensional comparison image. The bound is 64/243. The proof uses the entire continuous phase family. The tests also exhaust the 64 relative fourth-root patterns. The filtered interface transmits none of these inputs.
- **[T] Exact clock check.** All 72 moments needed for the characteristic recurrence were evaluated on an integer matrix. An interval bound on the exponential certifies the power at pi for the first balanced pattern. The guaranteed sensitivity is on the encoded component. A detector with finite noise may struggle with the small gain.
- **[T] Amplitude recovery.** Ideal pre-shifts 0, 3 and 6 recover all 20 relative complex amplitudes using the two separate comparisons. Two shifts provide at most 14 independent measurements. For the minor on page 4, use the first independent rows of the stacked fourth-moment measurements in order, scaled by 18 sqrt(3)/4 as in design()/4. Stack their translates by the three powers, then retain the first 20 rows and first 20 columns. The determinant is 131072. A separate complex mean is required. The test also reconstructs an input numerically from the geometric graph exponential, independently of the minor.
- **[T] Free waiting.** The surviving chain from the balanced-array analysis forbids a universal sign reversal by free waiting at any fixed wave vector of the full model. The obstruction applies to an isolated stored port with arbitrary encoded input and independent spectator evolution. It leaves switched couplings, restricted histories of the stores and joint operations open.

## An error caught during verification

A first count treated every pattern with one exceptional sign as equivalent. The field turn fixes digit zero, so the compressed comparison distinguishes that digit. For the 16 real signs, the fourth-moment squared gains below are in units of 64/243. Each pattern and its global negative are counted.

| Phase family | Number | Squared gains on the four encoded inputs, in an eigenbasis |
|---|---:|---|
| Uniform | 2 | 0, 0, 0, 0 |
| Zero label exceptional | 2 | 0, 0, 9/8, 9/8 |
| One nonzero label exceptional | 6 | 5/8, 5/8, 1, 1 |
| Balanced | 6 | 1, 1, 1, 1 |

The answer depends on keeping the phase labels aligned with the Walsh frame. The exact tests check all four cases.

## Limits

The model supplies a reason to use a balanced measurement when worst-direction sensitivity at short times is the design goal. No dynamical rule selecting this objective or preparing its phases has been derived. The shifted readings assume an ideal route and fresh preparations. They do not implement a complete autonomous 21-step traversal, recover unknown gains from powers alone or establish the conditional gravitational formula.

## Reproduce

With Python 3.10 or later, NumPy, SymPy and SciPy, run in this directory

    python3 -B origin.py > results.txt
    python3 -B certificate.py >> results.txt
    python3 -B -m unittest -v

The first two scripts are independent of earlier studies. The tests import the sibling clock-alignment directory to compare against the earlier graph, encoders and projectors. Two runs of pdflatex origin.tex build the report. The times in results.txt use dimensionless hopping units.

## Sources

- [Proof 31](https://github.com/fielddynamics/research/blob/527566f/proofs/hadamard-vortex-return/proof.tex) for the designed clock and corner return, and [Proof 35](https://github.com/fielddynamics/research/blob/527566f/proofs/hadamard-gravity/proof.tex) for the trace characters and projective cycle.
- [Stage IX winding and Origin coordinates](https://github.com/fielddynamics/research/blob/527566f/research/hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py) and [balanced Bloch modes](https://github.com/fielddynamics/research/blob/527566f/research/electron-configurations/resonant-face-pairs/NATIVE_BLOCH_DISPERSION.md). The four-site chain for general phases comes from this prior balanced-array construction.
- [Study 08](../paired-core/), [Study 09](../clock-alignment/) and [Study 10](../coherent-memory/).
