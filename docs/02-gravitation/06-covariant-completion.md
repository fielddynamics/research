# Covariant Completion

> **Visual research edition** · DOC-19 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/06-covariant-completion.md)
> The sections down to *Original treatment* are an editorial reading of the source, aligned with the formal proofs. The original page is preserved unchanged below.

![Covariant Completion — explanatory diagram](../diagrams/02-gravitation/06-covariant-completion.svg)

**In one paragraph.** A geometry and a polynomial do not make a field theory. For orbits, lensing and cosmology, GFD needs a covariant action, the **SST**:

$$S=\int d^4x\,\sqrt{-g}\left[\frac{R}{16\pi G}-\frac{a_0^2}{8\pi G}F(y)-\frac14e^{-2\Phi/c^2}\mathcal F_{\mu\nu}\mathcal F^{\mu\nu}+\mathcal L_{\rm matter}\right].$$

The proofs show that this action is well defined and sits inside a known relativistic theory. Its variable $y$ is the covariant acceleration of the tetrad's time leg, and $y\ge0$ always. $\Phi$ is the metric's lapse, not an extra field. The SST has the field equations of Blanchet–Marsat preferred-foliation gravity with $\mu=x/(1+x)$ exactly. From there follow $\gamma=1$, the quasi-static AQUAL equation, a GR cosmological background, and stability at every acceleration.

## The four terms

| Term | Role | Prefactor |
|---|---|---|
| $R/16\pi G$ | curvature: standard GR, carrying the tensor sector and $\Psi$ | $16=K^2$ |
| $-\tfrac{a_0^2}{8\pi G}F(y)$ | the constitutive energy of the field's response | $8=2^D$ |
| $-\tfrac14e^{-2\Phi/c^2}\mathcal F\mathcal F$ | electromagnetism, with a potential-dependent gauge kinetic factor | $\tfrac14$ |
| $\mathcal L_{\rm matter}$ | ordinary, minimally coupled matter; its source term $-\rho\Phi$ follows from that coupling | — |

$\mathcal F_{\mu\nu}$ is the electromagnetic field tensor, not the kinetic function $F(y)$.

## The kinetic function

The AQUAL identity $\mu(\sqrt y)=F'(y)$ integrates exactly:

$$F(y)=\int_0^y\mu(\sqrt t)\,dt=y-2\sqrt y+2\ln(1+\sqrt y).$$

Near zero $F=\tfrac23y^{3/2}+O(y^2)$, the deep-field term, which gives $v^4=GMa_0$. At large $y$, $F\to y$, the Newtonian limit. The [AQUAL proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/aqual-energy-functional/) shows three things. This $F$ is the unique normalized energy for the law. As a function of the field gradient it is $C^2$ and strictly convex. The field equation is therefore elliptic away from $\nabla\Phi=0$, with unique solutions for given boundary values. The flux Jacobian has transverse eigenvalue $\mu$ and longitudinal eigenvalue $\mu+x\mu'$, both positive for $x>0$.

The [collective-settlement proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) reaches the same $F$ from the four faces. Eliminating the internal response $p$ from $E=\lVert x\rVert^2/2-x\cdot p-\lVert p\rVert-\ln(1-\lVert p\rVert)$ gives the normalized AQUAL energy.

## What the proofs establish about the action

**The covariant variable.** The [time-leg proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-covariant-time-leg/) defines

$$y=\frac{c^4a_\mu a^\mu}{a_0^2},\qquad a^\mu=u^\nu\nabla_\nu u^\mu,\quad u=e_0,$$

the acceleration of the tetrad's time leg, which is what an accelerometer at rest in GFD's foliation reads. Since $a\cdot u=0$, $a$ is spacelike or zero, so **$y\ge0$ for every configuration** and $F$ needs no timelike branch. In a static metric $c^2a_i=\partial_i\Phi$ exactly, so **$\Phi$ is the lapse potential**, and there is no separate scalar stress tensor.

**The theory it is.** The SST as written, varied as the framework varies it, has the field equations of **Blanchet–Marsat's preferred-foliation theory** with

