# Poisson Equation and Scale Invariance

> **Visual research edition** · DOC-18 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/05-poisson-scale-invariance.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved below, with corrections listed in the audit log.

![Poisson Equation and Scale Invariance — explanatory diagram](../diagrams/02-gravitation/05-poisson-scale-invariance.svg)

**In one paragraph.** Field closure holds in atoms, stars, galaxies and clusters, so one rule must govern gravity at every level. The proofs make that rule exact, and they sharpen the claim. Gravity in GFD is **scale-universal**: the same settlement, registration and composition principle applies at each level. It is **not scale-invariant**: $a_0$ sets a crossover, and closure radii scale as $\lambda^{2/3}$ in a flat host. Each bound system registers its own field at its own closure surface, nested registrations telescope exactly, and the $4\pi$ of Poisson's equation is four tetrahedral faces of $\pi$ steradians each.

## Where $4\pi$ comes from

Gauss's law gives $\oint\mathbf g\cdot d\mathbf A=-4\pi GM$, and the textbook reads $4\pi$ as the area of the unit sphere. GFD reads it as tetrahedral closure: the four faces of a closed tetrahedral envelope each subtend $\pi$ steradians, so $4\pi=K\pi$. The [mountain-scale proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) makes this exact. The total flux through any envelope is $4\pi GM$. For a centred round mass each face carries exactly $\pi GM$. For an asymmetric object the faces differ only by its dipole, which vanishes for a sphere centred on the centre of mass, and part of its quadrupole, suppressed by $(s/R)^2$.

The structural ratio enters once:

$$\nabla^2\Phi=K\pi\cdot\frac{K^2+1}{KD+1}\cdot G_{\rm bare}\,\rho=4\pi\,G\,\rho,\qquad G=\tfrac{17}{13}G_{\rm bare}.$$

Measured $G$ already contains the 17/13. It must not be applied a second time.

## One law at every level: the drained case

For drained fields the linear Poisson equation becomes the AQUAL equation

$$\nabla\cdot[\mu(|\nabla\Phi|/a_0)\nabla\Phi]=4\pi G\rho,\qquad \mu(x)=\frac{x}{1+x}.$$

Its law is derived ([constitutive law](03-constitutive-law-mu-x.md)), and the equation is the quasi-static limit of the covariant action ([covariant completion](06-covariant-completion.md)). The original page's route is detailed balance: lossless, local closure with finite capacity, saturating one channel at a time. It gives the same function as the exchange-symmetry theorem.

## Registration: closure of closures

Each level registers with the next without the next having to reopen it.

