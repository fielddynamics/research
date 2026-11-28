# 11 — Radial vortex recruitment: from internal flywheel to spatial response

*Geometric Algebra Atlas · Gravity Field Dynamics · Electromagnetic research · November 2026*

**Status.** [T] exact geometric and operator identities; [D] model-dependent H36 and Bloch results; [E] possible physical application. Norm is optical/model occupation, not electric charge, gravitational mass, or electromagnetic power in SI units.

![Radial vortex recruitment](../figures/13-radial-vortex-recruitment.svg)

## 1. Geometry as a question about scale

The supplied reference appears to have a central disk, circular chains along twelve radial directions and six larger outer terminal circles interleaved with shorter chains. The vector plate regularizes the angular pattern and illustratively chooses four versus three circles per arm; these counts and radii are not calibrated. The design suggests looking separately at radial extent, angular distribution and local envelope size. They should not be equated with field amplitude without a dynamical read.

The natural GFD intersection is the four-active-port diamond architecture in [Chapter 07](07-twelve-direction-junction.md), the full/filtered overlap in [spatial dynamics](https://github.com/fielddynamics/research/tree/main/research/distributed-vortex-recruitment), and the eight-ring collective read in [Chapter 10](10-eightfold-collective-flywheel.md). We will use the same coordinates, no additional lattice sites and no fitted coupling.

## 2. Why twelve directions emerge from four ports [T]

A two-step displacement returns to the same lattice sublattice:

$$q_{ij}=s_i-s_j,\qquad i\ne j.$$

These twelve directed vectors have common length $2\sqrt2$. Project along $n=s_1/\sqrt3$. Six with i,j both different from 1 have projected squared length 8; the other six have squared length $8/3$. The two regular hexagons are rotated by 30 degrees. Their radius ratio $\sqrt3$ gives a specific candidate explanation for long and short directions. It does **not** determine the ratios of the circular envelope radii. Threefold or sixfold projections must not be mistaken for twelve independent active ports.

The actual lattice structure factor contains all twelve:

$$\tau(k)=\left|\frac14\sum_i e^{ik\cdot s_i}\right|^2=\frac{1+3\phi(k)}4,\quad \phi=\frac1{12}\sum_{i\ne j}\cos(k\cdot q_{ij}).$$

It is precisely the variable in the inherited filtered dispersive equation $(1-rs)^2-(s-r)^2\tau=0$. Here r and s are the two rational port response functions of spectral frequency, not geometric radii. The exact scalar nearest-neighbour comparator has lower Laplacian branch $\lambda_-=4-4\sqrt\tau$. Hence $\lambda_-=2|k|^2+O(|k|^4)$ in sign-vector length units. The full H36 ground band has a different coefficient computed below.

## 3. Exact direct excitation of a neighbouring field [D]

Let $m=u-v/3$, $q_i=s_i\cdot z$, $\|z\|=1$, $\rho=\sqrt3/8$. The local port record from Chapter 10 decomposes into a common lateral component $m q_i$, a zero-sum lateral vector $v\ell_i$ with entries $q_j+q_i/3$, and a central record $wq_i$. The useful exact norm is

$$\|\ell_i\|^2=4-\frac43|q_i|^2.$$

This follows by expanding the square and using $\sum q_i=0$, $\sum|q_i|^2=4$. The receiving port embedding has orthonormal columns. Therefore the leading source norm of the receiving field is exactly $L_i=\|W^Tp_i\|^2$; no scalar summary or arbitrary geometric radius is substituted for this calculation.

### Filtered interface

For $W_f=hh^T/54$, $h=(1,1,1,6)^T$, the source is

$$W_f p_i=\frac{\rho}{54}h(3m+6w)q_i.$$

Consequently,

$$\boxed{L_i^{(f)}=\rho^2\frac{39}{54^2}|3m+6w|^2|q_i|^2.}$$

The factor 39 is essential: $h^Th=39$. The inherited factor 54 remains unchanged. An entire complex hyperplane $m=-2w$ is directly dark to all four filtered ports, even with nonzero core and winding. This is an instantaneous statement; local evolution can leave that hyperplane. It is not the claim that the entire state is in the invariant dark subspace.

### Full Flower interface

On the common lateral coordinate and centre, W sends $(m,w)$ to $((4m+w)/9,(3m+6w)/9)$. On the two lateral contrasts it acts as $-2/9$. Orthogonality yields

$$\boxed{L_i^{(F)}=\frac{\rho^2}{81}\left[\left(3|4m+w|^2+|3m+6w|^2\right)|q_i|^2+4|v|^2\left(4-\frac43|q_i|^2\right)\right].}$$

These two formulas were checked against each of the four actual 36-by-36 intercell hopping blocks for several circular and elliptic preparations and complex m,v,w. They are a native-interface result, not a proposed new field law.

## 4. New result: the recruitment preference can reverse [T/D]

Let $\Xi=3|4m+w|^2+|3m+6w|^2-16|v|^2/3$. Then the full law is affine in $|q_i|^2$:

$$L_i^{(F)}=\frac{\rho^2}{81}\left(16|v|^2+\Xi|q_i|^2\right).$$

For circular z, use the exact capacity identity $|q_i|^2=(3-(s_i\cdot C)^2)/2$ from Chapter 10. The coefficient of squared outward winding changes sign with $\Xi$. In the row-closed case m=0,

$$\Xi=39|w|^2-\frac{16}{3}|v|^2.$$

The reversal occurs exactly at

$$\boxed{|w/v|=4/\sqrt{117}\simeq0.369800.}$$

Below this ratio, the full interface initially recruits more strongly along directions of larger squared winding. Above it, the preference reverses. At the ratio the direct source norm is equal on all four ports for circular z (indeed for arbitrary unit z). In contrast, the filtered interface, whenever bright, always favours larger $|q_i|^2$, hence smaller squared winding for circular z.

The Stage VII stationary witness has $|w/v|=4/15\simeq0.266667$, below this reversal. The ratio is used here as an amplitude preparation in the Flower interface, not as a stationary Stage IX solution. This is a particularly revealing intersection of the internal flywheel and the exterior radial architecture: the preference depends on the relative loading of the core and winding channels, not solely on the geometry.

![Winding-dependent interface reversal](../figures/14-winding-recruitment-duality.svg)

## 5. A native dynamical result: two different orders of onset [D]

Consider the actual five-cell star, with the central field in the normalized row-closed, empty-core even Stage IX preparation and the four receiving cells initially empty. The linear evolution is $\Psi(t)=e^{-itH_{\star}}\Psi(0)$. Let $N_{\rm ext}$ be the total squared norm in the four receivers.

The full interface sees the lateral contrasts immediately. Summing the four exact norms gives

$$\sum_iL_i^{(F)}=\frac{\rho^2}{81}\frac{128}{3}=\frac2{81}.$$

In the filtered interface the first derivative of the receiving state vanishes. But the local Stage IX evolution gives $i\dot m=-8/9$, $i\dot w=-8/3$, so $i(3\dot m+6\dot w)=-56/3$. The leading receiving amplitude is $-t^2 H_\star^2\Psi(0)/2$. Summing the squared second derivatives gives

$$\boxed{N_{\rm ext}^{(F)}(t)=\frac2{81}t^2+O(t^3),\qquad N_{\rm ext}^{(f)}(t)=\frac{637}{2916}t^4+O(t^5).}$$

The coefficients are in the inherited dimensionless time. Exact powers of the star Hamiltonian give both coefficients, and matrix exponentials at successive time steps independently converge to them. This is not irreversible radiation; the star is conservative and can return amplitude. The point is the **different temporal order at which the same winding preparation becomes externally visible**. The filtered interface activates only after the local dynamics have populated the coherent channel. The full interface can communicate before core activation.

![Recruitment onset and angular response](../figures/15-recruitment-onset-and-angular-response.svg)

## 6. From a local source to radial spatial structure [T]

For a coherent four-port contrast the source symbol (using positive Fourier exponent here) is

$$F_z(k)=\sum_i(s_i\cdot z)e^{ik\cdot s_i}.$$

It has no monopole: $F_z(0)=0$. Its first moment is fixed by $S^TS=4I$:

$$F_z(k)=4i k\cdot z+O(|k|^2).$$

For a circular orientation, $|\hat k\cdot z|^2=[1-(\hat k\cdot C)^2]/2$. The leading coherent dipole power therefore vanishes along C and is maximal perpendicular to C. It is not spherically symmetric.

The intensity ledger behaves differently. For $I_i=|q_i|^2$, $\sum I_i=4$ and $\sum_i s_i I_i=-4(C_yC_z,C_zC_x,C_xC_y)$ in a circular state. The latter follows from the tetrahedral third moment $\sum_i s_{ix}s_{iy}s_{iz}=4$. Combining opposite chamber records doubles the monopole to 8 and cancels the first moment. Intensities are invariant under $z\mapsto\bar z$, whereas C reverses. Thus one can have a nonzero **unsigned** inventory read with zero coherent monopole, and chirality cannot be recovered from that intensity alone. None of these observations defines a conserved electric source; that is the existing matter/charge problem.

## 7. The full Bloch receiver moves with momentum [D]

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

## 8. What might a radial envelope look like? [D/E]

In a static band-edge *forced* response, neglecting other gapped bands and retaining only $D|k|^2$, the continuum equation is $-D\nabla^2\Phi=f_{\rm eff}$. In an ordinary three-dimensional continuum with Fourier normalization $(2\pi)^{-3}$, the unit point-source Green function is $1/(4\pi D R)$. The coherent contrast source above is dipolar: the leading field has the form $\Phi_{\rm dip}\propto z\cdot\hat R/R^2$ (sign and coefficient depend on source convention and lattice-volume normalization). Its gradient scales as $R^{-3}$. A monopole source instead has field amplitude $1/R$ and gradient $1/R^2$. Squared amplitude has different powers again. These distinctions matter if interpreting growing circular envelope sizes: a threshold radius of response, a local oscillator amplitude and physical field strength are not interchangeable.

A truly localized mode at its **own** frequency need not drive the bottom band at all; a static band-edge forced calculation is a different boundary-value problem. The direct-source calculation above uses a fixed preparation, not a self-consistent charged object. To derive a Coulombic far field, the signed conserved source in the Maxwell–SST sector must be identified and its nonzero monopole derived, not inserted by reinterpreting squared norm. The existing chamber-odd optical occupation is not conserved under H36, as the [matter–vortex–charge note](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md) shows. An unsigned intensity monopole is not a substitute for electric charge.

## 9. Synthesis and next algebra

The new exact bridge from Chapter 10 to Chapter 11 is the pair of native-interface source norms and the winding complement identity. Together they show that internal circulation, core loading, phase cancellation and external excitation are linked. The two inherited interfaces select different channels, and the core/winding ratio controls whether the full-port angular preference reverses. The spatial Bloch calculation then reveals which source multipoles are present near the lowest band. This gives a concrete route toward a vortex-generated external field without presupposing its physical functional form.

The next calculations should be: (1) solve the self-consistent nonlinear stationary state plus its exterior on a large diamond patch, using the inherited nonlinear feedback rather than an invented fixed source; (2) continue the full/filtered kernel continuously and map the pole residues at the actual stationary frequency; (3) determine whether a conserved dressed charge register supplies a monopole while keeping the circulation read axial; (4) calculate angular envelope level sets from the Green function rather than assigning the illustrated circle radii to lattice distances; and (5) connect the resulting source and boundary susceptibility to the recursive registration functional of Proof 26. The gradient/axial edge basis of Chapter 07 gives an explicit language for comparing these responses against Maxwell, without assuming Maxwell propagation is already derived from H36.

## Further algebra and relation to GFD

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

## 10. Reproduction and provenance

`flywheel_recruitment.py` implements the two inherited reduced matrices, the actual Flower source maps, the five-cell evolution, and the Bloch derivative. `test_flywheel_recruitment.py` compares the identities to native blocks and independent finite differences. `draw_flywheel_recruitment.py` produces the editable plates and two scientific figures. Execute from the atlas root:

```bash
OPENBLAS_NUM_THREADS=1 python -m pytest -q test_flywheel_recruitment.py
OPENBLAS_NUM_THREADS=1 python draw_flywheel_recruitment.py
```

The original Stage VII proof and full covariant SST proofs were not rerun. The results are additive to the atlas, and all calculations use dimensionless model units. The two supplied designs are used solely as geometric research prompts. See [sources](../SOURCES.md) and [verification](../VERIFICATION.md).
