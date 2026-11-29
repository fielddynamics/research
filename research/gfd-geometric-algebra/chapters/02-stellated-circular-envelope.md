# Plate 02 — Stellated circular envelope

[Atlas index](../README.md) · [Editable SVG](../figures/02-stellated-circular-envelope.svg)

![Idealized vector construction](../figures/02-stellated-circular-envelope.svg)

## Geometric reading
Two interlaced equilateral triangles, inner cube-like lines, six large circular lobes and paired smaller circular loops between them. The outer lobes and small rings are idealized to retain their evident organization; their radii have not been fitted.

## Algebraic intersection
Let the cube corners be $v\in\{\pm1\}^3$, chamber label $p=v_xv_yv_z$, and viewing axis $n=(1,1,1)/\sqrt3$. Orthographic projection $\Pi=I-nn^T$ maps the axial pair to the centre and the other six to a regular hexagon with radius $R=\sqrt{8/3}$. Each chamber contributes one of two opposite equilateral triangles plus a central projected vertex. With general radius $R$, each triangle has area $3\sqrt3 R^2/4$; their intersection is a hexagon of radius $R/\sqrt3$ rotated by $30^\circ$ and area $\sqrt3 R^2/2$. The intersection is $2/3$ of each triangle and $1/2$ of their union. These planar fractions must not be equated to GFD's constitutive $\mu$, to the 3D octahedral volume, or to the Flower port matrix.

The six peripheral directions are three antipodal pairs from the original four tetrahedral axes. For equal-radius disks with separation $d$, the overlap is
$$A_2(R,d)=2R^2\arccos(d/(2R))-\tfrac d2\sqrt{4R^2-d^2},\quad 0\le d\le2R.$$
At $d=R$ the normalized overlap is $2/3-\sqrt3/(2\pi)$ of one disk. These are useful candidates for an area-weighted boundary kernel; they are not the inherited $W$ unless the actual subtriangle integral is derived. As in the earlier four-port work, separate geometry, weighting and dynamics.

## New question
Construct a projected overlap matrix $C_{ij}=A_2(R,|x_i-x_j|)$ with a separate inner/outer radius ratio, diagonalize its sixfold modes, and compare the common and contrast eigenvalues against the inherited Flower overlap. Test whether the circular arcs arise from level sets of a calculated response rather than imposed envelopes. The central axial pair remains two original registers.

**Verification:** `test_02_star_overlap_and_lens`, `test_03_cube_projection_area_and_hidden_coordinate`.

## Further algebra and relation to GFD

