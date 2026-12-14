# Proof 35 · Prepublication review

## Task 1 · Defects in the five-page manuscript

This is an internal mathematical and editorial review, not an external referee report. Line references point to the [reviewed source at e359cc1](https://github.com/fielddynamics/research/blob/e359cc130ef9a5620a40cc91500418697f916319/proofs/hadamard-gravity/proof.tex). The list records the findings before revision. “Major” means a statement needs a hypothesis or a proposed inference admits a counterexample. “Proof” means the claim survives but the reader has to supply a step. “Editorial” covers navigation, terminology and reproducibility.

**Recommendation before revision.** Retain the four numbered theorems. The finite product identity holds for a fixed diagonal transmission. The generalization beyond the 21-point scan needs qualification. The gravity result remains conditional on two independent physical inputs. The paper should show how a reader could distinguish those inputs from the finite algebra.

| ID | Original lines | Priority | Finding and required change |
|---|---|---|---|
| 01 | 1–33, 63–67 | Editorial | The first paragraph asks a question without stating the main result or identifying the physical assumptions. Put authorship at the top and give the conclusion and limits before the geometry. |
| 02 | 34–39 | Proof | Derive both barycentric coordinate lists, the six extreme points and the composition order that produces the weights 4, 2, 1. Explain why recursion is optional. |
| 03 | 41–53 | Proof | Separate the 64 integer signs in one row from their reduction modulo two. Specify how binary, tetrahedral and field row orders correspond, including the factor of eight. |
| 04 | 55–62 | Proof | Define the inner product and mass input. Prove character cancellation by translation and explain why the transform inverts. |
| 05 | 69–78 | Proof | Explain the factor 192 in the squared norm and distinguish the 21 invariant contrasts from all 63. Derive the prefix projections explicitly. |
| 06 | 80–87 | Proof | Show the intermediate powers of L and distinguish the 63-step address permutation from its 21-step action on projective points. Explain the use of the term Singer cycle. |
| 07 | 89–124 | Proof | State the fixed linear map, complex space, input normalization and adjoint convention. Distinguish the measured magnitude from the complex determinant. Connect the figure to a reproducible calculation of the four indices. |
| 08 | 127–133 | Proof | Spell out the tensor wiring that gives the middle sign. A local reflection alone does not select that wiring. Separate direct application from differentiation. |
| 09 | 135–148 | Proof | Define the perturbed return as a norm ratio. State how independent source calibrations change the answer and what happens if a channel is blocked. |
| 10 | 148–154 | Major | Curvature can discriminate the stated linear models only with controlled second-order response. Adding a local quadratic term changes curvature while preserving both slopes. Derive this correction and display the alternative response behind 137/289. |
| 11 | 156–162 | Proof | Restrict the degree bound to an unprocessed product of independent amplitudes. Explain what equal intensities imply for phases and preserve the numerical example. |
| 12 | 165–178 | Proof | Derive the mask from a field recurrence, define every entry of B and prove the difference count without relying on the picture. Clarify separate input preparations versus aggregated sums. |
| 13 | 178–185 | Major | Removing one arbitrary incident point from each line can erase an entire column. State the permutation condition that suffices for the bound and derive it. Specify the absolute error norm and avoid implying relative product accuracy. |
| 14 | 187–196 | Proof | Separate column power, Gram determinant and full return. Explain equality for positive powers, the zero-column case and the factor 16/25. |
| 15 | 198 | Major | A common phase reference tests a scalar return but cannot identify diagonal routing. Taking T equal to the cycle itself reproduces the identity device's scans and full return, even under the diagonal masks. Show which additional measurement resolves this ambiguity. |
| 16 | 200–219 | Proof | State the domain, units, boundary condition, fixed densities and point limit. Show the variation, Green function, factor of one half and self-energy subtraction before matching Newton's kernel. |
| 17 | 221–235 | Proof | Three scalar sums assume equality within each grade. Specify the scope of the lower bound and count distinct preparations separately from the number of scalar sums. |
| 18 | 237–241 | Major | Agreement of three sums with the product does not validate grade uniformity. Give a positive counterexample and identify a fourth shift that detects it. |
| 19 | 243–244 | Proof | Separate the selection of the source law from the choice of geometric mean. State exactly what G can identify under those assumptions and what remains untested. |
| 20 | 246–251 | Editorial | Make the source comparisons self-contained, align test descriptions with what is computed and give reproducible build instructions. |

**Checks retained.** The two tetrahedra, the mod-two identity, the sign of the signed reference slope, the entries of the three-row table and the attractive sign of the interaction all survive review. No change to the coefficient 17/13 or exponent 21 follows from these defects.

## Task 2 · Revision record

The five-page manuscript follows Proof 31’s article template and section order. The four theorem numbers are preserved. A separate [companion note](GFD-Proof-35-Notes.pdf) gives the geometric and binary constructions used to interpret the labels.

| Revised location | Findings addressed | What readers can now verify |
|---|---|---|
| Page 1, §1 | 01, 07, 11, 17 | The opening theorem gives the return for every input. The degree bound applies to one serial route. The table recovers three grade intensities under the stated hypothesis. |
| Page 2, §2 and companion note | 02–06 | The cube, Tetrix, integer signs, mod-two support and field row order have distinct roles. Orthogonality explains the squared norm 192. Lemma 2 separates the 21-step projective cycle from the 63-step permutation. |
| Page 3, §§3–4 | 08–10, 15 | The wiring, source perturbation and transparent reference enter separately. Quadratic source corrections affect curvature. Two indistinguishable routes explain why single-step output measurements matter. |
| Page 4, §5 | 12–14, 18 | The recurrence generates the scan mask. The table enumerates all 20 ordered differences. The proof specifies the deletion condition and absolute error bound. A fourth shift detects a change that three sums can miss. The Gram determinant bound distinguishes mixing from loss. |
| Page 5, §6 | 16, 19–20 | Stationary energy, cross terms and the separated limit lead to a conditional coefficient. The two extra inputs are stated in Theorem 4. |
| Source package and README | 20 | Two test labels describe the actual finite samples. The supplementary verifier checks the new examples and mask arithmetic. |

### Verification and limits

Both Python scripts passed, with 56 original checks and 19 supplementary checks. The five-page paper and one-page note were each built twice and inspected. The LaTeX log contained no warnings or overfull boxes. The scan example using positions 6 and 7 and the alternate routing example are explicit counterexamples to converse inferences. They leave Theorems 1–4 intact under their stated hypotheses.

**Publication assessment.** The manuscript presents a mathematical construction with a conditional application to gravity. Neither the choice of routing nor the identification of the reference slope ratio with the physical coupling follows from Walsh orthogonality. Setting the geometric mean of the intensities to the fine-structure constant is an additional physical hypothesis. The computations check algebra and selected examples. They provide no experimental validation, priority search or independent peer review.

## Task 3 · Revision 2

| Location | Question | Disposition |
|---|---|---|
| Guide p. 2 | Which historical source supports the name? | Cite Kepler’s 1619 *Harmonices Mundi*, consistent with Letter 1. |
| §1 and Lemma 2 | Which claim needs the Singer ordering? | Theorem 1 works for every single cycle. Lemma 2 supplies the order used for the scan mask in Theorem 3. |
| Proposition and notes p. 2 | Does commuting with the cycle explain three-scan recovery? | A commuting diagonal is constant. The grade and residue families each admit recovery once the family is specified. |
| §3 | What selects the slope ratio? | Record the general transparent-reference ratio. The specified masks supply the inherited 17/13. Proof 34 supplies the signed exponents. Physical readings of 137 remain exploratory. |
| §5 and notes p. 2 | What does a detector measure? | A normalized mixture reports a quarter of the group sum. The sharp inverse norm for errors in sums is approximately 0.909575. |
| Notes pp. 1–2 | How do cell and frequency labels compare? | Distinguish moving a pattern from pulling it back. Both produce the same orbits. Check the classical Fano incidences without a physical interpretation. |
| Verification | Did the revision change any theorem? | Compared all four statements byte for byte against 72224d4. All match. The three Python verifiers pass 56 + 19 + 10 checks. The separate guide verifier also passes. |

The five-page proof, two-page companion and six-page guide were each built twice and visually inspected. The final logs contain no LaTeX warnings or box diagnostics. The checks are internal. The physical choice of routing, source law and electromagnetic calibration remain open.
