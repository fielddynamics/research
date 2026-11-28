# Mass-Energy Equivalence, Inverse Square and Force Hierarchy

> **Visual research edition** · DOC-23 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Mass-Energy Equivalence, Inverse Square and Force Hierarchy — explanatory diagram](../diagrams/03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.svg)

**In one paragraph.** Three textbook facts each get a structural reading in GFD:

- **Inverse square.** The four faces of a closed tetrahedral envelope each carry $\pi$ steradians, so $4\pi=K\pi$. The mountain-scale proof shows each face carries exactly $\pi GM$ of flux.
- **The force hierarchy.** Electromagnetism couples through one level and gravity through 21, so for two electrons $Gm_e^2/(\alpha\hbar c)=\tfrac{17}{13}\alpha^{20}\approx10^{-43}$, exactly, given the $G$ formula.
- **$E=mc^2$.** The metric is bilinear in the tetrad, so the conversion factor is a product of two closure speeds, one per chamber.

The first is proved. The second is an exact consequence of the $G$ formula. The third is an interpretation of a result special relativity already establishes.

## Inverse square: $4\pi=K\pi$

In a source-free Newtonian exterior the radial flux is conserved, $4\pi r^2g=4\pi GM$, so $g\propto r^{-2}$ in three dimensions. GFD reads the $4\pi$ as four tetrahedral faces of $\pi$ steradians each. The [mountain-scale proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) makes this exact: total flux $4\pi GM$ for any object, and $\pi GM$ per face for a centred round mass. For an asymmetric object the faces differ only by its dipole and part of its quadrupole. Read at the four face directions, a host field gives the clock and free-fall ports. The two chambers' chiral tidal leaks cancel in the stellated octahedron.

In a deep drained field the law changes. For an isolated spherical mass, $g\to\sqrt{GMa_0}/r$, a $1/r$ fall-off, which gives flat rotation curves and $v^4=GMa_0$. Drainless fields (star systems) keep the exact inverse square with the bare $G$ ([net-field rule](../../proofs/net-field-rule/)).

## The force hierarchy: $\alpha^{20}$

Gravity is about $10^{43}$ times weaker than electromagnetism between two electrons. In GFD this follows from coupling depth. With $G=\tfrac{17}{13}\alpha^{21}\hbar c/m_e^2$, the ratio of the gravitational to the electric coupling is

$$\frac{Gm_e^2}{\alpha\hbar c}=\frac{17}{13}\,\alpha^{20}\approx2.4\times10^{-43}.$$

This is exact given the $G$ formula. It is not a separate prediction, because it inherits the same premises (one $\alpha$ per level and the combination rule). The [null-rotation proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/g-null-rotation/) gives the graded operator behind the 21. The Walsh read alone has character $\chi=0$ and gives 1. That is the single level of electromagnetism. The null rotation has $\chi=4$ and gives 21.

## $E=mc^2$: why squared

Special relativity gives $E^2=p^2c^2+m^2c^4$, and $E=mc^2$ at rest. The original page asks why the factor is $c$ *squared* and gives three converging answers:

| Constraint | Reading |
|---|---|
| Dimensional | energy/mass is $L^2T^{-2}$, a squared velocity; a sum of speeds has the wrong dimensions |
| Structural | $g_{\mu\nu}=\eta_{ab}e^a{}_\mu e^b{}_\nu$ is bilinear in the frame, so $g_{00}$ is a product of two frame components |
| Exchange | TetA ↔ TetB symmetry makes the two factors equal: $c_{\rm TetA}\,c_{\rm TetB}=c^2$ |

Mass is read as closure energy bound at the Field Origin. The original's closure cycle, $mc^2=\hbar c/(Nr)$ with $N=1/\alpha$, gives $m=\alpha\hbar/(rc)$, the classical-radius relation used on the [electron mass](02-electron-mass.md) page. To become a derivation rather than a reading, this mechanism must reproduce a conserved relativistic stress–energy tensor with the correct Lorentz transformation.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [sst mountain scale](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) | 34 + Lean | $4\pi=K\pi$: total flux $4\pi GM$, $\pi GM$ per face for a centred round mass, and dipole and quadrupole corrections for asymmetric objects. Four ports, with chiral-leak cancellation. |
| [hadamard cube frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/hadamard-cube-frame/) | 25 + Lean | The frame's closure and isotropy, $\sum n_in_i^T=\tfrac43I$, are what make the coarse-grained flux isotropic. |
| [g null rotation](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/g-null-rotation/) | 41 | The graded character $1+s\chi+\chi^2$. $\chi=4$ (null rotation) gives 21; the Walsh read alone ($\chi=0$) gives 1. |
| [recursive field closure response](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/recursive-field-closure-response/) | 532 + Lean | Proof 26 Rev 4: 21 invariant directions, and the conditional collective response giving $\alpha^{21}$. |

## Research continuity

Related engine synthesis: **Spherical envelope; coupling normalization; vortex states**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/03-fundamental-constants/04-inverse-square-emc2-force-hierarchy.md) · Git blob `5977cd50f3405919e9736cd62b1893d15d18b9c1`.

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
