# Field Closure in GR

> **Visual research edition** · DOC-08 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/06-field-closure-in-gr.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![Field Closure in GR — explanatory diagram](../diagrams/01-foundations/06-field-closure-in-gr.svg)

## A correspondence, not an identification

The original page brings together five mathematical languages. The following distinctions make their relationship precise.

| Framework | Exact condition in its own setting | What is not implied |
|---|---|---|
| Metric GR | Nondegenerate metric | A tetrahedral lattice |
| Tetrad GR | Invertible local coframe | A Euclidean spatial polyhedron |
| ADM | Hamiltonian and momentum constraints | Four physical propagation ports |
| Regge calculus | Piecewise-flat simplices | A unique physical triangulation |
| Quantum tetrahedron | Closed area-normal vectors | A particular GFD action |

A shared structural count is a useful research clue, but each framework has different variables, symmetries and constraints. In particular, the four ADM constraints remove gauge-related freedom rather than identify four independent physical signals.

## Constructive bridge

Start with the local frame $e^a{}_\mu$. Define an explicit projection to face records, characterize its kernel, and verify that Lorentz-related frames give equivalent physical predictions. Then derive the discrete action and check the boundary terms. In a finite-volume realization the shared-face conormal flux must agree with opposite signs for adjacent domains. A continuum limit should preserve constraint propagation and yield the two tensor polarizations.

This approach retains the original closure intuition while making the proposed equivalence a sequence of testable maps rather than a chain of identically named counts.

## Formal proof foundations — November 2026

The tetrad equation is already treated algebraically in the two-root scheme and Gram proofs. The covariant time-leg proof identifies a nonnegative acceleration scalar and the static lapse gradient, and the quasi-static proof derives the stated SST reduction under its specified reading. These are stronger than analogies between ADM constraint counting and geometric faces; the continuum-to-native-engine identification remains distinct.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [tetrad scheme two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-scheme-two-bounded-regions/) | 39 + Lean | The tetrad equation has two determinant-root components over C; parity exchanges the roots in three spatial dimensions. |
| [gram matrix tetrad equation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/gram-matrix-tetrad-equation/) | 76 + Lean | Self Gram is root-blind; cross Gram changes sign. G=4I-J; parity flips orientation; torsion distinguishes root-sensitive connection information. |
| [sst covariant time leg](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-covariant-time-leg/) | 16 | Covariant nonnegative y from the time-leg acceleration; static lapse identity; preferred-foliation equations under the stated variation. |
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | Under the stated SST reading, quasi-static AQUAL, forward and inverse spherical equations, BTFR, TetB share and gamma=1 follow. |

## Research continuity

Related engine synthesis: **Variational action; continuum limit**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/06-field-closure-in-gr.md) · Git blob `982047b1711fddf6eb7ad6bb5f2dc5ad7954cc43`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/06-field-closure-in-gr.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

Field closure is not something added to general relativity. It is something general relativity has always required. This page shows where it already lives, in five independent formalisms, each developed by different research groups across six decades, all enforcing the same geometric condition.

### The Metric Condition

The most familiar form is the simplest. In standard general relativity, the metric tensor $g$ describes the geometry of spacetime at every point. For Einstein's field equations to have meaning, the metric must be invertible: its determinant must never vanish. This is written $\det(g) \ne 0$. (Einstein, 1915)

Without this condition, the mathematics breaks. You cannot raise or lower indices. You cannot define distances, angles, or causal structure. You cannot write down the Einstein equations themselves. Every textbook states this requirement, usually in a brief aside, and moves on. It is treated as a technicality, a condition you verify and forget.

But consider what it actually says. The determinant of the metric vanishes when the four basis directions at a point become degenerate: when one direction collapses, or two directions align, or the local frame loses a dimension. $\det(g) \ne 0$ is the demand that four independent directions remain intact at every point, at every moment, everywhere in the universe. That is field closure.

### Five Formalisms, One Condition

General relativity can be written in several equivalent mathematical languages. Each one expresses the closure condition differently, but the geometric content is the same.
**Metric GR** (Einstein, 1915). The metric tensor must be non degenerate: $\det(g) \ne 0$. Four independent directions must span the tangent space at every point.

**Tetrad gravity** (Einstein, 1928; Cartan, 1922). The metric decomposes into four basis vectors, the tetrad, as $g = \eta\,e\,e$. The closure condition becomes $\det(e) \ne 0$: four linearly independent legs must stand at every point. The tetrad is not an abstraction. It is the local frame of the equivalence principle, made explicit. Its four legs are the four directions that field closure protects.

**ADM formalism** (Arnowitt, Deser, Misner 1962). Spacetime is sliced into spatial hypersurfaces evolving in time. The field equations decompose into four constraint equations: one Hamiltonian constraint governing the temporal direction, and three momentum constraints governing the three spatial directions. 1 + 3 = 4. These four constraints are the four coupling channels through which each spatial slice maintains consistency with its neighbours. If any constraint fails, the geometry is not preserved under evolution. Closure fails.

**Regge calculus** (Regge 1961). Curved spacetime is approximated by flat simplices glued along shared faces. In three spatial dimensions, the fundamental simplex is the tetrahedron: four vertices, four faces, enclosing volume. The curvature lives at the hinges where simplices meet. Each tetrahedron is a discrete unit of closed geometry, the lattice version of the same condition that det(g) != 0 enforces in the continuum.

**Loop Quantum Gravity** (Rovelli, Vidotto 2014). At the Planck scale, geometry is quantised. The quantum of three dimensional space is the quantum tetrahedron, defined by four face normal vectors satisfying the Barbieri closure condition: the four normals must sum to zero. This is the discrete quantum version of the same requirement. Four faces. Closed boundary. No gaps.

### The Pattern

| Formalism | Closure condition | What k = 4 counts |
|---|---|---|
| Metric GR | $\det(g) \ne 0$ | 4 independent tangent directions |
| Tetrad gravity | $\det(e) \ne 0$ | 4 basis vectors (tetrad legs) |
| ADM formalism | 4 constraints satisfied | 1 temporal + 3 spatial channels |
| Regge calculus | Simplex closes | 4 faces of the tetrahedron |
| Loop Quantum Gravity | Barbieri condition | 4 face normals summing to zero |

Five formalisms. Five languages. One geometric fact: at every point in three dimensional space, four independent directions must close around a volume. The number four is not a coincidence that appears across these frameworks. It is a single requirement, field closure, expressed in five different mathematical dialects.

### What This Means for the Framework

Gravity Field Dynamics does not introduce field closure as a new postulate. It recognises that general relativity has been enforcing it all along, in every formalism, at every scale, from the continuum metric to the quantum tetrahedron. The contribution of this framework is not to add a new condition. It is to take the condition seriously: to follow it from $\det(g) \ne 0$ through to its geometric consequences, and to ask what structure the closure produces when you let the geometry speak for itself.
The answer, two interlocking tetrahedra forming the stellated octahedron, is not imposed. It is what you get when four faces close in three dimensions and stability demands two chambers rather than one. Every formalism listed above contains this structure implicitly. This framework makes it explicit.

### References

Einstein, A. (1915). Die Feldgleichungen der Gravitation. Sitzungsber. Preuss. Akad. Wiss. 844.

Einstein, A. (1928). Riemann Geometrie mit Aufrechterhaltung des Begriffes des Fernparallelismus. Sitzungsber. Preuss. Akad. Wiss. Phys. Math. Kl. 217, 224.

Cartan, E. (1922). Sur une generalisation de la notion de courbure de Riemann et les espaces a torsion. C. R. Acad. Sci. (Paris) 174, 593.
