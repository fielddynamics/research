# Why k = 4 and d = 3

> **Visual research edition** · DOC-05 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/03-why-k4-d3.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Why k = 4 and d = 3 — explanatory diagram](../diagrams/01-foundations/03-why-k4-d3.svg)

**In one paragraph.** GFD's two structural integers are $K=4$ (faces of the closing frame) and $D=3$ (spatial dimensions). Physics usually treats three dimensions as a measured fact. GFD derives the three by **two independent routes**, both machine-checked in Lean. First, four tetrad legs alike have exactly one shape only in three dimensions. Second, a simplex and its parity image fill a cube only when $2(D+1)=2^D$, whose unique positive solution is $D=3$.

## Four faces

In $d$ dimensions a nondegenerate simplex has $d+1$ vertices and $d+1$ faces, and it is the minimal enclosure: two points bound an interval, three a triangle, four a tetrahedron. Three points in space define a flat triangle with no volume. In three dimensions, then, closure needs $K=d+1=4$ faces. This is the number written $k$ or $K$ throughout the framework. It is not fitted.

## Three dimensions: route 1, the tetrad's own shape

A tetrad has four legs, and the metric treats every pair of them alike. The [forced-frame theorem](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/forced-tetrahedral-frame/) asks in which dimension $D$ such legs, drawn in space, can be realized, and how many ways:

- If $D<K-1$, there is no room, and no configuration exists.
- If $D>K-1$, there is too much room: the legs need not balance, and can, for example, be mutually perpendicular.
- Only at $D=K-1$ does a configuration exist **and** have no freedom left.

For a tetrad, $K=4$, so $D=3$. Three is the unique dimension in which four legs alike have one and only one shape, the regular tetrahedron. This route uses nothing but the tetrad. More generally, signature $(1,n)$ forces the regular $n$-simplex in $n$ dimensions.

## Three dimensions: route 2, filling the cube

The second route asks when a simplex and its mirror image use up the corners of a cube exactly. Two simplices have $2(d+1)$ corners. A cube has $2^d$:

$$2(d+1)=2^d.$$

| $d$ | 1 | 2 | **3** | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| $2(d+1)$ | 4 | 6 | **8** | 10 | 12 |
| $2^d$ | 2 | 4 | **8** | 16 | 32 |

The left side grows linearly and the right exponentially. They meet once, exactly, at $d=3$. The [Hadamard cube-frame proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) turns this arithmetic into geometry. A regular simplex on the cube's corners, bordered by a row of ones, is exactly a Hadamard matrix. Its parity image never shares a corner with it. The two fill the cube only in three dimensions, as the two parity classes $xyz=+1$ and $xyz=-1$: TetA and TetB, the stellated octahedron. There is a bonus: with four legs, the frame's three rows are exactly the three ways to split four legs into two pairs. Four is the only nontrivial case in which the frame uses every possible split.

The two routes are logically separate. The first needs only the tetrad; the second adds the cube. They agree on $D=3$ and $K=4$, and the second shows that the parity pair TetA/TetB is what fills the cube.

## Four, everywhere in gravity

The same four appears across the standard formalisms:

| Formalism | What the four counts |
|---|---|
| ADM | 4 constraints (1 energy, 3 momentum) |
| Tetrad gravity | 4 legs spanning the tangent space |
| Loop quantum gravity | 4 faces of the quantum tetrahedron |
| Regge calculus | 4 vertices of the 3-simplex |
| Linearized GR | $10-4-4=2$ polarisations: 10 metric components, minus 4 gauge conditions, minus 4 residual constraints |

The forced-frame theorem explains why the frame-level fours coincide: each is the minimal closure of three-dimensional space. Turning the shared count into an explicit map from face variables to constrained metric perturbations is the next step. That map must preserve rank, gauge invariance and the continuum dispersion. The [engine synthesis](../06-engine-synthesis/13-gravitational-wave-tensor-modes-and-continuum-limit.md) tracks it.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [forced tetrahedral frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/forced-tetrahedral-frame/) | 36 + Lean | Distinct unit legs with equal pair relations are forced to the regular tetrahedron, unique up to $O(3)$. $D=K-1$ is the only dimension with exactly one shape, so a tetrad gives $D=3$. |
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | A bordered cube simplex is exactly a Hadamard matrix (proved for every $D$). A simplex and its parity image fill the cube only at $D=3$, as the two parity classes. The Walsh matrix is parity × frame. |

## Research continuity

Related engine synthesis: **Geometric symmetry; falsification**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/03-why-k4-d3.md) · Git blob `5acd46f1a6ccad2272e66e54903a6d0d13897dfa`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/01-foundations/03-why-k4-d3.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

