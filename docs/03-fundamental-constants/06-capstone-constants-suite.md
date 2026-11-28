# Capstone Constants Suite

> **Visual research edition** · DOC-25 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/06-capstone-constants-suite.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![Capstone Constants Suite — explanatory diagram](../diagrams/03-fundamental-constants/06-capstone-constants-suite.svg)

## A dependency-aware summary

The original capstone presents a single geometric framework for several physical constants. To make the comparisons reusable, classify what is exact, what follows from adopted equations and what must be independently derived.

| Quantity | Relationship | Evidence status |
|---|---|---|
| $D,K$ | $2(D+1)=2^D$, $K=D+1$ | [T] conditional on address premise |
| $13,17,21$ | $1+sK+K^2$ | [T] arithmetic |
| $\mu$ | $x/(1+x)$ | [D] chosen response; observable comparison |
| $\alpha^{-1}$ | $137+1/28$ | [E/O] numerical candidate |
| $G$ | $(17/13)\alpha^{21}\hbar c/m_e^2$ | [D/E] source and stiffness selection open |
| $m_e,r_e$ | two closure/EM equations | [D] scale inputs required |
| $a_0,H$ | electron and horizon relationships | [D/E] independent inputs matter |
| spin | candidate aperture correspondence | [E] spinor dynamics open |

## How to avoid accidental circularity

Record which physical constants are measured inputs in each calculation. Do not compare a value reconstructed from itself as an independent measurement. Use the historical residuals as regression targets, with uncertainty and unit metadata. A no-per-galaxy-fit prediction is not equivalent to a parameter-free derivation of every physical constant.

The modern research program can now target the missing edges in the dependency graph: native interface dynamics, collective source selection, dimensional stiffness, causal time and physical tensor modes. The capstone should be a living research index, not a claim that every open mechanism is settled.

## Formal proof foundations — November 2026

The capstone should distinguish four levels: proved finite geometry, proved conditional constitutive/action theorems, conditional operator normalization, and numerical comparisons. Proof 26 gives the exact determinant construction with specified premises; it is not just an exponent coincidence. The collective proof adds a new vector settlement mechanism but inherits a0 and G. This keeps the contributions visible without claiming independent normalization where inputs are shared.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [forced tetrahedral frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/forced-tetrahedral-frame/) | 36 + Lean | Equal-length distinct spatial legs with equal pair relations force the regular tetrahedral Gram, unique up to O(3); closure follows. |
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | The bordered sign simplex is Hadamard; closure and isotropy follow. A simplex and its parity partner exhaust the cube only in D=3; W8 factors into parity and frame. |
| [constitutive law exchange symmetry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-exchange-symmetry/) | 36 + Lean | Endpoint, exchange closure and degree-one coupling uniquely force mu=x/(1+x), including reciprocal inversion; premise counterexamples are supplied. |
| [aqual energy functional](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/aqual-energy-functional/) | 32 + Lean | Unique normalized F(y), Newtonian/deep expansions, C2 strictly convex gradient energy, ellipticity away from zero gradient and Dirichlet uniqueness. |
| [g null rotation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/g-null-rotation/) | 41 | Sierpinski tensor blocks factor the Walsh read through a null rotation and boost; K=abs(Tr A)^2=4; graded diagonal count is 21. |
| [recursive field closure response](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-field-closure-response/) | 532 + Lean | Proof 26 Rev 4: sufficient reads, exact susceptibility, reversible three-sweep Walsh, Sierpinski factorization, invariant grades 1/4/16, inventory conservation; conditional collective determinant normalization. |
| [collective tetrad settlement](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) | 90 | Independent-face obstruction, normalized permutation-invariant quadratic capacity, shared-vacancy vector equilibrium, AQUAL elimination, rank-3 cross-face susceptibility, lossless completed registration. |

## Research continuity

Related engine synthesis: **Coupling hierarchy; falsification; action**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/06-capstone-constants-suite.md) · Git blob `2ad9984626d0a03675c88fa28597580ff28f441d`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/06-capstone-constants-suite.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### One Equation, One Geometry, Zero Free Parameters

Everything in this framework begins with a single equation:

**2(D + 1) = 2^D**

This equation has one positive integer solution: D = 3. From it, two structural constants follow: K = D + 1 = 4 (faces per tetrahedron) and D = 3 (spatial dimensions). Binary encoding of K vertices in D dimensions produces the stellated octahedron, two interlocking tetrahedra coupled at the Field Origin. The coupling polynomial f(K, s) = 1 + sK + K^2 encodes depth of field coupling. The three structural states give 21, 17, and 13. Everything below is a reading of this geometry.

No parameter in this table is fitted to data. The only empirical inputs are three measured quantities needed to set units: hbar (the quantum of action), c (the speed of light), and one mass scale m_e (which the topology itself recovers to 0.1%). Every pure number, every integer, every ratio, every exponent, is derived from K = 4 and D = 3.

### The Constants