- **Boundary response.** For a domain $D$ with boundary potential $f$, minimize the field energy with that trace to get $W_D[f]$. Its variation returns the boundary flux. Shifting $f$ by a constant $C$ shifts $W_D$ by $CM_D$, so the registered mass is the derivative along the constant mode. When neighbouring subdomains share a trace, the internal fluxes cancel on minimization. A parent uses its child's boundary response without reopening the child's records.
- **The ownership split is exact.** Each bound system sweeps its own mass onto its own closure sphere. The sweep leaves the field outside exact for any shape, and spheres may overlap and contain other systems. The law's term reads the **mountain**: the total field minus each system's own interior field. That mountain obeys the plain law on the swept density, while each system's own field is Newtonian with the bare $G$, the same for every law. Ownership, not region, decides. Spheres in the solar neighbourhood overlap with filling $\approx0.6$, above percolation.
- **Registration is the sweep.** With the registered state held fixed, least-energy settlement fills the interior harmonically. This is exactly balayage (Dirichlet's principle), and the energy splits exactly.
- **Nesting telescopes.** Nested envelopes compose as $B_kB_j=B_k$ (the strong Markov property of balayage). Each is a Poisson field with the same constant.
- **Where closure sits.** The [closure-surface proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/closure-surface/) finds the surface from the field alone. The two stagnation saddles at $\pm r_J$, with $r_J^3=GM/(4\Omega^2-\kappa^2)$, fix a critical level $E_c=-\tfrac32GM/r_J$. Matter below $E_c$ never leaves its cell. The surface is anisotropic: $r_J\times\tfrac23r_J\times0.50\,r_J$ for the Sun.

## Where the law acts at each level

The [net-field rule](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/net-field-rule/) selects the branch:

| Level | Field | Law inside |
|---|---|---|
| Atom, star system, binary, globular cluster | drainless | pure TetA: Newton and GR with the bare $G$ |
| Galaxy | drained | $\mu(x)$ on its NET Field |
| Galaxy within its host | closes and registers with the parent | as above, one level up |

Every field object closes, drained or not. The drain decides only whether the law acts inside. Inside a star system the host acts only through free fall and its tide, about $10^{-18}\,\mathrm{m\,s^{-2}}$ at Saturn. The preferred-frame sector is empty there, so $\alpha_1=\alpha_2=0$.

## Scale-universal, not scale-invariant

| Claim | Status |
|---|---|
| The same closure, registration and composition rule at every level | theorem under the ownership model (mountain scale, Lean) |
| Every factor in the field equation is a topological integer or $a_0$ | exact |
| Self-similar hierarchy | **no**: in a flat host, stretching by $\lambda$ stretches a closure radius by $\lambda^{2/3}$, and $a_0$ sets the law's crossover. A Weyl rescaling is not a symmetry |
| Deep-field asymptotic scaling ($v^4=GMa_0$) | exact limit, a separate statement |

The remaining premise is narrow and stated: registration happens at the field's stagnation surface. Composition of drained fields beyond the Newtonian registration theorem, and moving relativistic interfaces, are open.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [net field rule](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/net-field-rule/) | 122 + Lean | $\mu$ acts only on drained fields. Four equivalent no-drain conditions. Applying $\mu$ to a star's field is forced to fail (Cassini). Globular clusters need the bare $G$ (>8σ). Wide binaries are Newtonian to $(s/r_J)^3$. |
| [sst khronon preferred frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-khronon-preferred-frame/) | 24 + Lean | The galaxy's field is a flat slope inside a star system and the Sun a drainless dimple. The views meet at the Jacobi radius. The khronon carries the TetB share. $\alpha_1=\alpha_2=0$ inside star systems. |
| [sst mountain scale](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) | 34 + Lean | The exact ownership split from the action, overlapping envelopes, four ports, $4\pi=K\pi$ face flux, telescoping $B_kB_j=B_k$, registration ⇒ balayage, scale universality ($\lambda^{2/3}$), and no anomalous Cassini quadrupole. |
| [closure surface](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/closure-surface/) | 16 + Lean | The stagnation saddles at $\pm r_J$ and the critical level $E_c$. Subcritical matter is confined. The surface is anisotropic. The ownership rule reproduces itself. Tests: Oort cloud, α Cen, wide-binary edge, Palomar 14. |

## Research continuity

Related engine synthesis: **Variational boundary flux; snapshot registration**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/05-poisson-scale-invariance.md) · Git blob `743da349feb8aff33f388bdf596fc2f7a6b20822`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text, except corrections listed in the [audit log](../edition-notes/AUDIT_2026-11-28.md#corrections-to-preserved-originals) ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/05-poisson-scale-invariance.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### The Scale Problem

A star contains roughly $10^{57}$ atoms. Each atom has its own electron field envelope satisfying field closure. The star as a whole also satisfies field closure. So does the galaxy that contains the star. So does the cluster that contains the galaxy.
If field closure operates at every one of these scales, and it must, because $\det(g) \neq 0$ is a local condition that must hold at every point in spacetime, then the field equation governing gravity must be the same equation at every scale. Not approximately the same. Exactly the same. The equation for gravitational field of an electron (at $10^{-13}\ \mathrm{m}$) must be identical in form to the equation for a galaxy (at $10^{21}\ \mathrm{m}$). This is a span of thirty four orders of magnitude. Why should the same equation hold?
The answer is that every factor in gravitational field equation comes from topological integers, and topological integers do not change with scale. A tetrahedron has four faces whether it is the size of a proton or the size of a galaxy cluster. The number $K=4$ is immune to renormalization. No scale transformation can change the number of faces on a simplex.
### Where 4pi Comes From

The standard Poisson equation of Newtonian gravity is

$$
\nabla^2 \Phi = 4\pi G\rho.
$$

Every physicist knows the $4\pi$. But where does it come from?

The textbook answer is surface area of a sphere: $A = 4\pi r^2$. You integrate gravitational field over a closed surface, apply Gauss law, and $r^2$ in surface area cancels $1/r^2$ decay of field strength, leaving $4\pi GM$ for enclosed mass. This derivation is mathematically correct. But it conceals a puzzle: factor $4\pi$ appears to come from a geometric quantity that depends on radius $r$, yet final equation is universal across all scales. How does a scale dependent quantity produce a scale independent result?
Gravitational Field Dynamics resolves this. The factor $4\pi$ is not fundamentally about surface area. It is about tetrahedral closure.
Field closure requires $K=4$ tetrad basis vectors spanning tangent space completely at every point. These four basis vectors define a tetrahedral ball, a spherical simplex, at each vertex of the field. The boundary of this simplex is a 2 sphere with total solid angle $4\pi$ steradians. A regular tetrahedron inscribed in a sphere divides this total solid angle into four equal parts of $\pi$ steradians each:

$$
4\pi = K \times \pi
$$

This is the same $4\pi$. But derivation is fundamentally different. Standard route goes through surface area (which contains $r$). Topological route goes through simplex number $K=4$ (which contains no scale at all). The factor $4\pi$ is intrinsic to topology of field closure itself. It is number of coupling faces times solid angle per face. No radius appears. Scale invariance is manifest.
### The Complete Poisson Equation

The G from Topology page showed that gravitational constant carries topological prefactor $17/13$. Poisson equation inherits this structure. Combining field normalization $K\pi$ with coupling ratio from polynomial:

$$
\nabla^2 \Phi = K\pi \times \frac{K^2 + 1}{KD + 1} \times G_{\mathrm{bare}} \times \rho$$

Substituting $K=4$ and $D=3$:

$$
\nabla^2 \Phi = 4\pi \times \left(\frac{17}{13}\right) \times G_{\mathrm{bare}} \times \rho$$

Every factor is determined by topological integers. Normalization $4\pi = K\pi$ counts solid angle per coupling face. Ratio $17/13$ compares coupling capacity ($K^2+1$ at Field Origin) to spatial structure ($KD+1$ in observed sector). Bare gravitational constant $G_{\mathrm{bare}}$ carries coupling depth $\alpha^{21}$. None of these depend on radius, mass, or characteristic scale of system. They are structural constants of stellated octahedron.
This is why Poisson equation governs gravitational fields from quantum regime to cosmic regime without modification. The equation is not universal because of an unknown deep principle. It is universal because every number in it is a topological integer, and topological integers do not care what scale you work at. An atom establishes field closure at valence radius. A star establishes field closure at stellar radius. A galaxy establishes field closure at virial radius. At every level, constraint is the same: $K=4$ faces, $D=3$ dimensions, and coupling polynomial $f(K,s)=1+sK+K^2$.
### The Constitutive Law

The Poisson equation above is strong field version. It applies in Newtonian regime where accelerations are large compared to characteristic scale $a_0$. But galaxies rotate in regime where accelerations drop below $a_0$. There, linear Poisson equation fails. Rotation curves remain flat where Newton predicts decline. Standard resolution invokes dark matter. Alternative is to recognize that field equation needs a constitutive law.
A constitutive law governs how a medium responds to a driving force. Ohm law relates current to voltage in a wire. Hooke law relates displacement to force in a spring. In each case, law describes material response, not the force itself. Gravitational constitutive law describes how gravitational field responds to demand placed on it by mass.
In Gravitational Field Dynamics, constitutive law is not chosen by curve fitting. It is derived from field closure. The argument proceeds in three steps.
First, field closure must be lossless, no wakes, no drag, no hysteresis. We observe none of these. Objects move through gravitational fields cleanly. This forces closure process to satisfy detailed balance: rate of resolving new demand equals rate of relaxing resolved states at equilibrium.
Second, field closure must be local, no faster than light coordination. Field couples through its $K=4$ faces at each point, processing only immediate neighborhood.
Third, field has finite capacity. With $K=4$ coupling channels, there is a maximum rate at which field can process gravitational demand. Below acceleration $a_0$, this capacity saturates, not all at once, but one channel at a time, because each channel operates independently.
These three constraints, lossless, local, finite capacity with single channel saturation, yield a unique constitutive law through detailed balance:

$$
\mu(x) = \frac{x}{x+1}
$$

where $x = |\nabla \Phi|/a_0$ is local gravitational acceleration measured in units of characteristic scale. At high accelerations ($x \gg 1$), $\mu \rightarrow 1$ and Newton is recovered. At low accelerations ($x \ll 1$), $\mu \rightarrow x$ and deep field regime produces flat rotation curves without dark matter. At $x=1$, $\mu=1/2$, the Field Origin, where both chambers contribute equally.
This is function that Milgrom discovered empirically in 1983 by fitting galactic rotation curves. For forty years, it has been a free function, chosen from data, not derived from principle. (Milgrom, 1983) Gravitational Field Dynamics derives it as unique equilibrium solution within minimal closure class. The "simple" interpolating function $\mu(x)=x/(x+1)$ is not one option among many. It is only function consistent with lossless, local, single channel closure.
### The Modified Poisson Equation

The complete field equation, valid at all acceleration scales, is AQUAL form with derived constitutive law:

$$
\nabla \cdot [\mu(x)\nabla \Phi] = 4\pi G\rho
$$

This single equation contains all Newtonian gravity (in strong field limit) and all galactic dynamics (in weak field limit). It is not two theories glued together. It is one field equation with one constitutive law, both derived from same topology. Transition between Newton and deep field regime is not a boundary between two theories. It is constitutive response of gravitational field as coupling channels approach saturation.
Scale invariance is preserved because $\mu(x)$ depends only on ratio $x = |\nabla \Phi|/a_0$, and $a_0$ is the framework's one physical scale, the same everywhere: measured, or computed from the electron's closure relation (its link to the Hubble horizon is exploratory). No factor in the equation depends on the absolute scale of the system. The same rule of settlement, registration and composition holds at every level. The equation acts on every field that has a drain, as a galaxy's does; inside a drainless system (a star system, a binary or a cluster) gravity is Newton and general relativity with the bare $G$, by the net-field rule. Nothing is tuned separately at each scale: every number in the equation comes from the stellated octahedron and the one scale $a_0$.

### References

Milgrom, M. (1983). A modification of the Newtonian dynamics as a possible alternative to the hidden mass hypothesis. Astrophys. J. 270, 365.
