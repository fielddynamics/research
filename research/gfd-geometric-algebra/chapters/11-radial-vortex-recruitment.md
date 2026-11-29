# 11 — Radial vortex recruitment: from internal flywheel to spatial response

> **Consolidated edition.** This plate is the primary reading location for the verified algebra developed in its successive research studies. The complete derivations below are retained alongside their original reproducible study files. “Low-acceleration regime” means $|\nabla\Phi|/a_0\ll1$; it is not a spatial statement about TetB. The internal chamber labels are model labels, not a claim of direct observation of TetB. The A/B lattice sublattices denote spatial neighbour classes, not TetA/TetB.

## Reading map

- Part A — Geometric foundation and original interface algebra.
- Part B — Native transit, shell propagation and nonlinear reversal.
- Part C — Self-consistent nonlinear recruitment and boundary elimination.
- Part D — Fixed inventory and screened exterior.
- Part E — Four-port geometry and the coupling polynomial.
- Part F — Native scalar band edge and long-range Green function.
- Part G — Collective gravitational settlement and AQUAL.
- Part H — Exact intersection and unresolved native-to-settlement bridge.

[Consolidated verification](../CONSOLIDATED_VERIFICATION.md) · [Model and notation dictionary](../MODEL_DICTIONARY.md)

## Part A — Geometric foundation and original interface algebra

*Geometric Algebra Atlas · Gravity Field Dynamics · Electromagnetic research · November 2026*

**Status.** [T] exact geometric and operator identities; [D] model-dependent H36 and Bloch results; [E] possible physical application. Norm is optical/model occupation, not electric charge, gravitational mass, or electromagnetic power in SI units.

![Radial vortex recruitment](../figures/13-radial-vortex-recruitment.svg)

### 1. Geometry as a question about scale

The supplied reference appears to have a central disk, circular chains along twelve radial directions and six larger outer terminal circles interleaved with shorter chains. The vector plate regularizes the angular pattern and illustratively chooses four versus three circles per arm; these counts and radii are not calibrated. The design suggests looking separately at radial extent, angular distribution and local envelope size. They should not be equated with field amplitude without a dynamical read.

