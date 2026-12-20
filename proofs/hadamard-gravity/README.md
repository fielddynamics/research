# Proof 35 · A Hadamard cycle for the gravitational coupling

[![Lean CI](https://github.com/fielddynamics/research/actions/workflows/lean-hadamard-gravity.yml/badge.svg)](https://github.com/fielddynamics/research/actions/workflows/lean-hadamard-gravity.yml) · [Lean source](lean/HadamardGravity.lean) · [Formal scope and audit](LEAN_AUDIT.md)

[Proof and conditional comparison](GFD-Proof-35.pdf) · [The Tetrix and the Walsh basis](GFD-Proof-35-Notes.pdf) · [LaTeX](proof.tex) · [Python verifier](verify_gravity.py) · [56 original checks](verification.txt) · [20 supplementary checks](referee_checks.txt) · [10 revision checks](revision2_checks.txt) · [Review and revision notes](REFEREE_REVIEW.md)

[Illustrated guide to the reversible transform](guide/Hadamard-Guide.pdf) · [Interactive Walsh lab](guide/Hadamard-Lab.html) · [Guide source and checks](guide/)

**How could one amplitude read a determinant?** Give each of 21 independent Walsh contrasts a transmission amplitude. Route a signal around a cycle that visits each contrast exactly once. At the end every input returns multiplied by the product of all 21 amplitudes, even when the gains differ.

Proof 35 shows how a serial read can produce G's form. The conclusion depends on the source law and electromagnetic calibration in Theorem 4. The cycle is a candidate readout. Its physical realization remains open.

## Which previous results matter?

| Existing proof | What we use | Question for the new proof |
|---|---|---|
| [4 · Hadamard cube frame](../hadamard-cube-frame/) | The tetrahedral four-point matrix | How does it sign the 64 Tetrix addresses? |
| [12 · Sierpiński blocks](../g-null-rotation/) | The Pascal factorization and graded traces | Can the diagonal count be read by a specified operation? |
| [26 · Recursive field closure](../recursive-field-closure-response/PROOF_26.md) | The invariant contrasts, proposed determinant and scalar action | Can a single returned intensity measure that determinant? |
| [31 · Hadamard return](../hadamard-vortex-return/) | The middle sign under its prescribed wiring | What happens when the four reversed positions move? |
| 34 · Cyclotomic tower, “Same linear response, different curvature” | The projective plane and response comparison | Which calibration yields the ratio of traces? |

## From addresses to a cycle

The three Walsh sweeps produce 64 coefficients. The constant coefficient of a mass vector is the total mass divided by eight. The simultaneous rotation of the three digits groups the remaining 63 characters into 21 triples. Their normalized sums give the invariant contrasts. Sorting by last nonzero frequency digit gives groups of 1, 4 and 16.

On frequencies in $\mathbb F_4^3$, use $L(a,b,c)=(\omega c,a+c,b+c)$ with $\omega^2=\omega+1$. It advances all 21 projective points in a single cycle. It acts on the original addresses by pulling functions back along the transpose. This is a permutation of labels. A rigid tetrahedral rotation cannot perform it.

Let $C$ be the cycle and $T$ a diagonal transmission in that basis. Any single cycle gives the product below. The Singer ordering fixes the placement of the four middle directions used in the scans. The three Walsh sweeps define the coordinates. The 21 applications below are a separate operation, which can be computed on a single frozen record.

$$
(CT)^{21}=(\det T)I,\qquad \det(T^\dagger T)=\prod_i p_i,\qquad p_i=|t_i|^2.
$$

Reversing the four middle directions gives $U=I-2D_2$. Its even projector is $E=(I+U)/2$. With local intensities perturbed by factors $1+eY_{ii}$, the complete return $F_Y$ obeys

$$
\frac{\partial_e F_E(T,0)}{\partial_e F_U(I,0)}
=\frac{17}{13}\prod_i p_i.
$$

The denominator uses a transparent reference. For masks $Y,Z$ the slope ratio is $(\operatorname{tr}Y/\operatorname{tr}Z)\prod_i p_i$. The choice $E,U$ supplies the inherited ratio $17/13$. If both measurements use the same transmitting device, the common product cancels when nonzero.

## What would distinguish the hypotheses?

1. Resolve each single-step output in the basis to check diagonal transmission. Then compare the 21-step return on each basis vector with its predicted complex amplitude using a common phase reference. A blocked direction in the diagonal model extinguishes the whole return.
2. With a detector that reports only a group total, use the four inputs in each row below. An equal incoherent mixture gives $y_k/4$, so multiply its reading by four. If separate measurements give every $p_i$, no inversion is necessary. Index 0 is the first coordinate direction in frequency space. The shifts follow the cycle on page 2.
3. Compare the reconstructed product with the complete return. If within-grade uniformity is uncertain, the 21 shifted masks recover every column intensity. For a mixing device check column overlaps and the routing independently.

| Shift | Four inputs | Expected total when each grade has a single intensity |
|---|---|---|
| 0 | 1, 4, 14, 16 | $4\gamma_2$ |
| 1 | 2, 5, 15, 17 | $4\gamma_3$ |
| 20 | 0, 3, 13, 15 | $\gamma_1+3\gamma_3$ |

Equal intensity $\alpha$ predicts the same sum $4\alpha$ everywhere. Full-cycle agreement is weaker. Page 4 shows why even three matching sums and a matching product can hide unequal intensities within a grade. Section 4 on page 3 gives two different routes that agree on every scan and on both perturbed returns.

The [two-page companion](GFD-Proof-35-Notes.pdf) shows why the same three sums recover intensities that are constant modulo three, describes the three Fano subplanes and gives the sharp least singular value $\sqrt{(7-\sqrt{21})/2}$. The inverse amplifies absolute errors in the sums by at most $0.910$ in Euclidean norm. Only uniform diagonal patterns commute with the one-step cycle.

## Where gravity enters

[The topology proposal](https://github.com/fielddynamics/research/blob/e2b5cd41c63301abad76d9f1881c518dff9cb732/research/g_from_topology/g_matrix_synthesis.md) is recovered if the scalar action of Proof 26 selects the calibrated ratio as $g^2/\kappa$ and the geometric mean of the 21 intensities is $\alpha$. Then

$$
G_{\rm tree}=\frac{17}{13}\alpha^{21}\frac{\hbar c}{m_e^2}.
$$

The proof derives the finite response and the implication for the specified scalar action. It leaves open the physical selection of this cycle, the coupling to matter and the electromagnetic calibration. Theorem 4 uses no fitted value of $G$ or loop correction.

Section 7 tests a [separate hypothesis](../../research/g_from_topology/synthesis_one_loop_G.md) suggested by the tree-level residual. The [Schwinger term](https://doi.org/10.1103/PhysRev.73.416) belongs to the electron’s magnetic anomaly. Applying the factor $1+\alpha/(2\pi)$ once to the complete gravitational coefficient gives $6.67421905\times10^{-11}$ in SI units, 12.13 ppm below the 2022 CODATA value. Deriving that coefficient for gravity remains open. The [comparison script](verify_one_loop.py) checks the arithmetic and the first-order condition on the source coupling and stiffness.

## Reproduce

Run `lake build` inside `lean/` with the pinned Lean 4.36.0 toolchain. GitHub Actions runs the build and checks the axiom reports on changes to that package or workflow.

Use Python 3.10 or later with SymPy and a LaTeX installation with TikZ and the standard AMS packages. The single-column layout uses the same LaTeX article template as Proof 31. The separate [companion source](notes.tex) gives the cube construction, Sierpiński identities and the proof of the two cycle periods. Run the following commands from this directory.

~~~sh
python -B verify_gravity.py
python -B verify_referee.py
python -B verify_revision2.py
python -B verify_one_loop.py
pdflatex -jobname=GFD-Proof-35 proof.tex
pdflatex -jobname=GFD-Proof-35 proof.tex
pdflatex -jobname=GFD-Proof-35-Notes notes.tex
pdflatex -jobname=GFD-Proof-35-Notes notes.tex
~~~

The first three scripts run **86 exact checks** in all. The [Revision 2 verifier](verify_revision2.py) imports the guide’s sign table and checks the two label conventions. The [guide](guide/README.md) also has a separate verifier and build instructions. The [supplementary verifier](verify_referee.py) imports field operations from the original script and reconstructs the mask independently from its recurrence. The Lean package checks the finite statements and the lifted period used in Proof 36. The checks concern mathematical identities and counterexamples. They contain no observational test of gravity.
