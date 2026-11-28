# G from Topology

> **Visual research edition** · DOC-17 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/04-g-from-topology.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![G from Topology — explanatory diagram](../diagrams/02-gravitation/04-g-from-topology.svg)

**In one paragraph.** Newton's constant has been measured since Cavendish and never calculated. GFD writes it from the integers of the coupling polynomial:

$$G=\frac{17}{13}\,\alpha^{21}\,\frac{\hbar c}{m_e^2}\left(1+\frac{\alpha}{2\pi}\right).$$

At tree level this is within 0.12% of the measured value. With the one-loop factor it is within **12 ppm, inside the 22 ppm uncertainty of $G$ itself**. Among **1,953 alternatives** of the same form it is the only one that lands in either window. The integers are exact mathematics. Proof 26 shows how a closure read produces exactly this shape. The step from shape to value rests on two stated premises.

## Three factors

| Factor | Value | Origin |
|---|---|---|
| Prefactor | $17/13=f(4,0)/f(4,-1)=(K^2+1)/(KD+1)$ | Field Origin capacity over TetB structure. Letter 2: the parity-odd $K$ term is absent from the Christoffel sector, so 17 is the parity-even core the metric couples through |
| Attenuation | $\alpha^{21}$, $21=f(4,+1)=1+4+16$ | one factor of $\alpha$ per coupling level, over the full depth |
| Scale | $\hbar c/m_e^2$ | the dimensional anchor, in $\mathrm{m^3\,kg^{-1}\,s^{-2}}$ |

Written with the 3 + 1 structure visible:

$$G=\frac{(3+1)^2+1}{3(3+1)+1}\;\alpha^{1+(3+1)+(3+1)^2}\;\frac{\hbar c}{m_e^2}.$$

## How tight it is

| Test | Result |
|---|---|
| Tree level | $6.666\times10^{-11}$ against $6.6743\times10^{-11}$: 0.12% |
| With $1+\alpha/2\pi$ | 12 ppm, inside $G$'s 22 ppm measurement uncertainty |
| Neighbouring exponents | 20 gives 137× too large; 22 gives 137× too small |
| Exponent from measured $G$ | $n=\log[(13/17)\,Gm_e^2/\hbar c]/\log\alpha\approx21.0$ |
| Look-elsewhere | among 1,953 forms $(p/q)\alpha^n$ with $p,q\le21$ and $n=18$–24, only $17/13\cdot\alpha^{21}$ lands within 0.12%, and only it lands within 22 ppm with the loop factor ([`look_elsewhere_G.py`](../../research/g_from_topology/look_elsewhere_G.py)) |

The exponent is catastrophically sensitive. Each unit costs a factor of 137, so 21 is not one of many workable values. The tree-level residual, 0.12%, matches the Schwinger factor $\alpha/2\pi=0.116\%$. Including it closes the gap by two orders of magnitude with no new parameter. Identifying the residual as a one-loop correction is an interpretation. A gravitational radiative correction still has to be derived from the actual interaction.

## What the proofs establish about the mechanism

[Proof 26](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-field-closure-response/) starts from the formula as its target and asks how a closing field could produce it.

1. **A read is necessary.** If settlement depends on the environment, a blind closure is impossible.
2. **The read is three sweeps.** On the 64 Triforce addresses, the complete reversible read is the Walsh–Hadamard transform, factored into three commuting four-way stages, one per level of the Sierpiński subdivision.
3. **Symmetry leaves 21 directions.** The tetrad's order-three rotation turns the four labels into $\mathbb F_4$. What survives is exactly **21 independent contrasts in grades 1, 4 and 16**, the 21 points of the projective plane over $\mathbb F_4$. This is the same 21 as in $G$'s exponent.
4. **Finished blocks keep their mass.** A completed block contributes nothing to the contrasts and everything to the common record. A parent can therefore hold a closed child as one pointer.
5. **The response has G's shape.** If all 21 directions register together, as one volume, the collective response is $(17/13)\,|t|^{42}$. The ratio $17/13$ is inherited directly from the polynomial. With $|t|^2=\alpha$ per direction, this is the tree-level formula.

The [null-rotation proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/g-null-rotation/) shows what G's graded operator is. Its blocks are Sierpiński matrices, the 4-block is a null rotation, and the traces 21, 17, 13 are that null rotation's graded character. G reads the diagonal; counting the filled cells instead misses by $10^{-150}$.

## What remains a premise

