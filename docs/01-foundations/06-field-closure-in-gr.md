# Field Closure in GR

> **Visual research edition** · DOC-08 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/06-field-closure-in-gr.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Field Closure in GR — explanatory diagram](../diagrams/01-foundations/06-field-closure-in-gr.svg)

**In one paragraph.** Field closure is not added to general relativity. GR has always required it: $\det g\neq0$, four independent directions at every point. Five formalisms state the requirement in their own languages. GFD follows it to its consequences, and the proofs carry it into general relativity's own equations. The tetrad equation has two roots that the metric cannot distinguish. The 40 torsion-free connection components are root-blind, so GR, built on them, describes the TetA partition. The covariant time-leg proof places GFD's action inside a known relativistic framework, Blanchet–Marsat preferred-foliation gravity, with an exactly GR cosmological background.

## One condition in five languages

| Formalism | Closure condition | What the four counts | What it does not by itself imply |
|---|---|---|---|
| Metric GR (Einstein 1915) | $\det g\neq0$ | 4 independent tangent directions | a tetrahedral lattice |
| Tetrad gravity (Einstein 1928; Cartan 1922) | $\det e\neq0$ | 4 frame legs | a spatial polyhedron (supplied by the forced-frame theorem) |
| ADM (1962) | 1 Hamiltonian + 3 momentum constraints | 1 temporal + 3 spatial | four physical propagating signals (the constraints remove gauge freedom) |
| Regge calculus (1961) | flat simplices glued on shared faces | 4 faces of the 3-simplex | a unique physical triangulation |
| Loop quantum gravity (Rovelli–Vidotto 2014) | Barbieri closure: four face normals sum to zero | 4 faces of the quantum tetrahedron | a particular GFD action |

Each language has its own variables, symmetries and constraints. The common four reflects one geometric fact: three-dimensional space closes minimally with four faces. Where the original page read a single closure condition into all five, the proofs below make the connection explicit at the level of the tetrad and the action.

## What the proofs add inside GR

**The two roots.** $g=e^T\eta e$ gives $\det g=\det\eta\,(\det e)^2$. The closure condition $\det e\neq0$ therefore has two solution components, $\det e>0$ and $\det e<0$, exchanged by spatial parity. GR keeps one by restricting to $SO^+(1,3)$, and the metric cannot detect the choice. ([tetrad scheme](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-scheme-two-bounded-regions/))

**What GR's connection can see.** The connection has $4^3=64$ components: 40 symmetric and 24 antisymmetric (torsion). The [Gram-matrix proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/gram-matrix-tetrad-equation/) shows that the torsion-free condition projects 64 onto 40. For a metric connection, the 24 discarded components are **the only place a connection can tell the roots apart**. The torsion carries the root as the frame does, while the torsion-free part has nothing at first order to carry it. General relativity, built on the 40, is the TetA partition. This is Letter 2's result.

**Where GFD's action sits.** The [covariant time-leg proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-covariant-time-leg/) defines the SST's variable covariantly from the acceleration of the tetrad's time leg:

$$y=\frac{c^4a_\mu a^\mu}{a_0^2},\qquad a^\mu=u^\nu\nabla_\nu u^\mu .$$

Then $y\ge0$ always, so no timelike branch is needed. In a static metric $c^2a_i=\partial_i\Phi$ exactly, so $\Phi$ is the metric's lapse potential, not an extra field. The SST as written has the field equations of Blanchet–Marsat's preferred-foliation theory with $f=a_0^2(F-y)$, which gives $\mu=x/(1+x)$ exactly, $\Psi=\Phi$ ($\gamma=1$), and the 00-equation $\nabla^2\Phi=4\pi G(\rho+\rho_{\rm ph})$, with the TetB share appearing as phantom density. The FLRW time leg is geodesic, so the cosmological background is exactly GR. The [quasi-static proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) derives the weak-field consequences: the AQUAL field equation, the spherical relation and its decoder, $v^4=GMa_0$, the TetB share $\mu a_0<a_0$, and lensing mass equal to dynamical mass.

## The constructive bridge still to build

The remaining step is the discrete-to-continuum identification. The plan:

1. Map the local frame $e^a{}_\mu$ to face records.
2. Characterize the map's kernel.
3. Show that Lorentz-related frames give equivalent predictions.
4. Derive the discrete action with its boundary terms. Adjacent domains must agree on shared-face flux with opposite signs.
5. Show that the continuum limit preserves constraint propagation and yields the two tensor polarisations.

The [engine synthesis](../06-engine-synthesis/10-variational-action-boundary-flux-and-recursive-gluing.md) tracks this programme.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [tetrad scheme two bounded regions](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/tetrad-scheme-two-bounded-regions/) | 39 + Lean | The tetrad equation has exactly two root components, exchanged by spatial parity. The metric is blind to the choice; keeping one root is a convention. |
| [gram matrix tetrad equation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/gram-matrix-tetrad-equation/) | 76 + Lean | Self Gram is root-blind and cross Gram reverses sign. $M^TM=4I-J$. The torsion-free projection is 64 → 40, and the discarded 24 torsion components are the only metric-connection carrier of the root. |
| [sst covariant time leg](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-covariant-time-leg/) | 16 | Covariant $y\ge0$ from the time-leg acceleration. $\Phi$ is the lapse. The SST equals Blanchet–Marsat with $f=a_0^2(F-y)$, giving $\mu$ exactly, $\Psi=\Phi$, phantom density, and a GR background. |
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | Quasi-static AQUAL, the forward and inverse spherical equations, the BTFR, the TetB share, the phantom density, well-posedness, and $\gamma=1$. |

## Research continuity

Related engine synthesis: **Variational action; continuum limit**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/06-field-closure-in-gr.md) · Git blob `982047b1711fddf6eb7ad6bb5f2dc5ad7954cc43`.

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
