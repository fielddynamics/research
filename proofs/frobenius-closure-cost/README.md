# Proof 36 · The Geometry of Field Closure

[![Lean CI](https://github.com/fielddynamics/research/actions/workflows/lean-frobenius-closure-cost.yml/badge.svg)](https://github.com/fielddynamics/research/actions/workflows/lean-frobenius-closure-cost.yml) · [Lean source](lean/FrobeniusClosureCost.lean) · [Formal scope and audit](LEAN_AUDIT.md)

[Illustrated proof](GFD-Proof-36.pdf) · [LaTeX source](proof.tex) · [Figure plates](figures.pdf) · [Exact checks](verify_closure.js) · [Results](verification.txt)

**Research draft · Field Dynamics Research**

How can one structure with 28 parts give a contribution as small as $1/28$? Imagine sharing a single twist among 28 identical torsion springs. The twist at each spring falls by a factor of 28. The energy at each falls by a factor of $28^2$. Adding the 28 energies leaves $1/28$ of the energy of twisting one spring through the same angle.

## What is established

**[T]** Two tetrahedra have eight original vertices, twelve original edges and eight original faces. For a unit turn distributed among those 28 labels, with independent and equally weighted quadratic costs,

$$
\sum_e q_e^2 = \frac{1}{28} + \sum_e (q_e-1/28)^2.
$$

Seven group totals and 21 Hadamard comparisons separate the excess into variation between groups and variation within groups. The field reflection $x\mapsto x^8$ organises the 63 nonzero field labels into seven fixed elements and 28 pairs. Each group shares a field norm with three projective directions of [Proof 35](../hadamard-gravity/). A particular choice of routing reproduces the projective permutation on the comparisons. The routing and chamber inversion together force equal weights if both preserve the independent quadratic cost.

**[D]** The energy result depends on the reference. Spreading a twist along 28 equivalent lengths of material costs one twenty-eighth as much as confining it to one of those lengths. Dividing a fixed length into 28 pieces on paper leaves its physical stiffness unchanged.

## How to read the count

- The [coupling polynomial](../../docs/02-gravitation/01-coupling-polynomial-structural-states-derivation.md) keeps one closure entry and sixteen ordered pairings in the neutral reading. The four directed terms cancel in the chamber average, giving 17.
- The [fine-structure proposal](../../docs/03-fundamental-constants/01-fine-structure-constant-alpha.md) counts one shared Field Origin and eight independent local records of size 17. Independence is a separate premise. Eight copies of the same record would give just 18 independent entries including the origin.
- The [28 parts](../../docs/01-foundations/09-twenty-eight-geometric-elements.md) count the original geometric elements of both tetrahedra. They are distinct from the interaction entries.

## What it does not establish

**[E]** The construction supplies neither field dynamics selecting the routing nor a derivation of 28 independent, equally stiff phase responses. A full turn produces a unit phase factor. Identifying its normalised minimum cost with an additive term in the inverse electromagnetic coupling needs a physical law. Proof 35 retains its independent calibration premise.

**[O]** The proposed $137+1/28$ is about 2.08 parts per million below the [2022 CODATA inverse fine-structure constant](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv). Relative to the fractional remainder above 137, the shortfall is about 0.79%.

## Reproduce

Run `lake build` inside `lean/` with the pinned Lean 4.36.0 toolchain. GitHub Actions runs the build and checks the axiom reports on changes to that package or workflow.

From this folder, run the verifier with Node.js 18 or later. It has no package dependencies. The linear identities are checked on all basis inputs and the quadratic identities on all 784 ordered basis pairs. Arithmetic uses integers after clearing denominators.

```sh
node verify_closure.js
```

To typeset the editable text, keep the four-page vector artwork file beside the source and use pdfLaTeX twice. Build in a separate directory to preserve the supplied reading edition.

```sh
mkdir -p build
pdflatex -halt-on-error -output-directory=build -jobname=GFD-Proof-36 proof.tex
pdflatex -halt-on-error -output-directory=build -jobname=GFD-Proof-36 proof.tex
```

The supplied PDF was laid out directly from the illustrated draft. The LaTeX edition uses the same text and artwork with independent typesetting. The verifier checks the mathematics. It does not compile the document.