The natural GFD intersection is the four-active-port diamond architecture in [Chapter 07](07-twelve-direction-junction.md), the full/filtered overlap in [spatial dynamics](https://github.com/fielddynamics/research/tree/main/research/distributed-vortex-recruitment), and the eight-ring collective read in [Chapter 10](10-eightfold-collective-flywheel.md). We will use the same coordinates, no additional lattice sites and no fitted coupling.

### 2. Why twelve directions emerge from four ports [T]

A two-step displacement returns to the same lattice sublattice:

$$q_{ij}=s_i-s_j,\qquad i\ne j.$$

These twelve directed vectors have common length $2\sqrt2$. Project along $n=s_1/\sqrt3$. Six with i,j both different from 1 have projected squared length 8; the other six have squared length $8/3$. The two regular hexagons are rotated by 30 degrees. Their radius ratio $\sqrt3$ gives a specific candidate explanation for long and short directions. It does **not** determine the ratios of the circular envelope radii. Threefold or sixfold projections must not be mistaken for twelve independent active ports.

The actual lattice structure factor contains all twelve:

$$\tau(k)=\left|\frac14\sum_i e^{ik\cdot s_i}\right|^2=\frac{1+3\phi(k)}4,\quad \phi=\frac1{12}\sum_{i\ne j}\cos(k\cdot q_{ij}).$$

It is precisely the variable in the inherited filtered dispersive equation $(1-rs)^2-(s-r)^2\tau=0$. Here r and s are the two rational port response functions of spectral frequency, not geometric radii. The exact scalar nearest-neighbour comparator has lower Laplacian branch $\lambda_-=4-4\sqrt\tau$. Hence $\lambda_-=2|k|^2+O(|k|^4)$ in sign-vector length units. The full H36 ground band has a different coefficient computed below.

### 3. Exact direct excitation of a neighbouring field [D]

Let $m=u-v/3$, $q_i=s_i\cdot z$, $\|z\|=1$, $\rho=\sqrt3/8$. The local port record from Chapter 10 decomposes into a common lateral component $m q_i$, a zero-sum lateral vector $v\ell_i$ with entries $q_j+q_i/3$, and a central record $wq_i$. The useful exact norm is

$$\|\ell_i\|^2=4-\frac43|q_i|^2.$$

This follows by expanding the square and using $\sum q_i=0$, $\sum|q_i|^2=4$. The receiving port embedding has orthonormal columns. Therefore the leading source norm of the receiving field is exactly $L_i=\|W^Tp_i\|^2$; no scalar summary or arbitrary geometric radius is substituted for this calculation.

#### Filtered interface

For $W_f=hh^T/54$, $h=(1,1,1,6)^T$, the source is

$$W_f p_i=\frac{\rho}{54}h(3m+6w)q_i.$$

Consequently,

$$\boxed{L_i^{(f)}=\rho^2\frac{39}{54^2}|3m+6w|^2|q_i|^2.}$$

The factor 39 is essential: $h^Th=39$. The inherited factor 54 remains unchanged. An entire complex hyperplane $m=-2w$ is directly dark to all four filtered ports, even with nonzero core and winding. This is an instantaneous statement; local evolution can leave that hyperplane. It is not the claim that the entire state is in the invariant dark subspace.

#### Full Flower interface

On the common lateral coordinate and centre, W sends $(m,w)$ to $((4m+w)/9,(3m+6w)/9)$. On the two lateral contrasts it acts as $-2/9$. Orthogonality yields

$$\boxed{L_i^{(F)}=\frac{\rho^2}{81}\left[\left(3|4m+w|^2+|3m+6w|^2\right)|q_i|^2+4|v|^2\left(4-\frac43|q_i|^2\right)\right].}$$

These two formulas were checked against each of the four actual 36-by-36 intercell hopping blocks for several circular and elliptic preparations and complex m,v,w. They are a native-interface result, not a proposed new field law.

### 4. New result: the recruitment preference can reverse [T/D]

Let $\Xi=3|4m+w|^2+|3m+6w|^2-16|v|^2/3$. Then the full law is affine in $|q_i|^2$:

$$L_i^{(F)}=\frac{\rho^2}{81}\left(16|v|^2+\Xi|q_i|^2\right).$$

For circular z, use the exact capacity identity $|q_i|^2=(3-(s_i\cdot C)^2)/2$ from Chapter 10. The coefficient of squared outward winding changes sign with $\Xi$. In the row-closed case m=0,

$$\Xi=39|w|^2-\frac{16}{3}|v|^2.$$

The reversal occurs exactly at

$$\boxed{|w/v|=4/\sqrt{117}\simeq0.369800.}$$

Below this ratio, the full interface initially recruits more strongly along directions of larger squared winding. Above it, the preference reverses. At the ratio the direct source norm is equal on all four ports for circular z (indeed for arbitrary unit z). In contrast, the filtered interface, whenever bright, always favours larger $|q_i|^2$, hence smaller squared winding for circular z.

The Stage VII stationary witness has $|w/v|=4/15\simeq0.266667$, below this reversal. The ratio is used here as an amplitude preparation in the Flower interface, not as a stationary Stage IX solution. This is a particularly revealing intersection of the internal flywheel and the exterior radial architecture: the preference depends on the relative loading of the core and winding channels, not solely on the geometry.

![Winding-dependent interface reversal](../figures/14-winding-recruitment-duality.svg)

### 5. A native dynamical result: two different orders of onset [D]

Consider the actual five-cell star, with the central field in the normalized row-closed, empty-core even Stage IX preparation and the four receiving cells initially empty. The linear evolution is $\Psi(t)=e^{-itH_{\star}}\Psi(0)$. Let $N_{\rm ext}$ be the total squared norm in the four receivers.

The full interface sees the lateral contrasts immediately. Summing the four exact norms gives

$$\sum_iL_i^{(F)}=\frac{\rho^2}{81}\frac{128}{3}=\frac2{81}.$$

In the filtered interface the first derivative of the receiving state vanishes. But the local Stage IX evolution gives $i\dot m=-8/9$, $i\dot w=-8/3$, so $i(3\dot m+6\dot w)=-56/3$. The leading receiving amplitude is $-t^2 H_\star^2\Psi(0)/2$. Summing the squared second derivatives gives

$$\boxed{N_{\rm ext}^{(F)}(t)=\frac2{81}t^2+O(t^3),\qquad N_{\rm ext}^{(f)}(t)=\frac{637}{2916}t^4+O(t^5).}$$

The coefficients are in the inherited dimensionless time. Exact powers of the star Hamiltonian give both coefficients, and matrix exponentials at successive time steps independently converge to them. This is not irreversible radiation; the star is conservative and can return amplitude. The point is the **different temporal order at which the same winding preparation becomes externally visible**. The filtered interface activates only after the local dynamics have populated the coherent channel. The full interface can communicate before core activation.

![Recruitment onset and angular response](../figures/15-recruitment-onset-and-angular-response.svg)

### 6. From a local source to radial spatial structure [T]

For a coherent four-port contrast the source symbol (using positive Fourier exponent here) is

$$F_z(k)=\sum_i(s_i\cdot z)e^{ik\cdot s_i}.$$

It has no monopole: $F_z(0)=0$. Its first moment is fixed by $S^TS=4I$:

$$F_z(k)=4i k\cdot z+O(|k|^2).$$

For a circular orientation, $|\hat k\cdot z|^2=[1-(\hat k\cdot C)^2]/2$. The leading coherent dipole power therefore vanishes along C and is maximal perpendicular to C. It is not spherically symmetric.

The intensity ledger behaves differently. For $I_i=|q_i|^2$, $\sum I_i=4$ and $\sum_i s_i I_i=-4(C_yC_z,C_zC_x,C_xC_y)$ in a circular state. The latter follows from the tetrahedral third moment $\sum_i s_{ix}s_{iy}s_{iz}=4$. Combining opposite chamber records doubles the monopole to 8 and cancels the first moment. Intensities are invariant under $z\mapsto\bar z$, whereas C reverses. Thus one can have a nonzero **unsigned** inventory read with zero coherent monopole, and chirality cannot be recovered from that intensity alone. None of these observations defines a conserved electric source; that is the existing matter/charge problem.

### 7. The full Bloch receiver moves with momentum [D]

The scalar-comparator argument can be advanced using the actual 72-coordinate Bloch Hamiltonian $H_B(k)$ of the two-sublattice diamond candidate. Let $g(k)$ be its normalized lowest-band eigenvector, chosen in a smooth gauge near zero, with eigenvalue $E(k)$. Take the direct source on the receiving sublattice of a fixed local A-cell preparation x:

$$f(k)=\begin{pmatrix}0\\-\sum_i e^{-ik\cdot s_i}B_i^Tx\end{pmatrix},\quad B_i=F_iWF_{i+4}^T.$$

Here W denotes either inherited interface. The quantity of interest is $a(k)=g(k)^\dagger f(k)$, not just the frozen-receiver approximation. The derivative includes motion of the receiving eigenvector:

$$\partial_j a=(\partial_j g)^\dagger f+g^\dagger\partial_j f,$$

$$\partial_jg=(E_0I-H_B(0))^+ (\partial_j H_B)g,$$

where the pseudoinverse is restricted to the complementary eigenvectors. The simple ground eigenvalue and its spectral gap justify this local calculation. We also computed the curvature by the standard second-order spectral formula, checking it against centred finite differences. Tetrahedral symmetry makes the second-order ground-band stiffness isotropic, and the derivative of the source a complex scalar times z.

| Interface | w (m=0,v=1) | D in $E(k)=E_0+D|k|^2+\cdots$ | Coefficient $a(k)/(i k\cdot z)$ to first order |
|---|---:|---:|---:|
| Filtered | 0 | 0.10509418 | 0 (to numerical precision) |
| Filtered | −4/15 | 0.10509418 | −0.03105939 |
| Full | 0 | 0.12429467 | −0.00106366 |
| Full | −4/15 | 0.12429467 | −0.03129418 |

These use the fixed $\rho$ normalization (unit norm only for w=0) and the positive-sum ground eigenvector gauge. The ground energies are −7.36307267 and −7.44232057 respectively. Changing the global phase changes the source coefficient phase, not its magnitude. A frozen receiver incorrectly misses the small full-interface empty-core contribution entirely. The numbers are model calculations, not constants of nature. The full vector derivative and the curvature tensor were checked against the actual finite-momentum eigenvectors. This calculation improves on using a scalar graph analogy alone.

### 8. What might a radial envelope look like? [D/E]

In a static band-edge *forced* response, neglecting other gapped bands and retaining only $D|k|^2$, the continuum equation is $-D\nabla^2\Phi=f_{\rm eff}$. In an ordinary three-dimensional continuum with Fourier normalization $(2\pi)^{-3}$, the unit point-source Green function is $1/(4\pi D R)$. The coherent contrast source above is dipolar: the leading field has the form $\Phi_{\rm dip}\propto z\cdot\hat R/R^2$ (sign and coefficient depend on source convention and lattice-volume normalization). Its gradient scales as $R^{-3}$. A monopole source instead has field amplitude $1/R$ and gradient $1/R^2$. Squared amplitude has different powers again. These distinctions matter if interpreting growing circular envelope sizes: a threshold radius of response, a local oscillator amplitude and physical field strength are not interchangeable.

A truly localized mode at its **own** frequency need not drive the bottom band at all; a static band-edge forced calculation is a different boundary-value problem. The direct-source calculation above uses a fixed preparation, not a self-consistent charged object. To derive a Coulombic far field, the signed conserved source in the Maxwell–SST sector must be identified and its nonzero monopole derived, not inserted by reinterpreting squared norm. The existing chamber-odd optical occupation is not conserved under H36, as the [matter–vortex–charge note](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md) shows. An unsigned intensity monopole is not a substitute for electric charge.

### 9. Synthesis and next algebra

The new exact bridge from Chapter 10 to Chapter 11 is the pair of native-interface source norms and the winding complement identity. Together they show that internal circulation, core loading, phase cancellation and external excitation are linked. The two inherited interfaces select different channels, and the core/winding ratio controls whether the full-port angular preference reverses. The spatial Bloch calculation then reveals which source multipoles are present near the lowest band. This gives a concrete route toward a vortex-generated external field without presupposing its physical functional form.

The next calculations should be: (1) solve the self-consistent nonlinear stationary state plus its exterior on a large diamond patch, using the inherited nonlinear feedback rather than an invented fixed source; (2) continue the full/filtered kernel continuously and map the pole residues at the actual stationary frequency; (3) determine whether a conserved dressed charge register supplies a monopole while keeping the circulation read axial; (4) calculate angular envelope level sets from the Green function rather than assigning the illustrated circle radii to lattice distances; and (5) connect the resulting source and boundary susceptibility to the recursive registration functional of Proof 26. The gradient/axial edge basis of Chapter 07 gives an explicit language for comparing these responses against Maxwell, without assuming Maxwell propagation is already derived from H36.

### Further algebra and relation to GFD

**The twelve directions are the cube's edge neighbours [T].** In GFD's tiling by identical cubes (corners at odd coordinates, centres at even), the twelve two-step displacements $q_{ij}=s_i-s_j$ are exactly the centres of the twelve cubes that share an edge with a given cube. The path is out to a shared corner along $s_i$ and in to the neighbour's centre along $-s_j$.

**Only those twelve meet the cube chamber to chamber [T].** Classify each of the 26 neighbours by the corners it shares, and by whether each shared corner belongs to the same chamber for both cubes:

| Neighbour | Number | Shared corners | Chambers at contact |
|---|---|---|---|
| shares an edge | 12 | 2 | one TetA–TetA and one TetB–TetB: matched |
| shares a face | 6 | 4 | all TetA–TetB: reversed |
| shares a corner | 8 | 1 | TetA–TetB: reversed |

Each of a cube's four TetA corners is shared, chamber-matched, with exactly three edge neighbours, so $12=4\times3$, the ordered pairs of the four active directions.

**Relation to GFD.** The framework holds that each stellated octahedron has twelve neighbours, of which four are active. This offers a candidate exact reading of that statement: the twelve chamber-matched neighbours, reached through the four active directions. The contact table is exact; the identification with the framework's twelve is a reading.

**The source beyond its dipole [T].** Expanding the coherent four-port source one order further,

$$F_z(\mathbf k)=4i\,\mathbf k\cdot z-4\left(z_xk_yk_z+z_yk_zk_x+z_zk_xk_y\right)+O(k^3).$$

It has no monopole and a dipole, and its next term is the tetrahedral tensor of [Plate 10](10-eightfold-collective-flywheel.md). That term is the cell's signature, the first place its field departs from a spherical source. A Coulomb monopole still needs a conserved signed source, as above.

**Tests:** `test_11_twelve_directions_are_the_edge_neighbours`, `test_11_contact_chambers_of_the_26_neighbours`, `test_11_source_second_order_is_the_tetrahedral_tensor`.

### 10. Reproduction and provenance

`flywheel_recruitment.py` implements the two inherited reduced matrices, the actual Flower source maps, the five-cell evolution, and the Bloch derivative. `test_flywheel_recruitment.py` compares the identities to native blocks and independent finite differences. `draw_flywheel_recruitment.py` produces the editable plates and two scientific figures. Execute from the atlas root:

```bash
OPENBLAS_NUM_THREADS=1 python -m pytest -q test_flywheel_recruitment.py
OPENBLAS_NUM_THREADS=1 python draw_flywheel_recruitment.py
```

The original Stage VII proof and full covariant SST proofs were not rerun. The results are additive to the atlas, and all calculations use dimensionless model units. The two supplied designs are used solely as geometric research prompts. See [sources](../SOURCES.md) and [verification](../VERIFICATION.md).


---

## Part B — Native transit, shell propagation and nonlinear reversal

*Source study: [11-radial-vortex-recruitment.md](../studies/collective-flywheel-and-recruitment/11-radial-vortex-recruitment.md). Original verification and numerical data are retained in that study directory. Earlier research agendas are historical; see the final synthesis for unresolved questions.*

*Gravity Field Dynamics · Collective algebraic investigation II · November 2026*

**Scope.** Exact geometry and Hamiltonian identities [T], specified model deductions [D], numerical branch continuation [N], physical interpretation [O]. The goal is to investigate how a collective vortex can excite an extended lattice using the inherited interactions, not to assign a new radial force law to the design.

![Radial vortex recruitment](../studies/collective-flywheel-and-recruitment/figures/13-radial-vortex-recruitment.svg)

The visual geometry suggests six long chains alternating with six shorter ones around a central region. This is an angular analogy to the twelve second-neighbour displacements. In the actual axial projection the directions lie on two hexagons of radii ratio $\sqrt3$. No radial scale is extracted from the drawing. The physical electric-field interpretation requires a conserved signed source; the calculations below instead describe native wave amplitudes and source norms.

### 1. Four initial directions generate twelve second-neighbour routes [T]

Use the same canonical tetrahedron S and diamond bipartite convention as [Chapter 10](../studies/collective-flywheel-and-recruitment/10-eightfold-collective-flywheel.md). A root on sublattice A has four B neighbours at $-s_i$. A nonreturning second hop goes to $-s_i+s_j$, $j\ne i$. The twelve vectors are all distinct. There are six unoriented pairs. In particular $K(K-1)=12$ for K=4, but these are routes involving two cells, not twelve new active ports.

Their structure factor is already encoded in the previous filtered Bloch dispersion:

$$\tau(k)=\left|\tfrac14\sum_i e^{ik\cdot s_i}\right|^2=\tfrac14(1+3\phi(k)),\quad \phi=\tfrac1{12}\sum_{i\ne j}\cos[k\cdot(s_i-s_j)].$$

This is the same difference frame that yields the incidence Gram $4I-J$ in the GFD coupling algebra. Unlike merely counting routes, we now derive the operator and time order at which they actually communicate.

### 2. The native intermediate field has a transit bottleneck [T/D]

Let $F_i$ be the four-column embedding of port i on one side of H36. The tile records of distinct ports are disjoint. The opposite-side embeddings are $F_{i+4}$. In the native integer H36, for distinct ports on the same side,

$$F_j^TF_i=0,\quad F_j^THF_i=0,\qquad K_{ji}=F_j^TH^2F_i\ne0.$$

This holds for all twelve ordered pairs on either side. A new exact formula is obtained by assigning the three lateral coordinates their original labels, leaving c as the central coordinate:

$$\boxed{K_{ji}=\sum_{\ell\notin\{i,j\}}(e_\ell^{(j)}+e_c)(e_\ell^{(i)}+e_c)^T.}$$

There are precisely two complementary labels. For i=0,j=1 (zero-based; lateral labels in increasing order) the block is

$$K_{10}=\begin{pmatrix}0&0&0&0\\0&1&0&1\\0&0&1&1\\0&1&1&2\end{pmatrix}.$$

It has rank two. The two terms represent internal two-bond paths on the existing geometry. This is a substantive algebraic role for the four coupled face labels: changing direction at an intermediate field object uses the two remaining labels. It is not a literal two-step external clock. All 24 native blocks have been independently compared entry by entry to this formula.

### 3. The two interfaces select different transit channels [T]

The original Flower overlap is

$$W=\tfrac19\begin{pmatrix}0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6\end{pmatrix},\qquad W_f=hh^T/54,\quad h=(1,1,1,6)^T.$$

(The four-port vector h here is not the three-amplitude read row of Chapter 10.) The effective two-hop channel block is $WK_{ji}W$. Let the two columns be $v_1=W(e_\ell+e_c)$, $v_2=W(e_{\ell'}+e_c)$. Their Gram is

$$V^TV=\tfrac1{81}\begin{pmatrix}68&64\\64&68\end{pmatrix}.$$

Input and output blocks differ by port-label permutations, so the singular values of the full transit are exactly

$$\boxed{\sigma_+=44/27,\qquad \sigma_-=4/81.}$$

The common combination of complementary paths is 33 times stronger in amplitude than their difference in this leading block. The filtered interface removes the latter channel, since $h^T K_{ji}h=98$ and

$$\boxed{W_f K_{ji}W_f=(98/54) W_f.}$$

The normalization matters: these are Taylor/resolvent coefficients, not transmission probabilities or a standalone lossless scattering matrix. A coefficient greater than one is not a violation of conservation of the full Hermitian evolution. Both interface choices are inherited model alternatives, not physical branch selection.

### 4. Independent confirmation from the existing spectral response [T]

The prior spatial algebra gave the same-side filtered port resolvent $\mathcal A(z)=r(z)I+[s(z)-r(z)]J/4$ (z here is frequency). A large-z expansion for distinct ports gives

$$\boxed{\frac{s(z)-r(z)}4=\frac{49}{27z^3}-\frac{385}{27z^4}+O(z^{-5}).}$$

This follows independently by expanding the rational functions in `spatial_algebra.py`. In the original matrix resolvent, the first coefficients are $P_j^TP_i$, $P_j^THP_i$, $P_j^TH^2P_i$, with $P_i=F_i h/\sqrt{54}$. The first two vanish and the third is 98/54=49/27. The next coefficient is -770/54=-385/27. The rational boundary response and direct native path counting therefore encode the same internal transit delay. This is the intersection with recursive Schur elimination in Proof 26: a boundary operator retains dynamic information lost by replacing it with a static scalar coupling.

### 5. From local delay to a radial shell expansion [T/D]

Write $\mathbb H$ for the full diamond network of H36 cells with reciprocal intercell hopping $-F_iWF_{i+4}^T$. For a root-supported initial state x,

$$\Psi(t)=\sum_{p\ge0}\frac{(-it)^p}{p!}\mathbb H^p\Psi(0).$$

To reach a cell at graph distance d, a shortest nonbacktracking path requires d intercell hops and two internal steps at each of the d-1 intermediate cells. A backtracking hop returns through the same port and cannot shorten the required distinct-port transitions along the reduced path. Therefore the first possible arrival exponent is $p_d=3d-2$. This is a lower bound; cancellation can raise it. If the root launch moments vanish through order $\ell-1$, the first possible exponent increases to $p_d+\ell$. The three collective preparations of Chapter 10 have $\ell=0,1,2$ in the filtered interface. In the full interface all three are initially bright.

The actual first-arrival vector can be calculated by multiplying the intercell blocks along every shortest path, inserting $H^2$ at each intermediate cell and $H^\ell$ at the source, and summing coherently. The tests compare that independent recursion with the powers of the full sparse matrix on an 83-cell ball (shell populations 1,4,12,24,42). The lower-bound orders are attained in each *aggregate shell* for these preparations:

| Shell | Bright power of t in norm² | Filtered row-closed | Filtered double-dark |
|---:|---:|---:|---:|
| 1 | 2 | 4 | 6 |
| 2 | 8 | 10 | 12 |
| 3 | 14 | 16 | 18 |
| 4 | 20 | 22 | 24 |

![Native shell onset orders](../studies/collective-flywheel-and-recruitment/figures/multishell-onset.svg)

This is a new dynamical distinction from graph distance alone. The twelve second-neighbour shell has a leading norm-squared exponent of eight for a bright launch, not four as in a scalar nearest-neighbour adjacency model. It results from the geometry *and* the internal H36 hopping. Sparse time evolution independently converges to the three second-shell coefficients. This is an early-time Taylor law, not a strict finite-speed light cone, propagation velocity, or three physical clock ticks per hop. At later times all higher paths contribute.

### 6. Geometric interference can be factored out exactly for filtered paths [T/D]

Define the four source factors $a_i=h^TF_i^TH^\ell x$. For a target cell v and its arrival port j, let the integer $n_{vji}$ count shortest paths launched through i and ending through j. Then the first possible shell vector is

$$\boxed{Y_{v}^{(d)}=(-1)^d\frac{(49/27)^{d-1}}{54}\sum_j F_{j+4\sigma(v)}h\sum_i n_{vji}a_i.}$$

Here $\sigma(v)$ is the sublattice (0 for A and 1 for B). This is the unscaled coefficient of $\mathbb H^{p_d+\ell}$, before the Taylor factorial. The proof is induction: each new change of port contributes exactly 49/27 by Section 3, leaving the geometric path count. Output port embeddings have disjoint support. If T_d has rows $n_{vj:}$, the leading shell squared norm is therefore

$$\boxed{N_d(t)=\frac{39(49/27)^{2d-2}}{54^2[(3d-2+\ell)!]^2}\ a^\dagger T_d^TT_d a\ t^{2(3d-2+\ell)}+O(t^{2(3d-2+\ell)+1}).}$$

This is a factored radial recruitment law, derived from the native graph rather than fitting an assumed envelope. It cleanly separates the microscopic transfer coefficient, temporal order, route geometry and preparation. It remains valid for zero leading coefficient, in which case the actual arrival order is higher.

#### The path Gram is another four-port common/contrast operator

By tetrahedral permutation symmetry $T_d^TT_d=A_d I+B_dJ$. A 147-cell ball gives the following exact integer values through five shells:

| d | Cells | A_d (contrast) | B_d | A_d+4B_d (common) |
|---:|---:|---:|---:|---:|
| 1 | 4 | 1 | 0 | 1 |
| 2 | 12 | 3 | 0 | 3 |
| 3 | 24 | 9 | 0 | 9 |
| 4 | 42 | 17 | 4 | 33 |
| 5 | 64 | 61 | 14 | 117 |

![Coherent path interference](../studies/collective-flywheel-and-recruitment/figures/path-interference.svg)

The first three shells do not mix different launch directions at the same arrival port in this shortest-path read. At the fourth and fifth shells the off-diagonal count is nonzero. A common launch and a contrast launch with the same four-vector norm then recruit different total leading shell norm, because distinct routes interfere. The collective flywheel contrast has $\sum_i a_i=0$ and sees only A_d. For instance, the loaded bright filtered preparation has shell-1 coefficient 0.0062530063 and shell-2 coefficient 0.0001072636; the latter equals the former times $3(49/27)^2/(4!)^2$. The integer Gram was computed from all shortest paths; its lift was checked for every target through five shells for three preparations, not only one visually appealing route. Shell counts are not the same as the recursive Triforce address counts or inventory records. In particular the fourth graph shell has 42 cells and the fifth 64; this does not identify them with Proof 26's ledger.

### 7. Nonlinear branch: does the recruitment reversal survive the existing self-consistency? [N/D]

The previous atlas derived for a trial collective state the full-interface angular coefficient

$$\Xi=3|4m+w|^2+|3m+6w|^2-\tfrac{16}{3}|v|^2.$$

The per-port squared launch is $\rho^2[16|v|^2+\Xi |q_i|^2]/81$. At m=0, the zero is $|w/v|=4/\sqrt{117}$. But holding m=0 while varying w does not follow the actual nonlinear branch. We therefore continue the inherited Stage VII nonlinear model, separately from H36.

The original reduced family is $M_7(g)=M_7-C_7+g C_7$ with

$$M_7=\begin{pmatrix}-2&1/2&-2\\-1/2&1&-1\\-5&-1&-89/10\end{pmatrix},\qquad C_7=\begin{pmatrix}0&-1/2&0\\-1/2&0&-1\\1&-3&1\end{pmatrix}.$$

The metric is $G=[[3,-1,0],[-1,3,0],[0,0,1]]$. For normalized eigenvector x in that metric, $\chi_x=x^TGC_7x/2$; the nonlinear gain at inherited scale t=1 is $g=2\chi/(\chi_*+|\chi|)$ with $\chi_*=59/308$. On the positive-gain branch, the required norm is $n=\chi_*g/[(2-g)\chi_x]$. Continue the largest-eigenvalue branch and discard no data: a negative required norm marks absence of a physical state in that branch prescription. Evaluate $\Xi$ on its eigenvector (global normalization does not affect its sign). A scan of 191 gains and a bracketed root give:

| Quantity | At angular reversal |
|---|---:|
| Gain g | 1.346462889394 |
| Required branch norm | 1.340901454019 |
| Frequency | 1.268295291002 |
| u | 0.19121700 |
| v | 0.59802050 |
| w | -0.21476966 |
| Reduced maximum growth-rate squared | -4.472984490887 |

![Nonlinear branch crossing](../studies/collective-flywheel-and-recruitment/figures/nonlinear-recruitment-crossing.svg)

This crossing is not the earlier artificial row-closed loading threshold. Here m is nonzero, all three coefficients co-vary and the original nonlinear gain is self-consistent in the isolated Stage VII model. The signs of the actual full-interface launch powers on either side of the crossing were verified using the inherited port blocks. The original 33-coordinate RHS was checked against $-i\omega\psi$ on the three branch states around the crossing. The negative reduced growth-rate square is a property of the inherited restricted linearization, not full spectral or nonlinear stability. The same-state interface evaluation uses the geometric embedding in H36, not a fully coupled Stage VII/IX stationary solution. No intercell nonlinear energy has been derived. This is a new exploratory connection between internal self-consistency and the external source anisotropy, not a new physical constant.

### 8. What this says about the proposed radial electric vortex

The previous band-edge calculation established a coherent contrast source with zero monopole, $F_z(k)=4ik\cdot z+O(k^2)$, and a dipole-like forced response near the scalar band edge. The new shell expansion instead describes transient free evolution; it must not be identified with the static band-edge response or physical electric field. The difference between them is important: internal circulation may recruit other fields without a net signed electric source, and geometric spreading of norm need not equal Coulomb's law. The separate excess-register model in [matter, vortex and charge](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md) has a conserved charge under its own symmetry premises; H36's optical chamber difference is not generally conserved. A nonzero conserved physical monopole, source normalization and self-consistent exterior solution still need to be found.

There is also a distinction between four-port response, 12 directed second-neighbour paths and the 64-address recursive read: the former are spatial graph operators, the latter is an address algebra. Proof 26 provides the closure and boundary accounting language, not a proof of their identification. The common/contrast path Gram is an additional candidate mathematical object for connecting these sectors. Its coefficients are derived from integer paths; the 49/27 transit gain and the 33 amplitude ratio are not identified with the coupling polynomial or fine-structure constant.

### 9. Next research arising from these equations

Derive a recurrence or generating function for the integer path Gram beyond five shells, and study its asymptotic common/contrast ratio. Extend the full rank-two route algebra to arbitrary path products rather than projecting to a scalar. Continue the entire self-consistent nonlinear state on an increasing lattice domain, using an explicit conservative intercell action and frequency-dependent boundary elimination; compute residuals and stability without introducing an external source. Investigate whether a conserved signed charge can coexist with the compact cycle states and extended recruitment. Compare the joint intensity/current orientation read with the native six-edge polar/axial Maxwell comparator. These are research questions, not preselected outcomes.

### 10. Reproduction

The two tasks share `collective_algebra.py`, `test_collective_algebra.py`, `generate_findings.py` and the unchanged earlier atlas implementation. The Stage VII nonlinear helper is copied from the earlier exploratory library; it is separately transcribed from the inherited core model. Four result CSVs contain every shell coefficient, integer path Gram and the branch scan. Execute the commands in [README](../studies/collective-flywheel-and-recruitment/README.md). No upstream numbered proofs are modified or rerun.


---

## Part C — Self-consistent nonlinear recruitment and boundary elimination

*Source study: [13-radial-recruitment-self-consistent-lattice.md](../studies/collective-flywheel-and-recruitment/13-radial-recruitment-self-consistent-lattice.md). Original verification and numerical data are retained in that study directory. Earlier research agendas are historical; see the final synthesis for unresolved questions.*

*Task II · Continuation of [Chapter 11](../studies/collective-flywheel-and-recruitment/11-radial-vortex-recruitment.md) and [Task I](../studies/collective-flywheel-and-recruitment/12-eightfold-flywheel-stability-and-branch-selection.md) · November 2026*

**Question.** Can a localized flywheel and its neighbours solve one stationary equation, rather than treating a prescribed flywheel as a source? Can we derive the propagation operator of the unloaded surrounding field? The original GFD repository has not yet selected a nonlinear intercell action. This chapter explicitly introduces and tests one conservative candidate; it does not claim that the physical field must select it.

![Radial recruitment geometry](../studies/collective-flywheel-and-recruitment/figures/13-radial-vortex-recruitment.svg)

### 1. Define one consistent candidate, do not merge incompatible models

Use the original Stage VII 33-coordinate H0,V in **every cell**, with its original gain law. The native Stage IX Flower matrices specify the candidate intercell interaction, but not its onsite Hamiltonian. Map the apex-indexed port i to the three ring coordinates $X^\pm_{ij}$ (j distinct from i) and base $y_i^\pm$. The map is an isometry of the 32 tile coordinates and scalar Origin. Replacing the Stage VII bond weights by -1 reproduces every entry of the 33-coordinate part of Stage IX, independently verified by triangle-incidence reconstruction. This catches a subtle indexing trap: the apex ring is not the original-face group with opposite-chamber base.

With $E$ the inherited reciprocal intercell hopping, choose the real energy

$$\mathcal H(\Psi)=\sum_v E_{VII}(\psi_v)+\eta\Psi^\dagger E\Psi,$$

where $\eta$ controls the interface coupling, from zero to one. The nonlinear action and its use across the entire lattice are **new model premises**, no new local gain or fitted coefficient is introduced. Its equation is

$$i\dot\psi_v=(H_0+g(\chi_v)V)\psi_v+\eta\sum_w E_{vw}\psi_w,\quad\chi_v=\psi_v^\dagger V\psi_v/2.$$

Norm and total energy are conserved; local energy need not be constant. The tests independently differentiate the energy and check the instantaneous norm and energy derivatives. There is no imposed external drive, absorber, or imposed neighbour amplitude. In the present continuation the root gain is fixed, not the total norm. The comparison of interfaces is therefore at equal root χ, not equal total mass or energy.

### 2. Stationary self-consistency and boundary operator

A stationary field is $\Psi(t)=e^{-i\omega t}p$ with

$$[H_0^{\oplus}+\operatorname{diag}_v(g_v V)+\eta E]p=\omega p,\qquad g_v=g(p_v^\dagger Vp_v/2).$$

We fix root gain at the previous isolated anisotropy crossing $g_*=1.346462889394$. For a candidate gain vector, solve the Hermitian eigenproblem in the C3 character of the body-diagonal circular seed, tracking the eigenvector by overlap. Scale its total amplitude so the root χ equals $\chi_*g_* /(2-g_*)$. Update **every** other gain from its own cell state. Under-relax the update until the fixed-point residual is small. The symmetry reduction is a computational branch selection, not a requirement imposed on nature. Verify the final eigen-equation in the full unprojected state and the gain equations separately.

For independent verification partition the converged frozen operator into root A, exterior D and coupling C. The exact block equations (at frequencies outside the spectrum of D) are

$$p_{ext}=(\omega I-D)^{-1}Cp_0,$$
$$\boxed{[A+C^T(\omega I-D)^{-1}C]p_0=\omega p_0.}$$

This is an exact Schur elimination of the **self-consistent solution's** operator; it is not by itself a linear solution of the nonlinear problem. The exterior D depends on the same stationary p. This directly intersects the boundary accounting language of [Proof 26](https://github.com/fielddynamics/research/tree/main/proofs/recursive-field-closure-response). The self-energy's derivative at fixed D is $-C^T(\omega I-D)^{-2}C$, whose negative quadratic form is the exterior norm for given root state. Differentiating along the nonlinear branch also differentiates D. The boundary response therefore accounts for external occupation without assuming the same relationship for changing gains or physical mass.

### 3. Exact unloaded background band edge

For $g=0$ the isolated Stage VII cell consists of eight uncoupled lateral triangles with bases, and a shared scalar Origin. Separate each lateral triple into its two zero-sum differences and normalized common coordinate. The difference coordinates have eigenvalue 1, and do not couple to the scalar Origin. Each remaining ring has the exact two-coordinate block

$$L_r=\begin{pmatrix}-2&-2\sqrt3\\-2\sqrt3&-99/10\end{pmatrix},\qquad c=(0,-1)^T.$$

The full Flower interaction on the difference sector is $-2/9$ and on the common/base sector is

$$W_s=\frac19\begin{pmatrix}4&\sqrt3\\\sqrt3&6\end{pmatrix}>0.$$

The filtered interaction annihilates the difference sector and is $W_f=hh^T/54$ with $h=(\sqrt3,6)^T$ on the common/base sector. The connected active difference coordinates are isolated dimers with eigenvalues $1\pm2\eta/9$ (full) or 1 (filtered). There are also inactive difference coordinates at 1. These are mathematical modes of the unloaded model, not particles.

For each edge the inequality $2|x^\dagger Wy|\le x^\dagger|W|x+y^\dagger|W|y$ bounds the hopping quadratic form. The four active ports are disjoint. The unloaded upper spectral edge is therefore bounded by

$$\Lambda(\eta)=\lambda_{max}\left(H_0+\eta\sum_{i=1}^4P_i|W|P_i^T\right).$$

This bound is **attained at zero Bloch momentum**: H0 preserves both the difference and common/base/Origin sectors; W has uniform sign in each sector. Exchange the two chambers to identify the two sublattices, choose the relative sign that makes the edge form positive, and put the local maximizing eigenvector in both sublattices. The maximizing sector is one of the two invariant sectors, so the inequality is saturated. The full H66 Bloch spectra confirm the bound and equality, including random momenta. At η=1 the exact upper edges (numerically evaluated from the small Hermitian matrix) are 1.135251520047 (filtered) and 11/9 (full). The latter equals the difference-dimer edge. This is a genuine background spectral criterion, not a fit to the solution frequency.

### 4. Exact scalar spatial equation in the unloaded exterior

This is a further connection to the earlier four-port structure factor. Eliminate the ring/base coordinates **before** approximating the continuum. Set $Z=\omega I_2-L_r$ and

$$\delta=c^TZ^{-1}c,\qquad p_\pm=c^T(Z\pm\eta W_s)^{-1}c,$$
$$a=(p_++p_-)/2,\quad b=(p_+-p_-)/2,\quad d=\omega-4\delta-4a.$$

For the filtered case substitute Wf for Ws. Four inactive rings contribute $4\delta$ to the Origin self-response; each active dimer contributes a to the same Origin and b to the adjacent Origin. Therefore the exact unloaded spatial equation, off internal poles, is

$$\boxed{d(\omega)O_v=b(\omega)\sum_{w\sim v}O_w.}$$

On the two-sublattice Bloch cell, the reduced determinant is

$$d^2-16b^2\tau(k),\qquad \tau(k)=\left|\tfrac14\sum_i e^{ik\cdot s_i}\right|^2.$$

The tests independently eliminate 64 internal coordinates from the complete H66 Bloch operator and compare the resulting two-by-two matrix, at multiple frequencies, momenta and both interfaces. The earlier structure factor reappears, now through a different onsite model. This is not Maxwell's equation.

#### An exact filtered transmission zero

The filtered matrix is rank one. The scalar-to-filtered-port overlap has a cancellation:

$$h^TZ^{-1}c=-\frac{6(\omega+1)}{\det Z}.$$

Define $D_\pm=\det(Z\pm\eta W)$ with W in the appropriate two-coordinate representation. Direct symbolic calculation yields

$$\boxed{b_f=-\frac{2\eta(\omega+1)^2}{3D_+D_-}}$$

and

$$\boxed{b_s=-\frac{2\eta[81(\omega+1)^2+567-14\eta^2]}{243D_+D_-}.}$$

For $0<\eta\le1$ the filtered transfer has a double zero at -1 (the denominators are nonzero there); the full transfer has no real numerator zero. This is a distinct calculation from the earlier H36 cross-face zero, but the same frequency appears. The filtered zero arises from destructive cancellation in the ring/base port projection; its recurrence across two different inherited models warrants further investigation. It is not a physical frequency until a clock and calibration are derived.

For frequencies with $|4b/d|<1$, the unloaded scalar inverse has an absolutely convergent walk expansion $d^{-1}\sum_{n\ge0}(b/d)^n A_{diamond}^n$. Its amplitude from a compact source to a cell at distance l is bounded by $|d|^{-1}|4b/d|^l/(1-|4b/d|)$ times the source's norm (operator-norm bound on the tail beyond distance l). This describes the exactly unloaded linear problem; it is not a uniform exponential bound on the nonlinear continuation. At the two final stationary frequencies the ratios are about 0.11372 (filtered) and 0.19422 (full), consistent with different tail recruitment strengths. Nonzero neighbour gains are explicitly retained in the stationary calculations below.

### 5. Weak-coupling algebra: independently predict the first exterior response

Let u be the isolated normalized root eigenvector (selected character), with ω0 its frequency. Define $R_0=(\omega_0 I-H_0)^{-1}$ and $a_i=-P_{i+4}WP_i^Tu$. For a smooth localized branch at fixed root gain, first-order perturbation gives $p_{ext,i}/\sqrt{N_0}=\eta R_0a_i+O(\eta^2)$. Exterior gain is quadratic in the small field. The bipartite sign transformation maps η to -η and preserves gain and norm. On a smooth simple branch the frequency and exterior fraction are even in η, so

$$\omega=\omega_0+\eta^2\sum_i a_i^\dagger R_0a_i+O(\eta^4),$$
$$N_{ext}/N=\eta^2\sum_i\|R_0a_i\|^2+O(\eta^4).$$

Both coefficients were computed from the isolated-cell inverse, independently of the nonlinear lattice solver:

| Interface | Frequency-shift coefficient | Exterior-fraction coefficient |
|---|---:|---:|
| Filtered | 0.001408500804 | 0.003162215310 |
| Full | 0.089124359562 | 0.329917939783 |

Finite-coupling calculations at η=0.02 and 0.01 converge to both coefficients. The large full-interface effect is compatible with access to the lateral difference sector near ω=1. The filtered kernel removes that sector. This explains why the two recruitment mechanisms differ already at small coupling; no physical gain calibration is fitted.

### 6. Nonlinear continuation to full coupling [numerical]

![Stationary continuation](../studies/collective-flywheel-and-recruitment/figures/stationary-network-branch.svg)

Run the branch at η=0.1,0.2,…,1 on a 41-cell open ball and enlarge the η=1 solution to 83 and 147 cells. Every cell has its local gain determined self-consistently. The chosen fixed root χ is identical between interfaces; total norm changes. Direct isolated-seed solves at full coupling initially failed for the full interface (lost branch overlap/positive root susceptibility). Tracking the solution in small coupling increments resolved the failure. The iterative eigensolver also encountered a nonconverged auxiliary Ritz vector; it was changed to request three nearby vectors with a larger Krylov subspace, and full residual checks were retained. Failure is not evidence of nonexistence.

| Quantity at η=1, 147 cells | Filtered | Full |
|---|---:|---:|
| Frequency | 1.269706181009 | 1.327041974708 |
| Total norm | 1.340313278077 | 1.516622827950 |
| Exterior norm fraction | 0.003164404041 | 0.119772592034 |
| Unloaded upper spectral edge | 1.135251520047 | 1.222222222222 |
| Full finite residual / norm | 4.6e-15 | 9.9e-13 |
| Exterior Schur residual / norm | 4.8e-15 | 1.1e-12 |
| Maximum absolute exterior gain | 0.000214472 | 0.000320989 |

The stationary frequency stays above the unloaded upper edge along the sampled branches. This supplies a spectral mechanism for localization in the candidate model. A difference in exterior norm fraction is not a difference in physical charge or a proof of radial Coulomb scaling. The outer state is strongly concentrated in the first shell.

### 7. Check the exterior rather than just the finite solver

![Tail convergence](../studies/collective-flywheel-and-recruitment/figures/stationary-tail-convergence.svg)

Pad each converged finite state with a complete additional shell of zero amplitudes. Because every interaction is nearest-neighbour, the padded residual equals the residual of the zero-extended state on the infinite graph, with no untested nonzero terms beyond the padding. It is not a proof of a nearby exact infinite-lattice solution, but is stronger than testing only the equations inside the finite boundary.

| Solved radius / cells | Filtered exterior residual | Full exterior residual |
|---|---:|---:|
| 3 / 41 | 1.0131e-5 | 2.5188e-5 |
| 4 / 83 | 5.4755e-7 | 2.3419e-6 |
| 5 / 147 | 2.6899e-8 | 1.9772e-7 |

Full nonlinear Jacobian spectra on **five-cell** patches at η=0.1,0.5,1 show no detected positive real eigenvalue above 5e-8 (the neutral numerical scale). The entire 147-cell state's dynamical stability has not been established. The stored complex state arrays permit independent eigen-equation checks. No physical mass, electrical monopole, physical time or numerical physical constants were inferred.

### 8. What to investigate next

1. Full spatial stability beyond five cells, in every symmetry sector, using a sparse Hamiltonian eigensolver; locate possible long-wavelength instabilities.
2. Continue at fixed total norm as well as fixed root gain and examine multiple stationary states and turning points. The two interface branches currently have unequal total norm.
3. Derive a genuine conserved signed electric source and distinguish its spatial response from the coherent scalar Green response above. The present compact envelope is not a Coulomb field.
4. Investigate the -1 cancellation across other inherited weights and the native paired-face H36 transfer, then connect to a measured clock if one emerges.
5. A rigorous infinite-lattice continuation would require a quantitative inverse/Jacobian bound modulo neutral symmetries. The observed residual convergence alone does not supply it.

### 9. Reproduction

`continuation.py` implements the explicit candidate, `test_continuation.py` checks full-state derivatives, background spectrum, scalar decimation, symbolic transmission factors, weak-coupling predictions, gain self-consistency, Schur elimination and padding. `generate_continuation.py` writes [branch data](../studies/collective-flywheel-and-recruitment/results/nonlinear-network-continuation.csv), [shell populations](../studies/collective-flywheel-and-recruitment/results/nonlinear-shell-norms.csv), [small-patch stability](../studies/collective-flywheel-and-recruitment/results/network-small-patch-stability.csv), saved state arrays and plots. The preceding chapter and earlier studies remain unchanged. See [audit](../studies/collective-flywheel-and-recruitment/CONTINUATION_VERIFICATION.md).


---

## Part D — Fixed inventory and screened exterior

*Source study: [15-radial-recruitment-fixed-inventory-and-screened-exterior.md](../studies/collective-flywheel-and-recruitment/15-radial-recruitment-fixed-inventory-and-screened-exterior.md). Original verification and numerical data are retained in that study directory. Earlier research agendas are historical; see the final synthesis for unresolved questions.*

*Task B · continuation of [Chapter 13](../studies/collective-flywheel-and-recruitment/13-radial-recruitment-self-consistent-lattice.md).* Same candidate conservative Stage VII network, same apex-indexed ports and inherited interfaces. The intercell action is a research premise. All quantities are dimensionless. The following algebra concerns coherent amplitudes and norm; neither is identified with electric charge.

### 1. Fixed root gain is not fixed inventory

At isolated gain g let u be the normalized root eigenvector, ω₀(g) its frequency and $R_0=(\omega_0I-H_0)^{-1}$. With outgoing interface sources $a_i=-P_{i+4}WP_i^Tu$, define

$$\kappa(g)=\sum_i a_i^\dagger R_0 a_i,\qquad \ell(g)=\sum_i\|R_0a_i\|^2.$$

At fixed root gain the previous second-order calculation gives $\omega=\omega_0+\eta^2\kappa+O(\eta^4)$ and exterior fraction $\eta^2\ell+O(\eta^4)$. Use the normalized network eigenvector and differentiate its eigenfrequency with respect to root gain, holding other gains fixed. Hellmann–Feynman gives twice the normalized root expectation. Exterior gains are O(η²), exterior norm is O(η²), and their eigenvalue effect is O(η⁴); on a smooth continued branch the same leading derivative holds. Thus $h_{root}=h+\eta^2\kappa'/2+O(\eta^4)$. Fixing χ at the root gives

$$N(g,\eta)=N_0(g)-\eta^2\frac{N_0\kappa'}{2h}+O(\eta^4).$$

At fixed total norm $N_0(g_0)$, provided $N'_0(g_0)\ne0$, implicit differentiation gives

$$g(\eta)=g_0+\frac{N_0\kappa'}{2hN'_0}\eta^2+O(\eta^4),$$
$$\omega(\eta)=\omega_0+\left(\kappa+\frac{N_0\kappa'}{N'_0}\right)\eta^2+O(\eta^4).$$

The derivative is independently evaluated using the normalized eigenvector derivative $y'=\sum_{j\ne0} y_j(y_j^\dagger\widehat C y)/(\omega_0-\omega_j)$ and $R'_0=-\omega'_0R_0^2$:

$$\kappa'=2\operatorname{Re}\sum_i (a'_i)^\dagger R_0a_i-2h\ell.$$

| Coefficient at g₀=1.346462889394 | Filtered | Full |
|---|---:|---:|
| κ (fixed-gain shift) | 0.001408501 | 0.089124360 |
| κ′ | 0.000267012 | -0.198373834 |
| N shift at fixed g | -0.000608231 | 0.451879547 |
| g shift at fixed N | 0.000358942 | -0.266672807 |
| ω shift at fixed N | 0.001619793 | -0.067853100 |

Both interface models raise the frequency at fixed gain. The full interface *lowers* the frequency at fixed inventory, already at leading order. This is not an inference from the full-coupling endpoint. Separate η=0.01 fixed-norm solves confirm the derived coefficients. Close to the isolated fold the formula becomes singular because N′ vanishes; a uniform fold continuation is needed there.

#### Full coupling at equal total norm [numerical]

At η=1 solve each branch on a 41-cell patch with the same target N=1.340901454 (rounded isolated norm at the earlier anisotropy crossing). The existing solver tracks a C3 character. An initial large jump in gain lost the branch overlap; continuation in steps no larger than 0.015 resolved it. The two states are checked by recalculating every gain and the full unprojected eigen-equation.

| Quantity | Filtered | Full |
|---|---:|---:|
| Root gain | 1.3468136150 | 1.2064558864 |
| Frequency | 1.2699127640 | 1.2602888615 |
| Exterior fraction | 0.0031577007 | 0.1540273341 |
| Relative finite residual | 1.15e-15 | 1.65e-13 |
| Padded exterior residual | 1.01e-5 | 8.74e-5 |

The full interface recruits about 15.4% of norm; the filtered interface about 0.316%. Both remain above the unloaded spectral edge. These are finite, equal-norm mathematical states, not equal physical mass or charge. The larger padded residual for full overlap is retained; equal-norm results were not enlarged to 147 cells.

### 2. A twelve-direction screened spatial operator

The exact bulk unloaded Origin equation is $dO_v-b\sum_{w\sim v}O_w=f_v$. Let $T$ be the four-link adjacency block mapping the B sublattice to A; eliminating B (d≠0) gives

$$(d^2I-b^2TT^\dagger)O_A=df_A+bTf_B.$$

Two steps either return along one of four links or reach one of twelve distinct second neighbours $s_i-s_j$. Consequently $TT^\dagger=4I+\mathcal A_{12}$ and

$$\boxed{[(d^2-16b^2)I+b^2(12I-\mathcal A_{12})]O_A=df_A+bTf_B.}$$

This is an exact screened discrete Laplacian on the same-sublattice FCC graph, off internal poles. It is not an assumed electrostatic law. Its symbol is $d^2-4b^2-b^2\sum_{i\ne j}e^{ik\cdot(s_i-s_j)}=d^2-16b^2\tau(k)$. The independent complete H66 Schur determinant agrees. Since the second-neighbour moment tensor is 32I, the low-momentum expansion is $m_s^2+16b^2|k|^2+O(|k|^4)$, where $m_s^2=d^2-16b^2$. Thus the formal continuum screening length is $4|b|/\sqrt{m_s^2}$ in the units of the tetrahedral coordinates. For the saved 147-cell fixed-root-gain branches it is 0.11446 (filtered) and 0.19799 (full); both are shorter than a bond length, so a quantitative continuum Yukawa profile is not justified. A massless scalar limit would require a spectral condition $d^2=16b^2$ with nonzero b; the chosen branch has a nonzero gap. This is not a physical photon mass.

### 3. Exact source extraction, not a prescribed charge

Use the converged 147-cell nonlinear state p from Chapter 13, zero extend by one complete shell. Form the unloaded operator $K=\omega I-H_{background}$. The equation is $Kp=S$, with $S_v=g_vVp_v$ plus the actual finite-state residual; the residual is explicitly included so the identity is exact for the padded state. Write O for scalar Origin coordinates and I for the others. Block elimination gives the effective scalar source

$$f=S_O-K_{OI}K_{II}^{-1}S_I.$$

The code compares the independently reduced source to the bulk scalar equation on all non-boundary cells. Boundary diagonals on the padded open patch differ from bulk; the bulk equation is not imposed there. The full padded residuals remain 2.69e-8 and 1.98e-7 relative to norm. The scalar reduction residual is below 6e-17 absolute.

The state is a nontrivial character of the 120-degree tetrahedral rotation about (1,1,1). The source transforms by that same character because the scalar reduction commutes with rotation. Hence the sum of its entries vanishes exactly in the symmetry sector. The extracted source has a nonzero complex dipole $p_s=\sum_v r_v f_v$. Its Fourier expansion is

$$\tilde f(k)=-i k\cdot p_s+O(|k|^2).$$

The rotation implies $p_s\cdot(1,1,1)=0$ and $p_s\cdot p_s=0$ (no conjugation), i.e. a circular complex dipole. Both identities and the Fourier derivative were independently checked. Its absolute phase is arbitrary. Dipole norms are 0.02208929 and 0.02446541. Monopole residuals are 2.37e-17 and 3.50e-17. These are coherent source moments, not the unsigned norm or a conserved signed electrical source. They do not establish that every GFD vortex has zero charge.

![Measured tail and scalar source](../studies/collective-flywheel-and-recruitment/figures/exterior-screening-and-source.svg)

### 4. A rigorous frozen-exterior estimate for a converged state

Freeze the converged local gains on the exterior of the root. The compressed exterior operator D has upper bound $\Lambda+\max_{v\ne0}|g_v|\|V\|$, with Λ the exact unloaded upper edge from Chapter 13. Therefore $\Delta=\omega-\Lambda-\max_{v\ne0}|g_v|\|V\|>0$ implies $\|(\omega-D)^{-1}\|\le1/\Delta$.

Let W denote the port overlap matrix and β=η||W||. The native active port coordinates are disjoint and each is connected to just one other port. The intercell part is a direct sum of edge blocks, even when compressed to the exterior. Conjugate by the diagonal weight $e^{\alpha(d_v-1)}$ on exterior cells, where d_v is graph distance. Onsite terms commute, and each edge block changes by at most $\beta(e^\alpha-1)$ in norm. This bound is independent of patch size. Taking $\alpha=\log(1+\Delta/(2\beta))$ makes the perturbation at most Δ/2. The inverse of the conjugated operator has norm at most 2/Δ by the Neumann argument. If $s=Cp_0$ is the root-to-exterior source, supported at distance one, we obtain

$$\|p_{d\ge L}\|\le\frac{2\|s\|}{\Delta}e^{-\alpha(L-1)}.$$

The actual frozen exterior weighted matrix norm was independently checked with sparse singular values. For the 147-cell solutions, Δ=0.1336212 and 0.1035724, α=0.0884751 and 0.0644594. These bounds are deliberately conservative and much looser than the observed tail. The same argument on an infinite graph applies to a square-summable stationary state satisfying the uniform gap condition (use truncated weights); it does not prove that such a nonlinear state exists. For two separated sources in a common frozen exterior the weighted inverse also bounds their off-diagonal Schur interaction exponentially in separation, with prefactor at most $2\|C_A\|\|C_B\|/\Delta$ and distance between source supports. No nonlinear two-centre solution has been constructed here.

### 5. Full finite-lattice stability extension [numerical]

The entire real Jacobian of each saved 41-cell fixed-root-gain branch was formed and diagonalized without imposing C3 symmetry on perturbations: 2706 eigenvalues per interface. Largest real parts 6.53e-8 and 1.95e-8; zero eigenvalues with real part exceeding 1e-6. These are numerical observations at the stated tolerance, not a certification of stability or the spectrum of the 147-cell solution. Eigenvalue files are retained. No conclusion on nonlinear orbital stability follows, particularly given the isolated-cell energy saddle in Chapter 14.

### 6. GFD intersection and research direction

The same cross-chamber susceptibility controlling the isolated fold determines how exterior recruitment changes the stationary frequency when inventory is fixed. The second-neighbour twelve-direction graph arises from exact scalar elimination rather than a six- or twelve-port assumption. A gapped coherent response and a hypothetical conserved long-range charge are distinct. The next algebraic problem is to continue the coupled branch through its norm fold and toward the band edge, and to derive a conserved signed source from an inherited charge model, rather than fit one to the dipolar field. The boundary response can register norm through the frozen resolvent derivative as in Chapter 13, but the derivative along a self-consistent nonlinear branch also includes gain derivatives.

### Reproduction

`next_algebra.py`, `test_next_algebra.py`, `generate_next.py`; [results](../studies/collective-flywheel-and-recruitment/results/next-algebra-summary.json), [audit](../studies/collective-flywheel-and-recruitment/NEXT_VERIFICATION.md). The two inherited chapters and their original data are unchanged.


---

## Part E — Four-port geometry and the coupling polynomial

*Source study: [01-four-port-geometry.md](../studies/twelve-direction-settlement/01-four-port-geometry.md). Original verification and numerical data are retained in that study directory. Earlier research agendas are historical; see the final synthesis for unresolved questions.*

![Exact axial projection](../studies/twelve-direction-settlement/figures/actual-axial-projection.svg)

Let $s_i$ be the four rows of $S$ from the GFD tetrahedral frame, with entries ±1 and sign product +1. Use a spatial scale $a$ so the four diamond displacements are $as_i$. The second neighbours are $a(s_i-s_j)$, $i\ne j$. All twelve are distinct and have length $2\sqrt2 a$. The primitive FCC basis is $a(s_1-s_j)$, $j=2,3,4$, with volume $16a^3$. The first neighbour length is $\sqrt3 a$. Along the [111] projection three immediate neighbours coincide with three of the short projected second-neighbour positions, and the fourth projects at the centre. A projected coincidence is not an identification of lattice sites.

### Route multiplicity and distinct sites

For K=4, the four returns and twelve nonreturning two-step routes yield $K^2=K+K(K-1)$. Counting distinct sites on the original sublattice gives $1+K(K-1)=13$. Counting distinct sites across both sublattices out to distance two gives $1+K+K(K-1)=17$. Counting walks of length zero, one and two, rather than distinct endpoints, gives $1+K+K^2=21$. The difference between 21 and 17 is four returning walks. This is an alternative spatial counting realization of the numerical values of $f(K,s)=1+sK+K^2$, not an identification of the Proof 26 contrast spaces with lattice walks.

The four-port incidence block T obeys $TT^\dagger=4I+\mathcal A_{12}$ on the infinite or periodic diamond lattice. Therefore $L_{12}=16I-TT^\dagger=12I-\mathcal A_{12}$. The number 16 is derived from the row sums of the two-step operator, not fitted. At an open boundary, missing links change the diagonal counts; the bulk identity is not to be imposed there.

### Controlled continuum expansion

With $q=s_i-s_j$, the exact symbol is

$$\ell(k)=\sum_{q}(1-\cos(aq\cdot k))=16-\left|\sum_i e^{ia k\cdot s_i}\right|^2.$$

The second moment is $\sum_q qq^T=32I$. The fourth moment gives

$$\ell(k)=16a^2|k|^2-a^4\left[\frac{16}{3}\sum_i k_i^4+16\sum_{i<j}k_i^2k_j^2\right]+O(a^6|k|^6).$$

Consequently the leading normalized Laplacian is isotropic. The first lattice correction is cubic-anisotropic: at fixed |k| the normalized fourth-order term is $-a^2|k|^4/3$ on [100] and $-4a^2|k|^4/9$ on [111]. The relative difference at leading order is $(a|k|)^2/9$. This is a calculable geometric lattice correction, not yet a physical prediction without an identified lattice scale and observable. Exact integer moments, symbolic fourth moments and sixth-order remainder convergence are checked in Python.


---

## Part F — Native scalar band edge and long-range Green function

*Source study: [02-native-band-edge-and-green-function.md](../studies/twelve-direction-settlement/02-native-band-edge-and-green-function.md). Original verification and numerical data are retained in that study directory. Earlier research agendas are historical; see the final synthesis for unresolved questions.*

This chapter uses the preceding candidate conservative Stage VII lattice, in its unloaded linear background. The original ring matrix is $R=[[-2,-2\sqrt3],[-2\sqrt3,-99/10]]$, centre coupling $c=(0,-1)^T$, and the inherited symmetric ring-block overlap is $W_s=[[4,\sqrt3],[\sqrt3,6]]/9$ (full) or $W_f=hh^T/54$, $h=(\sqrt3,6)^T$ (filtered). Write $Z_0=\omega I-R$ and set intercell gain η=1 for the numerical results below. Define $t_0=c^TZ_0^{-1}c$, $t_\pm=c^T(Z_0\pm\eta W)^{-1}c$. Then

$$d=\omega-4t_0-2(t_++t_-),\qquad b=(t_+-t_-)/2.$$

The exact scalar origin block in momentum space is

$$K_O(k,\omega)=\begin{pmatrix}d&-b\gamma(k)\\-b\overline{\gamma(k)}&d\end{pmatrix},\quad \gamma(k)=\sum_i e^{ia k\cdot s_i}.$$

Eliminating one sublattice (away from d=0 and internal elimination poles) gives $[d^2-16b^2+b^2 L_{12}]O_A=df_A+bTf_B$.

### Exact scalar edge rather than presumed zero frequency

The upper scalar edge solves $d+4b=0$ and has b<0 in the two inherited examples. Its origin mode at k=0 is staggered, $(1,-1)/\sqrt2$. With w=ω, the exact rational numerator of $d+4b$ is

- Filtered: $1800w^5+41540w^4+252118w^3+117671w^2-334130w-213600$; denominator $(10w^2+119w+78)(180w^2+2012w+1305)$.
- Full: $2700w^5+61260w^4+355987w^3+61346w^2-479656w-210080$; denominator $(10w^2+119w+78)(270w^2+2913w+988)$.

Both rational expressions are verified by symbolic elimination. The roots and derivatives agree with the complete 66-coordinate Bloch Hamiltonian.

| Quantity | Filtered | Full |
|---|---:|---:|
| Upper scalar edge ω* | 1.135251520047 | 1.167683098429 |
| b* | −0.005973853494 | −0.015029064017 |
| Z = d′+4b′ | 1.350179617950 | 1.399193577475 |
| D = −2b*/Z | 0.008848975966 | 0.021482465699 |
| Full background upper edge | 1.135251520047 | 1.222222222222 |

The full interface has eight exactly flat upper modes at 11/9 (η=1) with no scalar Origin weight. This follows because the lateral zero-sum modes have on-site eigenvalue 1 and full port difference overlap −2/9; an active dimer splits to 1±2η/9. The filtered overlap annihilates lateral differences. Thus the upper scalar band edge is not the upper edge of the complete full-overlap spectrum. The scalar projected resolvent is the relevant quantity, not a general inverse bound for the full operator at arbitrary frequencies.

### Boundary norm and quadratic dispersion

At the edge let u be the normalized staggered Origin record, C the coupling from retained Origin coordinates to eliminated internal coordinates, and H_I the eliminated block. Differentiating the exact Schur complement gives

$$Z=u^T K'_O u=1+\|(\omega_*I-H_I)^{-1}Cu\|^2.$$

Thus the squared Origin weight of the normalized native eigenmode is 1/Z. This is the same frozen-response derivative mechanism used in the previous closure registration study. All terms are independently evaluated in the 66-coordinate model.

Since $|\gamma(k)|=4-2a^2|k|^2+O(a^4|k|^4)$, the upper scalar dispersion is

$$\omega(k)=\omega_*-Da^2|k|^2+O(a^4|k|^4),\qquad D=-2b_*/Z>0.$$

In the rotating frame, its leading dynamic envelope is $i\partial_t O=Da^2\nabla^2 O$, not a Maxwell wave equation. The screened static operator near detuning δ=ω−ω*>0 is

$$[2d_*Z\delta+16b_*^2 a^2(-\nabla^2)]O_A\simeq f_{\rm eff}.$$

The formal screening length obeys $\xi\sim a\sqrt{D/\delta}$. The previous localized nonlinear states remain far from this continuum regime; approaching the edge in a linear forced calculation does not prove continuation of a nonlinear branch to that edge.

![Computed screening length](../studies/twelve-direction-settlement/figures/screening-length.svg)

### Source selection and physical interpretation

At the staggered edge $d_*=-4b_*$, the effective source is $f_{\rm eff}=d_*f_A+b_*Tf_B$. Summing all sites of a periodic or summable infinite system yields

$$Q_{\rm eff}=d_*\left(\sum f_A-\sum f_B\right).$$

An equal common source on both sublattices has no overlap with this massless mode. It is the staggered source that survives, not arbitrary unsigned inventory. These are spatial lattice sublattices, NOT TetA and TetB inside one field object. The identification of a physical conserved electric or gravitational source remains open. A nonzero net source on a finite periodic massless lattice is incompatible with a zero-mean inverse; one needs a compensating background or appropriate boundary flux.

At small momentum the massless operator is $16b_*^2 a^2 |k|^2$. In an infinite lattice the leading long-distance point Green function (with unit discrete source and fixed edge coefficient) is

$$G(r)\sim\frac{16a^3}{16b_*^2 a^2}\frac{1}{4\pi r}=\frac{a}{4\pi b_*^2 r}.$$

The primitive volume factor is essential; it follows from reciprocal-space normalization. For small positive detuning the leading continuum Green function has an additional $e^{-r/\xi}$ factor, valid in the joint long-distance, small-detuning regime. No numerical measurement of G or physical coupling normalization is inferred. At the exact massless edge a nonzero monopole gives a 1/r amplitude that is not square summable in 3D, while a dipole field decays as 1/r² and is square summable at infinity. Thus a finite-norm localized coherent stationary state cannot acquire an unscreened coherent monopole tail with fixed nonzero strength. This does not rule out physical charge registered in a separate static field or energy variable.

For a normalized numerical comparator $L_{12}+16\kappa^2 I$, a unit point-source squared response norm diverges as $1/(128\pi\kappa)$ (a=1), from the continuum reciprocal-space integral with volume 16. A nearest-neighbour difference source has a finite limit. The 192³ reciprocal-grid calculations give:

| κ | Point-source squared norm | Difference-source squared norm |
|---:|---:|---:|
| 0.16 | 0.0180491 | 0.0151208 |
| 0.08 | 0.0342459 | 0.0169728 |
| 0.04 | 0.0656496 | 0.0178499 |
| 0.02 | 0.1280033 | 0.0182701 |

![Infrared response](../studies/twelve-direction-settlement/figures/source-infrared.svg)

These are direct quadrature results, with a 160³/192³ refinement test. They are not simulations of a charged physical particle.


---

## Part G — Collective gravitational settlement and AQUAL

*Source study: [03-collective-aqual-discretization.md](../studies/twelve-direction-settlement/03-collective-aqual-discretization.md). Original verification and numerical data are retained in that study directory. Earlier research agendas are historical; see the final synthesis for unresolved questions.*

This is a new spatial realization of the **conditional energy in Proof 27**, not a derivation of its constitutive law from the native Stage VII action. Let Φ be a real candidate gravitational potential on the A (FCC) sublattice. Each B site sits at the centre of a tetrahedron of four A sites at offsets −as_i. With y_i the four values of Φ, define the exact affine gradient

$$g=-\frac1{4a}S^Ty,\qquad x=g/a_0,\qquad z=\tfrac12 Sx=-\frac{Py}{2aa_0},\quad P=I-J/4.$$

This is the same normalized face-contrast map as Proof 27. Its local magnitude satisfies

$$R^2=\|x\|^2=\|z\|^2=\frac{\sum_{i<j}(y_i-y_j)^2}{16a^2a_0^2}.$$

Thus the shared vacancy reads all six pairwise potential differences in a tetrahedron. It is not six independent scalar saturation laws. For affine Φ this gradient equals its actual spatial gradient exactly. For smooth Φ it converges as a→0.

![Shared vacancy star](../studies/twelve-direction-settlement/figures/shared-vacancy-star.svg)

Under Proof 27's collective degree-one response and work-conjugacy premises the corrective face response and net face flux are $q=z/(1+R)$ and $z-q=\mu(R)z$, where $\mu=R/(1+R)$. The inherited minimized work density is $F(R)=R^2/2-R+\ln(1+R)$.

### Exact lattice energy and flux

Use the physical volume per tetrahedron $V_c=16a^3$. The proposed spatial action is

$$\mathcal S_a=\frac{V_c a_0^2}{4\pi G}\sum_{B}F(R_B)+V_c\sum_A\rho_A\Phi_A.$$

Differentiate the first term on a single star. Since $F'(R)=R\mu(R)$,

$$a_0^2\frac{\partial F}{\partial y_i}=\frac{\mu(R)}{16a^2}\sum_{j\ne i}(y_i-y_j).$$

Every undirected FCC edge belongs to precisely one B-centred tetrahedron; every A site belongs to four tetrahedra, each containing three of its twelve neighbours. Assembling the action therefore yields the exact nonlinear stationarity equation

$$\boxed{\frac1{16a^2}\sum_{w\in N_{12}(v)}\mu(R_{B(v,w)})(\Phi_w-\Phi_v)=4\pi G\rho_v.}$$

The physical normalization follows from the imported Proof 27 action, not from H66; G and a0 remain inherited inputs. Each of the three edges belonging to the same B star at a given A site uses the same collective μ. The potential differences on the rest of that star participate in R. This is the explicit connection between four-face settlement and the twelve-direction Laplacian. Taking μ→1 gives the normalized linear operator −L12/(16a²), identical geometrically to the massless native scalar operator after division by its distinct coefficient. Taking R→0 yields a collective cubic energy, not a sum of independently cubed edge differences.

### Conservative closure and exact tangent

Define oriented edge flux $J_{vw}=\mu(R_{B(v,w)})(\Phi_w-\Phi_v)/(16a^2)$. Then $J_{wv}=-J_{vw}$. Summing the equation over a finite region cancels all internal fluxes exactly:

$$\sum_{v\in\Omega,w\notin\Omega}J_{vw}=4\pi G\sum_{v\in\Omega}\rho_v.$$

Multiplying by V_c converts it to a volume-weighted charge/flux record. Nested sums cancel shared internal boundaries. This is a discrete Gauss identity compatible with recursive closure registration, not evidence for a particular physical pointer mechanism.

For R>0 the local tangent Hessian (without V_c/(4πG)) is

$$K_B=\frac1{16a^2}S[\mu I+R\mu'(R)nn^T]S^T,\quad n=g/|g|.$$

Its common-mode eigenvalue is zero. Its three contrast eigenvalues are $\mu/(4a^2)$ twice and $(\mu+R\mu')/(4a^2)$ once, where $\mu+R\mu'=R(R+2)/(1+R)^2$. This is precisely the Proof 27 longitudinal/transverse susceptibility after the geometric gradient normalization. At R=0 it degenerates continuously to zero. The energy is strictly convex modulo constants on a connected finite periodic graph (the norm-radial F is strictly convex), although its Hessian need not be positive definite at zero-gradient stars. A zero-mean source is required for periodic solvability. A manufactured-potential minimization test independently reconstructs the original potential modulo constants.

### Continuum intersection

With smooth fields and a→0, the tetrahedron gradients converge to ∇Φ and the volume sum to the continuum energy. Its variation is the inherited AQUAL equation $\nabla\cdot[\mu(|\nabla\Phi|/a_0)\nabla\Phi]=4\pi G\rho$. For a spherical mass M and g=|∇Φ|, the flux law yields $g^2/(a_0+g)=GM/r^2$. Hence

$$g=\frac{g_N+\sqrt{g_N^2+4a_0g_N}}2,\qquad g_N=GM/r^2.$$

At small radii in the Newtonian regime g≈g_N. In the low-acceleration regime $g\sim\sqrt{GMa_0}/r$, and circular speed satisfies $v^4\sim GMa_0$. AQUAL therefore has a logarithmic low-acceleration potential rather than the native *linear* massless 1/r envelope. These spherical results are inherited consequences of the constitutive law, not new microscopic derivations. The finite lattice has cubic anisotropy and does not have exact spherical symmetry.


---

## Part H — Exact intersection and unresolved native-to-settlement bridge

*Source study: [04-native-to-settlement-bridge.md](../studies/twelve-direction-settlement/04-native-to-settlement-bridge.md). Original verification and numerical data are retained in that study directory. Earlier research agendas are historical; see the final synthesis for unresolved questions.*

| Structure | Native linear calculation | Conditional collective settlement calculation |
|---|---|---|
| Geometry | Four-port diamond → twelve-direction FCC | Four face contrasts → six edges per star → twelve neighbours |
| Operator | b²L12 plus frequency-dependent screening | L12 with star-shared nonlinear weights |
| Read | Coherent complex scalar Origin at a carrier frequency | Real potential gradient, 3-dimensional zero-sum face read |
| Normalization | b, Z from inherited Hamiltonian | G, a0 from Proof 27 premises |
| Source | Staggered spatial sublattice source at upper scalar edge | Conserved physical mass density assumed in action |
| Long range | Linear critical 1/r; dipole 1/r² amplitude | Newtonian 1/r potential; low-acceleration AQUAL logarithmic potential |

The key intersection is the exact identity of the **geometric** Laplacian, with distinct state variables and coefficients. The nonlinear local law has been imported explicitly; sharing the operator does not prove that the native vortex generates μ. Nor do the spatial A/B sublattice labels denote TetA/TetB chamber ownership.

A useful next investigation is to construct a native three-component gradient perturbation and compute the effective stationary action (or its Hessian) by eliminating internal degrees of freedom at fixed registered inventory. In general, for stationary internal x and external drive y, the reduced Hessian is $E_{yy}-E_{yx}E_{xx}^{-1}E_{xy}$ on the appropriate constrained complement, if the internal Hessian is invertible there. Its rank, sign and dependence on the drive can be explored without fitting it to the desired constitutive law. Compare with the Proof 27 tangent, which has two transverse eigenvalues μ and one longitudinal μ+Rμ′. Determine whether the same scalar screening condition persists under nonlinear exterior response. Separately, identify a conserved signed source, rather than equating the norm with mass or the staggered amplitude with chamber charge.

The massless upper scalar mode has a quadratic dispersion. A Maxwell-like propagation law, a causal clock, physical spacing, G normalization, and the nonlinear vacancy response are not derived by this work. In the full interface the scalar band edge lies below a dark band; robustness of any nonlinear coupled branch near that edge is an independent question. The previous C3 coherent dipole branch does not supply an unscreened monopole simply by closing its spectral gap.


---

## Consolidation note

All quoted mathematical results remain conditional on the specified model or action. A shared geometric operator is not an identification of physical fields. No direct observation of TetB, physical charge normalization, physical clock, or new derivation of $G$ is claimed. See the [model dictionary](../MODEL_DICTIONARY.md) and [verification register](../CONSOLIDATED_VERIFICATION.md).