| Quantity | GFD Prediction | Measured Value | Agreement | How It's Derived |
|---|---|---|---|---|
| **Gravitational constant G** | 6.666 x 10^-11 (tree) | 6.674 x 10^-11 m^3/(kg s^2) | 0.12% tree, 0.001% one loop | (17/13) x alpha^21 x hbar c / m_e^2 |
| **Fine structure constant 1/alpha** | 137.0357 | 137.0360 | 0.00021% | Breadth $1 + 8 \times 17$ plus one geometric cycle $1/28$ |
| **Electron mass m_e** | 9.11 x 10^-31 kg | 9.109 x 10^-31 kg | 0.1% | Closure topology: two equations, two unknowns |
| **Hubble constant H0** | 70.21 km/s/Mpc | 70.0 +/- 12.0 (GW170817) | 0.3% | 2pi a0 / (c sqrt(K/pi)) |
| **Electron spin** | hbar/2 | hbar/2 | Exact | (2/8) x 2hbar (temporal face fraction) |
| **Characteristic scale a0** | 1.2 x 10^-10 m/s^2 | 1.2 x 10^-10 m/s^2 | < 1% | K^2 x Gm_e/r_e^2 = 16 x g_e |
| **Constitutive law mu(x)** | x/(x+1) | Best fit SPARC data | < 5% residuals | Unique solution: lossless, local, single channel closure |
| **Classical electron radius r_e** | 2.82 fm | 2.818 fm | 0.1% | Three independent routes converge |

### The Fundamental Equations

| Equation | Standard Form | From Topology | Origin |
|---|---|---|---|
| **Inverse square law** | F proportional to 1/r^2 | Field spreading in D = 3: area = 4pi r^2 = Kpi r^2 | Dimensionality |
| **Mass energy equivalence** | E = mc^2 | E = m x c_TetA x c_TetB | Bimetric closure speeds |
| **Force hierarchy** | G_gravity/G_EM approx 10^-43 | alpha^20 approx 10^-43 (gravity traverses 21 levels, EM traverses 1) | Coupling depth difference |
| **Poisson equation** | del^2 Phi = 4pi G rho | del^2 Phi = Kpi x (17/13) x G_bare x rho | Topological integers, scale invariant |
| **3+1 decomposition** | 3 space + 1 time | 6 spatial faces + 2 temporal faces per stellated octahedron | Face structure geometry |
| **Spin 1/2** | S = hbar/2 | Temporal fraction (2/8) x total angular momentum (2hbar) | Vortex aperture at Field Origin |

### The Structural Numbers

Every integer that appears in the framework traces to K = 4 and D = 3:

| Number | What it is | Where it appears |
|---|---|---|
| 1 | Field Origin (existence condition) | In 17 = 16+1, in 13 = 12+1, in f(K) |
| 4 | Faces per tetrahedron (K = D+1) | Simplex theorem, face channels, deflection angle |
| 8 | Binary state space (2^D) | Parity partition vertices, total faces, tetrad legs |
| 12 | Edges of stellated octahedron | Lorentz generators, 2 x C(4,2) |
| 13 | Spatial structure (KD + 1) | Denominator of G prefactor |
| 16 | Bimetric coupling channels (K^2) | Frame transition matrix, Einstein Hilbert action |
| 17 | Coupling depth at Field Origin (K^2 + 1) | Numerator of G prefactor, f(K,0) at each evaluation site |
| 21 | Full coupling depth (1 + K + K^2) | Exponent in G, geometric series on simplex |
| 28 | Total geometric elements (V+E+F) | K(K+D), fine structure fraction 1/28 |
| 137 | Coupling breadth (distributed states) | 1 + 8 x 17 = 1 + 2K(K^2+1), integer part of 1/alpha |

### What No Other Framework Does

The Standard Model of particle physics has 25+ free parameters. LCDM cosmology adds 6 more. String theory has a landscape of 10^500 possible vacua. Loop quantum gravity has the Immirzi parameter. In every case, fundamental constants are inputs, numbers measured from experiment and inserted by hand.

Gravitational Field Dynamics derives them. From one equation (2(D+1) = 2^D), through one geometry (the stellated octahedron), with one polynomial (f(K,s) = 1 + sK + K^2), the framework produces gravitational constant, fine structure constant, electron mass, Hubble constant, constitutive law, spin 1/2, and the 3+1 decomposition of spacetime, all to precisions ranging from exact to 0.00021%, with zero adjusted parameters.

The pattern across these results is not that individual predictions happen to agree with measurement. It is that a single topology, read from different directions, produces the correct answer every time. Depth gives G. Breadth gives alpha. The closure system gives m_e and H0. Face structure gives spin. Face normalization gives Poisson equation. These are not separate explanations for separate phenomena. They are aspects of one geometry, the geometry that field closure in three spatial dimensions requires.

Either this is a coincidence of extraordinary improbability, or fundamental constants of physics are structural consequences of living in three dimensions.
