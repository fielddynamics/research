# Plate 07 — Twelve-direction junction

[Atlas index](../README.md) · [Editable SVG](../figures/07-twelve-direction-junction.svg)

![Idealized vector construction](../figures/07-twelve-direction-junction.svg)

## Geometric reading
Twelve arms around a common hub appear to connect inner and outer circular registers. The end motifs have three sectors. The diagram preserves these counts and uses a single normalized outer radius; that radius is a design idealization, not a literal projection of the twelve native vectors.

## Algebraic intersection: from four active ports to twelve directions
The two-hop same-sublattice displacements are $q_{ij}=s_i-s_j$ for $i\ne j$. Their twelve values have squared norm 8 and second moment $\sum q q^T=32I$. Their projected directions along $s_1$ give two hexagons offset by $30^\circ$, with radii $R=\sqrt8$ and $r=\sqrt{8/3}$. The projected angular set becomes a regular 12-gon only after normalizing the lengths. The original lattice structure factor satisfies
$$\tau(k)=\frac{1+3\phi(k)}4,\qquad \phi=\tfrac1{12}\sum_{i\ne j}\cos(k\cdot q_{ij}).$$
This is the same $\tau$ that enters the filtered H36 dispersion $(1-r_{\rm port}s_{\rm port})^2-(s_{\rm port}-r_{\rm port})^2\tau=0$. The twelve paths are not twelve new active ports.

## New sixth-order equation
For a unit in-plane wavevector $\hat k$ at angle $\theta$ from one outer ray, write $M_m=\sum(\hat k\cdot q)^m$. Then $M_2=32$, $M_4=160$, and
$$M_6(\theta)=\frac6{32}\left[10(R^6+r^6)+(R^6-r^6)\cos(6\theta)\right].$$
The coefficient follows from the Fourier expansion of $\cos^6\theta$; both hexagons cancel harmonics 2 and 4, but their sixth harmonics have opposite signs. Therefore the projected lattice structure factor for $k=t\hat k$ expands as
$$\tau=1-t^2+\frac5{12}t^4-\frac{M_6(\theta)}{11520}t^6+O(t^8).$$
The normalized twelve-spoke angular pattern hides a genuine sixth-order anisotropy in the native metric. For equal-radius normalized rays, the sixth harmonic would cancel; the original unequal radii matter. This is a potential high-order diagnostic for continuum recruitment.

## New electromagnetic edge dictionary
Pair opposite directed paths into six oriented tetrahedral edges. Let $B$ have columns $e_i-e_j$ for $i<j$, $S$ have rows $s_i$, and define the $6\times3$ matrices
$$D=B^TS,\qquad A_{ij}=s_i\times s_j.$$
They satisfy $D^TD=A^TA=16I$, $D^TA=0$, and $BA=0$. The explicit orthogonal map $U=[D\;A]/4$ identifies the edge-space gradient sector with a polar triplet and its cycle sector with an axial triplet. Under a signed permutation of oriented edges induced by tetrahedral symmetry $R$, this map gives $U^TE_RU=\operatorname{diag}(R,\det(R)R)$. This is much stronger than the observation that there are six electromagnetic components. See [the synthesis](../SYNTHESIS.md) for the duality and Maxwell-symbol extension.

**Verification:** `test_08_tetra_edge_polar_axial_isometry`–`test_12_twelve_direction_structure_factor`, `test_17_sixfold_anisotropy_in_structure_factor`.

## Further algebra and relation to GFD

**The tetrahedron's edges and the cube's field corners are one representation [T].** Send an edge record $f$ to the multivector

$$\Phi(f)=\mathbf e+I\,\mathbf b,\qquad (\mathbf e,\mathbf b)=U^Tf,$$

on the cube's grades 1 and 2 ([Maxwell's equations on the cube](../../em/maxwell-on-the-cube/)). Three exact statements follow:

- for all 24 tetrahedral symmetries, $\Phi$ carries the signed edge action to the action on the cube's grades: $R$ on the vector part, and $\det(R)\,R$ on the bivector part read as an axial vector;
- the edge duality $\mathcal J$ is multiplication by $I$: $\Phi(\mathcal Jf)=I\,\Phi(f)$;
- the edge Maxwell symbol is the geometric product with $\mathbf k$, keeping grades 1 and 2: $\Phi(\mathcal M(\mathbf k)f)=\langle\mathbf k\,\Phi(f)\rangle_{1,2}$. The grades it drops, $\mathbf k\cdot\mathbf E$ and $\mathbf k\cdot\mathbf B$, are the Gauss and no-monopole constraints, which are the symbol's two zero directions.

**Relation to GFD.** The edge dictionary of this plate and the cube equation $(\partial_t+\nabla)F=J$ are the same structure written two ways. The six edges of a tetrahedron carry one electromagnetic field, the cube's six field corners carry the same field, and the duality and the wave operator agree. This is still kinematic: the native H36 dynamics has not been shown to produce this operator.

**Tests:** `test_07_edge_space_intertwines_all_24_symmetries`, `test_07_edge_duality_is_multiplication_by_I`, `test_07_maxwell_symbol_is_the_geometric_product_with_k`.

See [source register](../SOURCES.md) for the inherited mathematical context.


## Spatial settlement: the twelve-direction operator

The twelve directed edge differences also generate the FCC second-neighbour operator. With $T$ the spatial four-neighbour adjacency from one diamond sublattice to the other (not the normalized local Hadamard map),

$$TT^\dagger=4I+\mathcal A_{12},\qquad L_{12}=12I-\mathcal A_{12}.$$

The exact Stage VII unloaded scalar reduction is $[(d^2-16b^2)I+b^2L_{12}]O_A=df_A+bTf_B$. The lattice scale $a$ gives $L_{12}\Phi=-16a^2\nabla^2\Phi+O(a^4)$. The low-acceleration and Newtonian regimes are properties of a distinct, real-potential constitutive action. Using Proof 27's shared vacancy law on the same geometry gives

$$\frac{1}{16a^2}\sum_{w\sim v}\mu(R_{B(v,w)})(\Phi_w-\Phi_v)=4\pi G\rho_v.$$

The geometric operator is shared; the native coherent amplitude, scalar carrier frequency, and physical potential are not identified. The six-edge tangent, spectral normalization, source selection, flux cancellation, and continuum derivation are included in full in [Chapter 11, Parts E–H](11-radial-vortex-recruitment.md). See also the [original settlement study](../studies/twelve-direction-settlement/README.md).


## Algebraic investigation — Edge Hodge projectors and settlement tangent

The six-edge polar and axial maps give $P_p=DD^T/16=B^TB/4$ and $P_a=AA^T/16=I-P_p$. Thus $B^TB=4P_p$ has eigenvalues 4 and 0, each threefold. A shared scalar settlement energy depending only on the potential differences $B^Ty$ acts on the polar sector; a cycle perturbation $c$ with $Bc=0$ is orthogonal to every such difference. The gravitational scalar action therefore does not by itself specify axial circulation dynamics. This is a direct algebraic intersection with Chapter 11's gravitational equation and the six-component EM dictionary. It does not exclude nonlinear coupling to axial variables in a more complete action.

**Verification:** `test_chapter_investigations.py`, task 07. The analytical extension uses the model and geometry specified above.


## Second investigation — The gravitational tangent on the exact twelve-direction lattice

**Question.** Chapter 11 gives a conservative nonlinear gravity equation from the shared settlement energy. Can the twelve-direction junction reveal how a background field changes the response to small perturbations? This is a useful point of contact between the existing AQUAL equations and the native geometric stencil, without identifying the coherent H36 amplitude with a potential.

### 1. Linearization of the actual discrete action

On the four neighbours of a diamond cell, let $G_a\Phi=(4a)^{-1}\sum_i s_i\Phi(x+a s_i)$ (a reversal of the star changes conventions, not the quadratic symbol). The constitutive energy per stencil is $a_0^2F(|G_a\Phi|/a_0)$, with $F(R)=R^2/2-R+\ln(1+R)$ from Proof 27. At a nonzero affine background gradient $g$, write $R=|g|/a_0$. The flux Jacobian is

$$M=\mu(R)I+\frac{gg^T}{a_0^2 R(1+R)^2}.$$

