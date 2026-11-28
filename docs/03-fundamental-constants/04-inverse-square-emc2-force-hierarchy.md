# Mass-Energy Equivalence, Inverse Square and Force Hierarchy

> **Visual research edition** · DOC-23 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![Mass-Energy Equivalence, Inverse Square and Force Hierarchy — explanatory diagram](../diagrams/03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.svg)

## Three laws, three distinct derivations

Mass-energy equivalence follows in special relativity from $E^2=p^2c^2+m^2c^4$; at rest $E=mc^2$. The GFD interpretation proposes a dual-chamber closure mechanism underlying this relation. That interpretation requires a conserved relativistic stress-energy tensor and the correct Lorentz transformation, not simply multiplication of two propagation speeds.

The inverse-square law follows from conserved radial flux in three-dimensional spherical geometry: $4\pi r^2g=\mathrm{const}$ in the Newtonian source-free exterior. The candidate tetrahedral frame must reproduce this isotropic continuum flux after coarse-graining. In the deep drained nonlinear regime, the radial acceleration instead falls as $1/r$ for an isolated spherical mass.

The historical force-hierarchy proposal compares a gravitational coupling traversing 21 grades with electromagnetic coupling traversing one. The dimensionless ratio of gravitational to electric coupling for two electrons is $Gm_e^2/(\alpha\hbar c)$. Under the proposed $G$ formula this becomes $(17/13)\alpha^{20}$ exactly. This is conditional on the same $G$ formula and not a separate prediction of the hierarchy.

A single field architecture can motivate all three results, but each needs its own physical observable: stress-energy, flux and source coupling respectively.

## Formal proof foundations — November 2026

The null-rotation factorization and recursive determinant response provide an explicit operator hierarchy. The comparison of gravitational and electromagnetic couplings is conditional on the source vertices and their common normalization. Standard relativistic mass-energy equivalence follows from the energy-momentum invariant; the GFD two-chamber interpretation should be presented as a proposed microscopic realization.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | The bordered sign simplex is Hadamard; closure and isotropy follow. A simplex and its parity partner exhaust the cube only in D=3; W8 factors into parity and frame. |
| [g null rotation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/g-null-rotation/) | 41 | Sierpinski tensor blocks factor the Walsh read through a null rotation and boost; K=abs(Tr A)^2=4; graded diagonal count is 21. |
| [recursive field closure response](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-field-closure-response/) | 532 + Lean | Proof 26 Rev 4: sufficient reads, exact susceptibility, reversible three-sweep Walsh, Sierpinski factorization, invariant grades 1/4/16, inventory conservation; conditional collective determinant normalization. |

## Research continuity

Related engine synthesis: **Spherical envelope; coupling normalization; vortex states**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.md) · Git blob `5977cd50f3405919e9736cd62b1893d15d18b9c1`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### The Most Famous Equation

E = mc^2. Everyone knows it. Most people can quote it. But almost no one can answer the question it raises: why c^2?

Not why there is a conversion factor between mass and energy. That much follows from special relativity. The question is more specific. Why is the conversion factor the speed of light, squared? Why not some other constant? Why squared, rather than cubed, or to the first power? Einstein's (1905) derivation shows that $c^2$ is consistent with the structure of spacetime. It does not explain why the speed of light is the quantity that appears, or why it appears as a square. In textbook treatments, $c^2$ is a consequence of the Lorentz transformation, correct but unexplained at a deeper level.

The stellated octahedron explains it. The answer comes from the bimetric structure of the gravitational field, and it answers not just why c^2, but four questions simultaneously.

### What Is Mass?

Mass is not a substance. It is an energy cost.

The gravitational field must close at every point. The metric must remain nondegenerate, and the vierbein must span the full tangent space. This closure does not happen by magic. It propagates at the speed of light $c$, the hyperbolic closure speed of Einstein field equations in tetrad formulation (Misner, Thorne and Wheeler 1973). The field tile has a characteristic size $r$, so the total closure bandwidth, how fast the field cycles to maintain consistency, is $c/r$.

But the stellated octahedron does not have a single interaction mode. It has $N$ independent states, one for each way the dual tetrahedral structure can couple internally. Closure must service each state in turn, dividing the total bandwidth equally. The per state closure rate is $c/(Nr)$.