| Step | Status |
|---|---|
| The integers 21, 17, 13 and $\det(\alpha^I)=\alpha^{\mathrm{Tr}\,I}$ | exact |
| The value of $G$ at tree level and one loop | matches measurement |
| Uniqueness among 1,953 alternatives | computed |
| 21 as the read's invariant directions; the 17/13 inheritance | theorem (Proof 26, Lean) |
| One factor of $\alpha$ per coupling level | premise (the frame is built from null directions, so its coupling is photonic) |
| The combination rule: 21 as exponent, 17/13 as ratio, read as a determinant | proposed; Proof 26 makes it conditional on three stated premises: the determinant source read, the per-direction gain, and the source vertex |

Two further points constrain any future derivation. The native H36 Hamiltonian gives a conservative dimensionless response but does not by itself choose the source, the gain or the absolute scale. An ideal unitary junction cannot attenuate without an explicitly specified complementary channel. A regression test should log the input constants and their versions, the tree value, the correction and the residual separately. Inverting measured $G$ for an exponent is a sensitivity check, not a prediction.

The same exponent gives the force hierarchy in one line. Electromagnetism couples through one level and gravity through 21, so their ratio is $\alpha^{20}\approx10^{-43}$. See [the force hierarchy](../03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.md).

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [g null rotation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/g-null-rotation/) | 41 | G's blocks are Sierpiński matrices and the 4-block is a null rotation. The traces 21/17/13 are its graded character with $\chi=K=4$. G reads the diagonal. The Walsh read factors through the null rotation. |
| [recursive triforce closure](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-triforce-closure/) | 214 + Lean | Proof 23: 64 paired addresses, the 40/24 pointing parity with structural traces 21/17/13, and the $A_4$-equivariant graded connection map. |
| [recursive field closure response](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-field-closure-response/) | 532 + Lean | Proof 26 Rev 4: the necessity of a read, the three-sweep Walsh read, 21 invariant contrasts in grades 1/4/16, inventory conservation, the inherited 17/13, the conditional $(17/13)\lvert t\rvert ^{42}$, and the exact fixed-geometry vortex susceptibility. 36 Lean theorems. |

## Research continuity

Related engine synthesis: **Coupling hierarchy; H36 resonance**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/04-g-from-topology.md) · Git blob `d32ce1c27cccfe64fced64f589b4f1e70f4a3c3b`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/04-g-from-topology.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### From Polynomial to Prediction

The previous page derived the coupling polynomial

$$
f(K, s) = 1 + sK + K^2
$$

and evaluated it in the three structural regions of the stellated octahedron: 21 in TetA, 17 at the Field Origin, and 13 in TetB. You now hold three integers. This page turns them into the gravitational constant.
Newton gravitational constant

$$
G = 6.674 \times 10^{-11}\ \mathrm{m^3\ kg^{-1}\ s^{-2}}
$$

has been measured with increasing precision since Cavendish torsion balance experiment in 1798. For over two centuries, no theory has calculated its value from first principles. It has always been an empirical input, a number you measure, not a number you derive. The coupling polynomial changes this. Every piece of $G$ has a structural name in the stellated octahedron, and nothing is free.
### The Three Ingredients

The equation for $G$ has three factors, each with a clear topological origin.
**The prefactor: 17/13.** This is the ratio of coupling capacity to spatial structure, the polynomial evaluated at the Field Origin divided by the polynomial evaluated in TetB. At the Field Origin ($s = 0$), the 16 components of the frame transition matrix plus 1 existence condition give 17, this is how many independent ways the two chambers can couple at the point where they meet. In TetB ($s = -1$), the $K \times D = 12$ directed spatial coupling components plus 1 for nondegeneracy give 13, this is the spatial scaffold that supports the coupling. The ratio 17/13 measures the overhead, how much coupling capacity exists relative to the spatial structure that carries it.
**The exponent: $\alpha^{21}$.** The gravitational field couples through 21 levels, the full polynomial $f(K, +1) = 1 + 4 + 16 = 21$. At each level, coupling attenuates by fine structure constant $\alpha \approx 1/137$, which is the topology own scale ratio (derived on the Fine Structure Constant page). Twenty one levels of attenuation gives $\alpha^{21}$. This is why gravity is so weak: not because of some mysterious suppression mechanism, but because the field must traverse every coupling level of the stellated octahedron to complete interaction. Each level costs a factor of $\alpha$. Twenty one levels cost $\alpha^{21} \approx 10^{-45}$.
**The scale: $\hbar c / m_e^2$.** The topology determines every pure number, the integers 17, 13, and 21, and the ratio $1/137$. But pure numbers carry no units. To express $G$ in physical units, $\mathrm{m^3\ kg^{-1}\ s^{-2}}$, you need a dimensional anchor. The natural scale of the stellated octahedron is set by the electron, the particle whose mass and radius are determined by closure topology (as shown on the Electron Mass page). The combination $\hbar c / m_e^2$ has the correct dimensions and provides the bridge from topology to measurement.
### The Equation