$$f=a_0^2[F(y)-y],\qquad \mu_{\rm total}=1+\frac{f'}{2a}=\frac{x}{x+1}\ \text{exactly}.$$

The static weak field gives $\Psi=\Phi$ (**$\gamma=1$**) and $\nabla\cdot[\mu\nabla\Phi]=4\pi G\rho$. The 00-equation is $\nabla^2\Phi=4\pi G(\rho+\rho_{\rm ph})$: the TetB share appears as phantom density. The FLRW time leg is geodesic, so $a=0$, $y=0$, $F(0)=0$, and **the cosmological background is exactly GR**. The SST acts on perturbations.

**Weak-field consequences.** The [quasi-static proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) derives:

- the exact spherical equation $g_s=g_t^2/(a_0+g_t)$ with its forward solver and decoder $M_{\rm dec}=rv^4/[G(a_0r+v^2)]$;
- the Newtonian and deep limits;
- the TetB share $a_0\mu<a_0$;
- the ring at $\sqrt{2GM/a_0}$;
- the phantom density and well-posedness;
- $\gamma=1$ from the curvature term's $\Psi$-equation, so lensing mass equals dynamical mass.

**Stability and the preferred frame.** The [khronon proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-khronon-preferred-frame/) identifies the SST as Blanchet–Marsat with $\beta=\lambda=0$. In Flanagan's slow-motion limit, GFD's $f$ is his $f$ exactly, and the khronon density is the phantom density: the preferred frame carries the TetB share as a conserved fluid. Flanagan's stability conditions reduce to $\mu'>0$, which holds at every acceleration. Only $n=1$ in $x/(1+x^n)^{1/n}$ is stable everywhere with a bounded tail. Inside star systems the sector is empty, so $\alpha_1=\alpha_2=0$.

**Where the law acts.** On each mass's own time leg the action leaves a tail $(1-\mu)g\to a_0$, which perihelia and Cassini exclude. The framework therefore applies $\mu$ to the galaxy's coarse-grained NET Field. The [mountain-scale proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) implements this ownership split exactly in the static action. A fully covariant coarse-graining, and moving interfaces, are the open step. Nothing about galaxies changes: there the coarse-grained field is the field the SPARC fits use.

**The bimetric bridge.** In nonrelativistic bimetric MOND, the difference potential is Newtonian independently of the interaction exactly when $\alpha+\beta=0$. The tetrad form $\det(e)R$ gives that sign for a frame on the second root. The constitutive law then fixes Milgrom's unspecified interaction function uniquely, as the Legendre dual of the AQUAL $F$ ([two-potential proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/bimetric-two-potential-energy/)).

## What remains

The action is complete, with every prefactor fixed. What remains is solving it beyond the established orders:

- strong fields;
- cosmological perturbations and the CMB spectrum;
- the tensor spectrum;
- testing the electromagnetic factor $e^{-2\Phi/c^2}$ against clock and spectroscopy bounds.

A note on the original: it credits the electromagnetic factor with $\gamma=1$. The proofs derive $\gamma=1$ from the curvature term instead. The gauge kinetic factor is a separate prediction to test.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [aqual energy functional](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/aqual-energy-functional/) | 32 + Lean | The unique $F(y)$ with convergent Newtonian and deep expansions. $C^2$ and strictly convex energy. Elliptic field equation with unique solutions. |
| [bimetric two potential energy](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/bimetric-two-potential-energy/) | 39 + Lean | The difference potential is Newtonian iff $\alpha+\beta=0$, the sign that $\det(e)R$ gives on the second root. The law fixes Milgrom's interaction function uniquely as the Legendre dual of $F$, with a strictly convex energy. |
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | Quasi-static AQUAL from the action, the spherical equation and decoder, BTFR, TetB share, ring, phantom density, well-posedness, and $\gamma=1$. |
| [sst covariant time leg](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-covariant-time-leg/) | 16 | Covariant $y\ge0$. $\Phi$ is the lapse. SST = Blanchet–Marsat with $f=a_0^2(F-y)$ and $\mu$ exact. The metric equations, phantom density, GR background, and the per-mass tail. |
| [sst khronon preferred frame](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-khronon-preferred-frame/) | 24 + Lean | $\beta=\lambda=0$ Blanchet–Marsat. Khronon density = phantom density. Stability at every acceleration, with only $n=1$ stable everywhere. $\alpha_1=\alpha_2=0$ in star systems. |
| [sst mountain scale](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-mountain-scale/) | 34 + Lean | The net-field rule from the action: exact ownership split, four ports, telescoping, registration as balayage, and no anomalous Cassini quadrupole. |
| [collective tetrad settlement](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/collective-tetrad-settlement/) | 90 | The same AQUAL $F$ from a four-face shared-vacancy work potential. The rank-3 cross-face susceptibility. |

## Research continuity

Related engine synthesis: **Variational action; continuum tensor modes**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/06-covariant-completion.md) · Git blob `42b003a443c6a4eadd0315cd27cbf62eb9062a5c`.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/02-gravitation/06-covariant-completion.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