We live in three dimensions of space and one of time. This is so familiar that it barely registers as a fact. We reach forward, sideways, and up, three independent directions, and we move through time. Every human experience, every physical measurement, every experiment ever conducted takes place in this 3+1 dimensional arena.
But why three? Physics does not answer this question by default. General relativity works in any number of dimensions. String theory proposes ten or eleven. The equations do not care. Three spatial dimensions are treated as an observation, something we measure and accept, like the charge of the electron or the speed of light.
The previous page established that the gravitational field must close: it must form a complete enclosure at every point, with no missing directions and no open faces. Two questions follow immediately. How many faces does closure require? And is three the only number of spatial dimensions where the field topology is self consistent?
The answer to the first comes from classical geometry. The answer to the second comes from a single equation in combinatorics. Together, they lock in the two structural constants of the entire framework, and they show that three is not arbitrary. It is the unique number of spatial dimensions in which the gravitational field can close into a self consistent topology. The proof requires one equation, and the geometry that results determines everything that follows.
### The Simplex Theorem

In one dimension, two points bracket an interval. In two dimensions, three points form a triangle enclosing area. In three dimensions, four points, provided they are not all in the same plane, form a tetrahedron enclosing volume. You cannot do better. Three points in three dimensional space define a flat triangle with no interior volume. It takes four to fence off a region.

This is the simplex theorem: in $d$ spatial dimensions, the minimum number of boundary faces required to enclose a region is $d + 1$. For our three dimensional space, that gives $3 + 1 = 4$. This number is written as $k = 4$. It is not chosen. It is not fitted to data. It is the geometric minimum for enclosure in three dimensions.

The remarkable fact is that this same number appears independently across every major formalism in gravitational physics, derived by different research groups, in different decades, for different purposes.

### The Formalisms

| Formalism | What $k = 4$ represents | Source |
|---|---|---|
| ADM formalism | 4 constraint equations (1 energy + 3 momentum) | Arnowitt, Deser, Misner (1962) |
| Tetrad gravity | 4 orthonormal basis vectors spanning tangent space | Einstein (1928), Cartan, MTW |
| Loop Quantum Gravity | 4 faces of the quantum tetrahedron | Rovelli and Vidotto (2014) |
| Regge calculus | 4 vertices of the 3 simplex | Regge (1961) |
| LIGO observation | $2$ polarisations = $10 - 2k$ constraints - $k$ gauge | Abbott et al. (2017) |

Five independent lines of physics. One number. The simplex theorem explains why: four is the minimum for three dimensional enclosure, and every formalism that describes gravity in three spatial dimensions inherits this minimum.

### The Uniqueness Equation

Four faces require three spatial dimensions. But why three? Could the universe have had two spatial dimensions, or five, or eleven?
There is an equation that answers this. It asks: in how many dimensions can two simplices exactly partition the vertices of a hypercube? A simplex in $d$ dimensions has $d + 1$ vertices, so two simplices have $2(d + 1)$ vertices. A hypercube in $d$ dimensions has $2^d$ vertices. The equation is:

$$
2(d + 1) = 2^d
$$

Check it dimension by dimension. At $d = 1$: the left side gives $4$, the right side gives $2$. No match. At $d = 2$: left gives $6$, right gives $4$. No match. At $d = 3$: left gives $8$, right gives $8$. Match. At $d = 4$: left gives $10$, right gives $16$. No match. At $d = 5$: left gives $12$, right gives $32$. The gap only widens.
The left side grows linearly. The right side grows exponentially. They meet exactly once, at $d = 3$, and never again. This is not a near miss or an approximation. It is an exact integer equation with a unique positive solution.
This single equation fixes both structural constants simultaneously. $D = 3$ gives the spatial dimensions. $K = D + 1 = 4$ gives the closure constant. From these two integers, the entire framework follows: the stellated octahedron from binary vertex encoding, the coupling polynomial from face geometry, the constitutive law from capacity normalisation, the complete gravitational action from topological counting. Zero free parameters enter at any step.
### What the Equation Means

The equation $2(d + 1) = 2^d$ is asking something precise: in which dimensions does the discrete geometry of the simplex fit exactly inside the discrete geometry of the hypercube? In three dimensions, two tetrahedra have exactly eight vertices, and a cube has exactly eight vertices. The two tetrahedra partition the cube perfectly, with no vertices left over and none missing. This is the binary parity partition: the eight cube vertices split into two groups of four by counting active bits (odd popcount versus even popcount), and each group forms a regular tetrahedron. The two tetrahedra interlock to form the stellated octahedron.

In any other number of dimensions, the partition fails. There are too few cube vertices or too many simplex vertices. The geometry does not close. Only in three dimensions does everything fit, and the structure that results, the stellated octahedron, is the subject of the next page.