Combining the three ingredients:

$$
G = \left(\frac{17}{13}\right)\alpha^{21}\frac{\hbar c}{m_e^2}
$$

Written with the (3+1) structure visible in every component:

$$
G = \frac{(3+1)^2 + 1}{3(3+1) + 1} \times \alpha^{1 + (3+1) + (3+1)^2} \times \frac{\hbar c}{m_e^2}$$

Predicted: $6.666 \times 10^{-11}\ \mathrm{m^3\ kg^{-1}\ s^{-2}}$  
Measured: $6.674 \times 10^{-11}\ \mathrm{m^3\ kg^{-1}\ s^{-2}}$  
Agreement: 0.12% at tree level.

Every number in this equation traces to the stellated octahedron. The 17 is the Hamiltonian interaction space dimension. The 13 is the spatial structure of the inverted sector. The 21 is the geometric series on the simplex boundary. The "1" that appears four times, in 17 = 16 + 1, in 13 = 12 + 1, in the exponent leading term, and implicitly in $\alpha$ derivation, is the Field Origin, the single point where both chambers meet and where time equals zero.
### The Exponent Is Catastrophically Sensitive

The agreement at 21 is not one of many workable values. It is the only value in the vicinity that produces a physically reasonable gravitational constant. Each unit change in the exponent multiplies or divides the prediction by $1/\alpha \approx 137$:

| Exponent | Predicted G | Status |
|---|---|---|
| 20 | $9.1 \times 10^{-9}$ | 137x too large |
| **21** | **$6.67 \times 10^{-11}$** | **0.12% agreement** |
| 22 | $4.9 \times 10^{-13}$ | 137x too small |

Adjacent integers miss by over two orders of magnitude. The polynomial value of $21 = 1 + 4 + 16$ is not approximately right, it is the unique integer that works. Extracting the exponent directly from measured $G$ gives
$$
n = \frac{\log\left[(13/17)\times Gm_e^2/(\hbar c)\right]}{\log(\alpha)} \approx 21.0,$$

confirming that topology selects the correct integer with no room to spare.
### The One Loop Correction

The tree level prediction deviates from measurement by 0.12%. This residual is not noise, it has a precise physical identity.
The Schwinger one loop QED correction is

$$
\frac{\alpha}{2\pi} = 0.116\%,
$$

the same universal correction that shifts the electron magnetic moment from exactly 2 to $2(1 + \alpha/(2\pi))$. The residual in $G$ and the Schwinger correction are the same number because they represent the same physics, the electron self interaction at one loop.
Including it:

$$
G_{1\text{-loop}} = \left(\frac{17}{13}\right)\alpha^{21}\left(1+\frac{\alpha}{2\pi}\right)\frac{\hbar c}{m_e^2} = 6.6742 \times 10^{-11}$$

Measured: $6.6743 \times 10^{-11}$. The residual improves from 0.12% to 0.001%, two orders of magnitude closer, with zero new parameters. The polynomial provides the tree level structure. Quantum electrodynamics provides the quantum corrections. The framework naturally interfaces with the most precise theory in physics and inherits its precision.
### Four Consequences Encoded in One Equation

The equation for $G$ is not just a formula for one constant. It encodes four fundamental relationships, each readable from a different part of the structure:

The **(3+1) in the prefactor** reflects the four sub regions of one coupled face, the minimal simplex structure in $D = 3$ dimensions. The same three dimensionality produces inverse square through field spreading over $4\pi r^2 = K\pi r^2$.
The **bimetric structure in the scale** explains why mass energy conversion involves $c^2$. Two tetrahedra, each maintaining closure at speed $c$, give product $c \times c = c^2$ (as the Mass Energy Equivalence page showed).
The **exponent 21** encodes force hierarchy. Gravity traverses all 21 coupling levels. Electromagnetism traverses 1. The ratio is $\alpha^{20} \approx 10^{-43}$, which is why gravity is $10^{43}$ times weaker than electromagnetism. Not because gravity is mysteriously suppressed, but because it has further to travel through topology.
The **complete equation** combines prefactor, coupling, and scale to yield $G$ to 0.001% at one loop.
One equation. Four readings. Every number is derived from stellated octahedron face structure, evaluated in $K = 4$ and $D = 3$.