One cycle at angular frequency $\omega$ carries energy $\hbar\omega$. The tile rest energy, its mass, is the energy required to complete one closure sub cycle:

$$
mc^2 = \hbar \times \frac{c}{Nr}, \quad \text{which gives} \quad m = \frac{\hbar}{Nrc}
$$

Mass is the energy cost of maintaining field closure across $N$ interaction states at speed $c$. A larger tile needs less energy per cycle. More interaction states divide the bandwidth into finer slices. When the state count $N$ is identified as $1/\alpha$, derived from stellated octahedron geometry, this becomes

$$
m = \frac{\alpha \hbar}{rc}
$$

This is the classical electron radius relation, arrived at not from electromagnetism but from topology of field closure.

### Where Is Mass?

At the Field Origin. This is the single point where the two tetrahedral chambers meet, where the propagation time $\tau = 0$, and where both metric fields are evaluated simultaneously. Energy bound at this point is shared between both sectors, with each chamber boundary conditions preventing the energy from propagating outward through either one alone. A particle with mass is a stable configuration of energy localized at the coupling point of two tetrahedra. It is, in the deepest sense, light that cannot leave.

### Why c?

Because each tetrahedral field chamber maintains closure at the speed of light. This is a consequence of the hyperbolic structure of Einstein equations. LIGO confirmed it: gravitational waves travel at $c$ to a precision of one part in $10^{15}$ (Abbott et al. 2017). The closure speed of TetA is $c$. The closure speed of TetB is $c$. There is no other speed in the system.

### Why Squared?

This is where the bimetric structure speaks. Three independent constraints all select $c^2$:

**Dimensional.** Energy has dimensions $ML^2T^{-2}$. Mass has dimensions $M$. The conversion factor must therefore be $L^2T^{-2}$, a squared velocity. Adding two speeds gives $mc + mc = 2mc$, which has dimensions of momentum. Only a product of two speeds has the right dimensions.

**Structural.** The metric is bilinear in the tetrad:

$$
g_{\mu\nu} = \eta_{ab} e^a_{\mu} e^b_{\nu}
$$

It is a product of two frame fields, not a sum. The time time component $g_{00} = -c^2$ is the product of two frame field components by definition of tetrad formalism. The square is built into geometry of how the two tetrahedra define spacetime.

**Symmetric.** The two chambers of the stellated octahedron are structurally identical. The TetA <-> TetB exchange symmetry (Hassan and Rosen 2012) is exact at the Field Origin where $s = 0$. Among the three candidates with correct dimensions ($c_A^2$, $c_B^2$, $c_A \times c_B$), only the product $c_A \times c_B$ respects this exchange symmetry. Since both closure speeds equal $c$, the product is $c \times c = c^2$.

Three constraints, dimensional, structural, and symmetric, all point to the same answer. The conversion factor is not $c$ raised to some power. It is the product of two closure speeds, one from each tetrahedron:

$$
E = m \times c_{\mathrm{TetA}} \times c_{\mathrm{TetB}} = m \times c \times c = mc^2
$$

### The Complete Picture

Einstein equation is not separate from the coupling hierarchy of the stellated octahedron. It is a direct reading of the dual tetrahedral field structure.

Mass is closure energy bound at the Field Origin. Conversion releases that energy through two metric sectors. The factor $c^2$ is the unique exchange symmetric product of two closure speeds. Every element of the equation, the mass, the energy, and the specific form of the conversion factor, traces back to geometry of two interlocking tetrahedra sharing a common center in three spatial dimensions.

The most famous equation in physics is the bimetric structure of the gravitational field, written in three symbols.

### References

Abbott, B. P. et al. (2017). "Gravitational waves and gamma-rays from a binary neutron star merger: GW170817 and GRB 170817A," *Astrophys. J. Lett.* 848, L13.

Einstein, A. (1905). "Does the inertia of a body depend upon its energy content?" *Annalen der Physik* 18, 639.

Hassan, S. F. and Rosen, R. A. (2012). "Bimetric gravity from ghost-free massive gravity," *JHEP* 02, 126.

Misner, C. W., Thorne, K. S. and Wheeler, J. A. (1973). *Gravitation*, W. H. Freeman.