Its transverse eigenvalue is $\mu=R/(1+R)$ twice and longitudinal eigenvalue $R(R+2)/(1+R)^2$ once. Variation of the discrete quadratic energy gives the positive tangent operator $G_a^*MG_a$ (negative sign for the divergence-form field equation). Unlike applying an independent scalar weight to each edge, this retains the rank-one coupling between all edge differences of a tetrahedron.

The exact complex Fourier gradient is

$$D_a(k)=\frac1{4a}\sum_i s_i e^{ia k\cdot s_i}.$$

It follows that

$$\boxed{\ell_M(k)=D_a(k)^*M D_a(k).}$$

At $M=I$ the Gram relation gives $\ell_I=(16-|\sum_i e^{ia k\cdot s_i}|^2)/(16a^2)=L_{12}(k)/(16a^2)$. Thus the Newtonian operator and the anisotropic tangent are built from the **same** four-point gradient. This is an exact identity on the effective FCC lattice, not a continuum approximation.

### 2. New fourth-order correction in a general background

Define $w=(k_y k_z,k_z k_x,k_x k_y)$ and $t_i=k_i(3|k|^2-2k_i^2)$. The third moment of the tetrahedral sign frame is nonzero only when all three indices differ. Expanding the gradient yields $D_a=ik-aw-ia^2 t/6+O(a^3|k|^4)$. As $M$ is real symmetric, odd powers in the scalar Fourier symbol vanish. Hence

$$\boxed{\ell_M(k)=k^TMk+a^2\left[w^TMw-\frac13 k^TMt\right]+O(a^4|k|^6).}$$

For $M=I$ this reduces to the earlier fourth-order cubic lattice correction. For a general background it describes the first combined constitutive and discrete anisotropy. The formula follows from the sign-frame moments, and is checked against the exact complex Fourier symbol in several directions and refinement scales. The leading term is background dependent even as $a\to0$; the lattice correction is separately suppressed by $a^2$.

![Background-dependent spatial tangent](../figures/advanced-07.svg)

### 3. Long-range response about a nonzero background

The continuum Green function for $-\nabla\cdot M\nabla$ is obtained by the coordinate change $x=M^{1/2}u$:

$$\mathcal G_M(x)=\frac{1}{4\pi\sqrt{\det M}\sqrt{x^TM^{-1}x}}.$$

For a fixed perturbative source the equipotentials are ellipsoids, with axial ratio $\sqrt{\lambda_\parallel/\lambda_\perp}=\sqrt{(R+2)/(R+1)}$. This lies between one and $\sqrt2$ in the positive-$R$ limit. The linearized formula is singular at $R=0$, where the original nonlinear equation must be used instead. The physical potential for the gravitational sign convention is the negative of this positive inverse times the appropriate source normalization. This external-field tangent is already familiar from AQUAL; the new part is its explicit finite-spacing tetrahedral symbol and correction.

### 4. Intersection with GFD

The scalar gravitational equation uses potential differences, so its tangent acts within the polar gradient space of the six-edge dictionary. Circulation modes in the local incidence kernel are not controlled by this scalar action. This does not imply that a full native action cannot couple the axial sector to gravity. In particular, deriving $M$ from H36 or Stage VII would require a physical map from the local vortex state to the work-conjugate variables of Proof 27. A scalar band-edge resolvent alone yields a linear response; the above coefficient is conditional on the existing shared settlement energy. The next native test is to calculate the *full tensor* response to a three-component external drive and compare its eigenvalues and finite-wavelength correction with the expression here. No new source identification or coupling constant has been assumed.

**Reproduce:** `test_07_tangent_and_symbol`, `test_07_external_field_green_function`, `test_07_periodic_variational_tangent`. The last test builds the gradient on an independent 125-site periodic FCC mesh, compares a plane-wave eigenvalue with the exact Fourier symbol, and checks the Hessian action against the full nonlinear flux by finite differences. Source: [Proof 27](https://github.com/fielddynamics/research/blob/main/proofs/collective-tetrad-settlement/PROOF.md), and [Chapter 11](11-radial-vortex-recruitment.md).