### Overview

In the previous page, you saw how the discrete topology of the stellated octahedron is mapped by the coupling polynomial $f(K, s) = 1 + sK + K^2$. You saw how evaluating this polynomial across the three structural states locks the fundamental integers $21$, $17$, and $13$ into the gravitational constant.
But a geometry and a polynomial do not constitute a field theory. You cannot predict orbits, compute lensing, or model the early universe with integers alone. For that, the discrete topology must be translated into the language of continuous spacetime. You need an action: a single expression whose variation yields the equations of motion for every field in the theory.
The Covariant Action of Gravity Field Dynamics (GFD) is that translation. It is a fully covariant scalar-tensor framework with zero free parameters, where every term and every numerical prefactor is a direct projection of the coupling polynomial.
### The Four Terms of the Action

The complete GFD action consists of exactly four terms:

$$
S = \int d^4x \sqrt{-g}\left[\frac{R}{16\pi G} - \frac{a_0^2}{8\pi G}F(y) - \frac{1}{4}e^{-2\Phi/c^2}F_{\mu\nu}F^{\mu\nu} + \mathcal{L}_{\text{matter}}\right]
$$

Each term has one specific job, and each carries a prefactor determined directly by the stellated octahedron.

**$R/(16\pi G)$, the Curvature Term.** This is standard general relativity. The Ricci scalar $R$ governs the shape of spacetime: how clocks tick, rulers stretch, and light bends. The prefactor $16\pi G = K^2 \cdot \pi \cdot G_{\text{eff}}$ contains the $K^2 = 16$ face-coupling channels, the solid angle per face $\pi$, and the effective gravitational constant. The full coupling hierarchy is preserved inside $G$ through the exponent $21 = f(K, +1)$, the numerator $17 = f(K, 0)$, and the denominator $13 = f(K, -1)$. The curvature term carries the topology compressed into a single constant.

**$-a_0^2/(8\pi G)\,F(y)$, the Scalar Sector.** This governs how the scalar field $\Phi$ responds to matter. The prefactor $8\pi G = 2^D \cdot \pi \cdot G_{\text{eff}}$ contains $2^D = 8$, the vertex-space cardinality of the stellated octahedron. No free functions remain. The topology fixes the prefactor, and the kinetic functional $F(y)$ is fixed by the structural levels of the polynomial.

**$-\frac{1}{4} e^{-2\Phi/c^2} F_{\mu\nu}F^{\mu\nu}$, the Electromagnetic Coupling.** Photons do not see the bare metric. They see an effective metric modified by the disformal factor $e^{-2\Phi/c^2}$. Without this term, lensing would produce only half the observed deflection. The factor of $2$ in the exponent has the same structural origin as the $2$ in $E = mc^2$: it counts the two tetrahedra. Photons must couple to the full dual tetrahedral potential, ensuring the PPN parameter $\gamma = 1$ exactly (consistent with the Cassini bound of $2.1 \pm 2.3 \times 10^{-5}$), and guaranteeing that lensing mass equals dynamical mass.

**$\mathcal{L}_{\text{matter}}$, Matter.** Ordinary matter, minimally coupled to the metric. Stars, gas, dust, everything on the right side of Einstein's equations. (Einstein, 1915) Because $\Phi$ is the metric's own Newtonian potential, $g_{00} = -(1 + 2\Phi/c^2)$, this minimal coupling is what sources $\Phi$: for a body of mass $m$, $-mc^2\sqrt{-g_{00}} \approx -mc^2 - m\Phi$, which is the $-\rho\Phi$ term of the weak field ([quasi-static proof](../../proofs/sst-quasi-static-limit/)). There is no extra coupling to a separate scalar field, and no violation of the equivalence principle.
#### The Prefactors Are the Topology