**The hexagram is the field of Maxwell's equation on the cube [T].** Label the cube's corners by the basis of $\mathrm{Cl}(3,0)$, with $(+,+,+)$ as the scalar 1 ([Maxwell's equations on the cube](../../em/maxwell-on-the-cube/)). The viewing axis $(1,1,1)$ of this plate runs through two corners: the scalar $1$ and the pseudoscalar $I$. Both project to the centre. The six others form the two triangles:

| Projected position | Corners | In Maxwell's equation |
|---|---|---|
| centre | $1$ and $I$ | where the invariants sit: $F^2=(E^2-B^2)+2I\,\mathbf E\cdot\mathbf B$ |
| TetA triangle | $e_{12},e_{13},e_{23}$ | the three components of $\mathbf B$ |
| TetB triangle | $e_1,e_2,e_3$ | the three components of $\mathbf E$ |

The half-turn that carries one triangle onto the other is the projection of the antipodal map $s\to-s$, the exchange of the two tetrahedra. With the Clifford signs included, that map is multiplication by $I$, the electric–magnetic duality.

**Relation to GFD.** The plate's two interlaced triangles are exactly the six field corners of Maxwell's equation as the cube carries it, and its centre is the pair of corners on which the field's two Lorentz invariants live. The labels place $\mathbf E$ and $\mathbf B$ in the algebra; both fields are observed in TetA's spacetime. With $(-,-,-)$ as 1 the triangle labels swap and nothing else changes.

**Tests:** `test_02_projection_along_scalar_pseudoscalar_axis`, `test_02_invariants_sit_on_the_centre_pair`.

See [source register](../SOURCES.md) for the inherited mathematical context.


## Algebraic investigation — Circular overlap as a positive response kernel

Let $c_j=A_2(1,2r\sin(\pi j/6))$ for $j=0,\ldots,5$, using zero overlap beyond distance two. The sixfold Gram eigenvalues are $\lambda_m=c_0+2c_1\cos(m\pi/3)+2c_2\cos(2m\pi/3)+c_3(-1)^m$. Positivity follows because $C_{ij}=\langle 1_{D_i},1_{D_j}\rangle$; it is not a dynamical stability assumption. The inherited Flower matrix has eigenvalues $-2/9$ twice and $(5\pm2)/9$ once each (the common block is $[[4,\sqrt3],[\sqrt3,6]]/9$). Consequently no positive Gram matrix can equal W under orthogonal identification. Signed transfer or a different input/output basis is needed. This distinguishes geometric overlap from hopping in the GFD EM algebra.

**Verification:** `test_chapter_investigations.py`, task 02. The analytical extension uses the model and geometry specified above.


## Second investigation — Geometry, signed coupling and conservative transfer

**Question.** Can circular overlap account for the sign structure of the native Flower interface? The six outer disks, the two interlaced triangles and the paired smaller rings suggest two distinct operations: positive spatial overlap and a signed contrast transfer. They should be tested separately rather than merged into one area count.

### 1. Spectral onset from a circular envelope

Place six unit disks at $x_j=r e^{ij\pi/3}$. Their Gram matrix has first row $c_j=A_2(1,2r\sin(j\pi/6))$. The eigenvalues are the six discrete Fourier coefficients. At $r=0$ this is the rank-one matrix $\pi J_6$. For small nonnegative $r$, the lens expansion is

$$A_2(1,d)=\pi-2d+\frac{d^3}{12}+O(d^5).$$

Consequently the five contrast eigenvalues activate linearly:

$$\begin{aligned}\lambda_0&=6\pi-(8+4\sqrt3)r+O(r^3),\\\lambda_{1,5}&=(2+2\sqrt3)r+O(r^3),\\\lambda_{2,4}&=(2\sqrt3-2)r+O(r^3),\\\lambda_3&=(8-4\sqrt3)r+O(r^3).\end{aligned}$$

The nonanalytic onset as a function of signed displacement reflects the hard boundary of the indicator disks. This is not the smooth overlap of physical vortices. It shows that a geometry that visually shares a common region can have a very poorly conditioned contrast read as its lobes converge. At $r\ge2$ all six disks have disjoint interiors, so the six eigenvalues coincide at $\pi$. The spectrum between these limits is computed from the exact lens, not fitted.

![Overlap spectrum and native signed transfer](../figures/advanced-02.svg)

### 2. Exact signed factorization of the native Flower matrix

The actual four-channel interface is

$$W=\frac19\begin{pmatrix}0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6\end{pmatrix}.$$

Let $P_-={\rm diag}(I_3-J_3/3,0)$ project onto the two lateral contrasts. On that subspace $W=-2I/9$; on the remaining common-lateral/core block the eigenvalues are $1/3,7/9$. Define

$$J_s=I-2P_-,\qquad W_+=W+\frac49P_-.$$

Then $W_+>0$, $J_s^2=I$, $W_+J_s=J_sW_+$, and $W=W_+J_s$. In particular $W_+=(W^2)^{1/2}$. Unlike the earlier comparison of dimensions, this decomposes the **actual** inherited interface into a positive metric and a sign reversal. Negative lateral hopping cannot be recovered by a same-basis positive disk Gram matrix. A cross-basis interpretation can encode it as a contrast reflection.

Because all singular values of $W$ are below one, an explicit conservative mathematical completion is

$$\mathcal U=\begin{pmatrix}W&\sqrt{I-W^2}\\\sqrt{I-W^2}&-W\end{pmatrix},\qquad \mathcal U^*\mathcal U=I_8.$$

For input $(v,0)$ the output norm in the complementary register is $v^*(I-W^2)v$. The three distinct transmitted intensity fractions are $4/81$, $1/9$, $49/81$; the complementary fractions are $77/81$, $8/9$, $32/81$. The four-port block is a hopping matrix in H36, not intrinsically a stand-alone unitary scattering matrix. This construction is an existence example, not an inherited additional register or physical mechanism of attenuation.

### 3. Intersection with GFD

The plate makes positive overlap, signed direction and two complementary envelopes visually distinct. The algebra now shows precisely how a positive transfer magnitude can coexist with a sign-changing operator. This connects the Flower interface to the Clifford-sign/unsigned-Walsh distinction in the EM research. It also clarifies Proof 26's conditional attenuation: ordinary norm conservation in an enlarged register can coexist with reduced transmitted norm, but does not select $\alpha$ or the determinant read. The six-disk spectrum and four-channel interface have different dimensions and no canonical matching is claimed. The next native calculation should derive a cross-basis overlap from actual subtriangle modes, rather than choose disk radii to reproduce the matrix.

**Reproduce:** `test_02_disk_small_separation_spectrum` and `test_02_signed_transfer_dilation`. Exact lens coefficients, native eigenvalues and conserved dilation norm are independently checked.

