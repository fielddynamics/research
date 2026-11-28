# Capstone Constants Suite

> **Visual research edition** · DOC-25 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/06-capstone-constants-suite.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Capstone Constants Suite — explanatory diagram](../diagrams/03-fundamental-constants/06-capstone-constants-suite.svg)

**In one paragraph.** One geometry, read in different directions, gives a set of constants:

- **depth** gives $G$;
- **breadth** gives $\alpha$;
- **closure saturation** gives $m_e$;
- **the horizon** gives $H_0$;
- **the closed frame** gives the spinor sign.

The table below collects the results with the grade each one has earned: what is a theorem, what is derived under stated premises, and what is an exploratory match. Read this way the suite is stronger, not weaker. The geometric foundation and the constitutive law are machine-checked theorems, and the numerical matches are tight.

## The results

| Quantity | GFD | Measured | Agreement | Relation | Grade |
|---|---|---|---|---|---|
| $D$, $K$ | 3, 4 | 3 spatial dimensions | exact | forced frame ($D=K-1$) and $2(D+1)=2^D$ | **[T+L]**, two independent routes |
| Structural states | 21, 17, 13 | — | exact | $f(K,s)=1+sK+K^2$, the graded character of a null rotation | **[T]** |
| Constitutive law | $x/(1+x)$ | SPARC RAR, 0.181 dex, 164 galaxies, nothing fitted per galaxy | matches the best empirical fit | forced by endpoint, exchange and degree one | **[T+L]** law; **[D/O]** RAR |
| $G$ | $6.666\times10^{-11}$ tree; $6.6742\times10^{-11}$ one-loop | $6.67430(15)\times10^{-11}$ | 0.12%; **12 ppm**, inside $G$'s 22 ppm; unique among 1,953 alternatives | $\tfrac{17}{13}\alpha^{21}\tfrac{\hbar c}{m_e^2}(1+\tfrac{\alpha}{2\pi})$ | **[D]**; Proof 26 gives a conditional mechanism |
| $m_e$ | $9.11\times10^{-31}$ kg | $9.109\times10^{-31}$ kg | 0.1% | $a_0=K^2Gm_e/r_e^2$ with $r_e=\alpha\hbar/(m_ec)$ | **[D]** |
| $r_e$ | 2.82 fm | 2.818 fm | 0.1–0.2%, by three routes; specific to the electron | EM stability, gravitational topology, closure | **[D]** |
| $1/\alpha$ | $137.0357$ | $137.035999$ | 2 ppm | $1+8\times17+1/28$ | **[E]** |
| $H_0$ | 70.21 (70.29 one-loop) km/s/Mpc | Planck 67.4; SH0ES 73.04; siren $70^{+12}_{-8}$ | between them; ±6.2% band | $2\pi a_0/(c\sqrt{K/\pi})$ | **[E]** |
| TF evolution | $[H(z)/H_0]^{0.17}$ | nine IFU points to $z=3$ | all within band | $v^4=GMa_0(z)$ | **[D/O]** |
| Spin | spinor sign $-1$; $\hbar/2$ | $\hbar/2$ | exact | closed-frame holonomy; half of a two-chamber cycle | **[T]** sign; **[D]** magnitude reading |
| Force hierarchy | $\tfrac{17}{13}\alpha^{20}$ | $\sim10^{-43}$ | follows from $G$ | 21 levels against 1 | as $G$ |

Grades follow the root README: [T] theorem, [L] Lean, [D] derived under stated premises, [O] observational, [E] exploratory.

## The structural numbers

| Number | What it is | Where it appears |
|---:|---|---|
| 1 | the Field Origin / existence condition | in 17 = 16 + 1 and 13 = 12 + 1 |
| 4 | $K$, faces per tetrahedron | simplex, face channels, $4\pi=K\pi$ |
| 8 | $2^D$, binary states | parity classes, chamber faces, $1/\alpha$ sites |
| 12 | edges of the two chambers | $13=KD+1$ |
| 13 | $f(K,-1)$, TetB | denominator of 17/13 |
| 16 | $K^2$ | frame transition matrix, $a_0/(Gm_e/r_e^2)$ |
| 17 | $f(K,0)$, Field Origin | numerator of 17/13; $1/\alpha$ depth per site |
| 21 | $f(K,+1)$, TetA | exponent of $\alpha$ in $G$; invariant directions of the read |
| 24 / 40 | torsion / torsion-free connection components | the 24 carry the root; GR on the 40 is the TetA partition |
| 28 | $V+E+F=K(K+D)$ | $1/28$ in $1/\alpha$ |
| 64 | $K^3$ | Triforce addresses, connection components |
| 137 | $1+2K(K^2+1)$ | integer part of $1/\alpha$ |

## Inputs and circularity

The galactic results use one empirical scale, $a_0$. Constants with dimensions need dimensional anchors: $\hbar$, $c$, and one mass or acceleration scale. GFD derives the dimensionless ratios. For each comparison, record which constants are measured inputs:

- **$m_e$** uses $a_0$ (galactic), $\alpha$, $\hbar$, $G$ (measured) and $c$.
- **$G$** uses $\alpha$, $\hbar$, $c$ and $m_e$ (measured).
- **$H_0$** uses $a_0$ (galactic) and $c$.

Never compare a value reconstructed from itself. "No per-galaxy fit" is a statement about the galactic test, and it is exactly true. It does not claim that every dimensional constant is derived.

## What is still open

Each open item is an edge in the dependency graph, and each is named in its proof package:

- the native source vertex and per-direction gain behind $\alpha^{21}$ (Proof 26);
- an electromagnetic action that returns $1/28$;
- a derivation of the horizon correction $\sqrt{K/\pi}$;
- the spin generator on a vortex-state space;
- the tensor spectrum and a CMB calculation from the SST.

The capstone is a living index of what one geometry already yields and where the next derivations go.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [forced tetrahedral frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/forced-tetrahedral-frame/) | 36 + Lean | The tetrad's legs are forced to the regular tetrahedron; $D=K-1=3$ is the only dimension with one shape. |
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | The cube simplex is Hadamard. Simplex plus parity image fill the cube only at $D=3$. |
| [constitutive law exchange symmetry](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-exchange-symmetry/) | 36 + Lean | $\mu=x/(1+x)$ uniquely, with each premise necessary. |
| [aqual energy functional](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/aqual-energy-functional/) | 32 + Lean | The unique $F(y)$, strictly convex, with a well-posed field equation. |
| [g null rotation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/g-null-rotation/) | 41 | 21/17/13 as the graded character of a null rotation. |
| [chiral holonomy closed frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/chiral-holonomy-closed-frame/) | 32 | The spinor sign $-1$ from closed-frame transport; exact chiral angles. |
| [recursive field closure response](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-field-closure-response/) | 532 + Lean | The read, the 21 invariant directions, the inherited 17/13, and the conditional collective response with $G$'s form. |
| [collective tetrad settlement](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) | 90 | The four-face settlement mechanism behind $\mu$ and AQUAL, inheriting $a_0$ and $G$. |

## Research continuity

Related engine synthesis: **Coupling hierarchy; falsification; action**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/06-capstone-constants-suite.md) · Git blob `2ad9984626d0a03675c88fa28597580ff28f441d`.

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