Every numerical prefactor in the action traces to the coupling polynomial evaluated at $K = 4$ and $D = 3$. The curvature term carries $16\pi G$. The scalar sector carries $8\pi G$. The electromagnetic coupling carries $1/4$. These three numbers, $16$, $8$, $4$, form a geometric sequence: $K^2$, $2^D$, $K$. Each is the polynomial's weight at its respective structural level. The ratio between consecutive prefactors is always $2$, distinguishing a single-chamber quantity from a dual-chamber quantity in the stellated octahedron.
The gravitational constant $G$ itself carries the full coupling hierarchy: the exponent $21$ (depth), the prefactor $17/13$ (coupling capacity over spatial structure), and the dimensional anchor $\hbar c/m_e^2$ (scale).
### The Scalar Sector and the Energy Functional

The heart of the scalar sector is the kinetic functional $F(y)$, where $y = |\nabla\Phi|^2/a_0^2$ is the dimensionless squared acceleration. This functional is not a phenomenological guess. It is the exact energy equivalent of the coupling polynomial, and the derivation is short enough to present in full.
#### From Polynomial to Energy Functional

The Constitutive Law page shows that the Mobius map $s(x) = (x - 1)/(x + 1)$ makes the coupling polynomial $f(K,s) = 1 + sK + K^2$ continuous in the acceleration ratio $x = |\nabla\Phi|/a_0$. Composing the polynomial with this map gives the capacity function $f(x) = (21x + 13)/(x + 1)$, and normalizing by the total range $2K = 8$ yields the constitutive law:

$$
\mu(x) = \frac{x}{x + 1}
$$

The AQUAL identity (Bekenstein and Milgrom, 1984) relates the energy functional to the constitutive law by integration. If $\mu(\sqrt{y}) = dF/dy$, then $F$ is the antiderivative:

$$
F(y) = \int_0^y \mu(\sqrt{t})\,dt
$$

Substituting $\mu(x) = x/(x + 1)$ with $x = \sqrt{t}$ and changing variables to $u = \sqrt{t}$, so that $dt = 2u\,du$:

$$
F(y) = 2\int_0^{\sqrt{y}} \frac{u^2}{u + 1}\,du = 2\int_0^{\sqrt{y}} \left(u - 1 + \frac{1}{u + 1}\right) du
$$
Evaluating:

$$
F(y) = 2\left[\frac{u^2}{2} - u + \ln(u + 1)\right]_0^{\sqrt{y}} = y - 2\sqrt{y} + 2\ln(1 + \sqrt{y})
$$
Every coefficient traces to the coupling polynomial. The leading $y$ comes from the $K^2$ face coupling. The $-2\sqrt{y}$ comes from the state dependent $sK$ flow, with the coefficient $2$ counting the two tetrahedra. The $2\ln(1 + \sqrt{y})$ comes from the $K^0 = 1$ Field Origin, again with coefficient $2$ from the dual structure. The polynomial determines $\mu$, and $\mu$ determines $F$ uniquely.
The three terms of this result correspond strictly to the three structural levels of the coupling polynomial $f(K, s) = 1 + sK + K^2$:

**$y$, the Full Interaction Level.** This is the $K^2 = 16$ term, representing the face-to-face coupling between TetA and TetB. It is quadratic in the field gradient and dominates at high accelerations where all 16 coupling channels are active.
**$-2\sqrt{y}$, the Face Propagation Level.** This is the $sK = 4$ term, representing state-dependent flow. The negative sign parallels the structural state $s = -1$, where partially occupied propagation channels represent an energy cost. The coefficient $2$ counts the two tetrahedra. At intermediate accelerations near $a_0$, this term competes with the quadratic to drive the transition between regimes.
**$2\ln(1+\sqrt{y})$, the Field Origin Level.** This is the $K^0 = 1$ term, the irreducible coupling point where both tetrahedra meet. It is logarithmic, never zero, and always present, exactly as field closure ($\det(e) \neq 0$) demands. The coefficient $2$ reflects the dual tetrahedral structure. In the deep field regime ($y \ll 1$), this term dominates, producing the amplification that flattens rotation curves.
### From Energy to Response: The Constitutive Law

The route from an energy functional to a field response is a standard operation in physics. Hooke's law states that elastic potential energy determines the restoring force via differentiation. Ohm's law dictates that dissipated power relates to current and voltage. Energy gives the dynamics, and the derivative of that energy gives the response.
Standard variational calculus (specifically the AQUAL identity established by Bekenstein and Milgrom) requires that the response function $\mu$ and the energy functional $F(y)$ be related by differentiation:

$$
\mu(\sqrt{y}) = \frac{dF}{dy}
$$

Differentiating our unique topological energy functional $F(y)$ yields the constitutive law:

$$
\mu(x) = \frac{x}{1+x}
$$

where $x = \sqrt{y} = |\nabla\Phi|/a_0$. This equation tells you exactly how the gravitational field responds to mass at every acceleration. The three terms of $F(y)$ are simply the three levels of the polynomial written in the language of energy. The constitutive law is that same polynomial normalized for coupling capacity.
### The Two Field Equations

Varying the complete action with respect to the scalar field $\Phi$ in the spherically symmetric, static limit yields two working equations. They are not independent postulates bolted together. They emerge from a single variational principle.
The first is the Poisson equation:

$$
\nabla^2\Phi = 4\pi G\rho
$$

This source equation determines the Newtonian potential, utilizing the CODATA value of $G$ which already contains the topological ratio $17/13$.
The second is the scalar field equation in its spherical, static form:

$$
g_s = \frac{g_t^2}{a_0 + g_t}
$$

This relates the source acceleration $g_s$ to the total acceleration $g_t$ governing circular orbits. At high acceleration ($g_t \gg a_0$), the denominator is dominated by $g_t$ and $g_s \to g_t$: Newtonian gravity. At low acceleration ($g_t \ll a_0$), the denominator is dominated by $a_0$ and $g_t \to \sqrt{g_s \cdot a_0}$: the deep field regime where rotation curves flatten.
Because both relations are algebraic, they form the Inverse Pipeline. This allows baryonic mass to be decoded directly from observed rotation curves without a dark matter halo, using the mass decode formula:

$$
M_{\text{dec}}(r) = \frac{rv^4}{G(a_0 r + v^2)}
$$

### Limit Checks

The action recovers established physics in the appropriate limits.

**High-acceleration ($y \gg 1$).** $F(y) \to y$. The constitutive law gives $\mu \to 1$. The scalar sector becomes indistinguishable from a minimally coupled scalar, and the full action reduces to standard general relativity plus a decoupled scalar. Gravity is strictly Newtonian.
**Low-acceleration ($y \ll 1$).** The leading contribution to $F$ is $\frac{2}{3}y^{3/2}$. This nonlinear kinetic term enforces the deep field behavior $g_t \to \sqrt{g_s \cdot a_0}$, recovering the baryonic Tully-Fisher relation $M \propto v^4$. The field amplifies weak sources.
The logarithmic term smoothly handles the crossover. There is no sharp boundary or patching of two theories.
The disformal coupling ensures $\gamma = 1$ to the precision of the Cassini bound ($2.1 \pm 2.3 \times 10^{-5}$), and the lensing deflection is the full general relativistic value $\theta = 4GM/(rc^2)$. The factor of $2$ beyond the Newtonian value, which GR predicts and observations confirm, is built into the action through the disformal exponent $-2\Phi/c^2$.
### What You Now Have

A fully covariant field theory derived strictly from geometry. Four terms in the action, each with a topological identity: curvature ($16\pi G$), scalar sector ($8\pi G$), electromagnetic coupling ($1/4$), and matter. Three structural levels in the kinetic functional $F(y) = y - 2\sqrt{y} + 2\ln(1+\sqrt{y})$. Two field equations. One topology. Zero free parameters.
The preceding pages demonstrated that the Poisson equation and the coupling polynomial are two projections of the same geometric truth. The Covariant Action is the final projection: the topology fully integrated into a relativistic framework.
The Scalar-Tensor Completion page examines the action's field equations in detail. The Bimetric Locking page shows how the same coupling polynomial, evaluated at its static skeleton, locks the five free parameters of bimetric gravity to the integer set $\{1, 0, 16, 0, 1\}$. The action you hold here and the bimetric potential derived there are projections of the same geometric object onto different energy scales.
Four terms. Three structural levels. Two field equations. One topology. Zero free parameters.

### References

Einstein, A. (1915). Die Feldgleichungen der Gravitation. Sitzungsber. Preuss. Akad. Wiss. 844.

Bekenstein, J. D. and Milgrom, M. (1984). Does the missing mass problem signal the breakdown of Newtonian gravity? Astrophys. J. 286, 7.
