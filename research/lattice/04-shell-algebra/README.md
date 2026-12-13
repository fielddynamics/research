# Chamber rotations and the sixfold AQUAL response

**Lattice study 04 · 13 December 2026 · Algebraic and numerical audit**

Can the two projected triangles of a Hadamard cube generate the three rings of a 19-site lattice? The proposed chamber algebra closes exactly. Its commutator and its quadratic shell difference are tied by an identity on all eight vertices. The same symmetry does not persist under ordinary propagation across the triangular mesh.

![Two shell responses and radius between vertices](shells.png)

### What the constitutive law decides

The collective vacancy law depends on one Euclidean norm. Changing direction at fixed field magnitude leaves its local energy unchanged. A tetrahedrally driven AQUAL boundary problem can nevertheless produce a sixfold variation. At a common radius the main ray minus the midpoint ray isolates the degree-six potential coefficient divided by 54. This links the angular deformation directly to the two f splittings of [Study 03](../03-aqual-mev/README.md).

A single homogeneous sextic with the proposed coefficient $74/27$ hits every specified vertex and midpoint. Between them it fails the convexity test. An alternative that pairs opposed channel costs approaches the true hexagon in its saturation limit. This alternative adds a capacity constraint and a loading variable to the collective law.

### Evidence and scope

The scripts build the operator from the original signed tensor, enumerate all cube pairs, construct the simplicial complex and reproduce eight independent parameter settings of the earlier annulus calculation. The [test suite](test_shells.py) includes exact algebra and numerical controls. The two photographs in [Study 01](../README.md) motivate idealized shapes. They supply no measured channel amplitudes. This study assigns no MeV scale.

## 1. What the chamber commutator measures

Let $X$ contain the three sign columns $\alpha_i=(-1)^{a_i}$ for cube vertices $a$, $D$ multiply by $\alpha_x\alpha_y\alpha_z$, $F$ exchange antipodes, and $Nv=(1,1,1)\times v$. The row for digit $2a_i+b_i$ has signs $(\alpha_i,\beta_i,\alpha_i\beta_i)$. The [original determinant](../ring.py) gives

$$K=DXNX^TD/8,\qquad \widetilde K=DKD=XNX^T/8.$$

Multiplication by parity complements every Walsh mask. This is a Hodge-type correspondence of the Boolean grades. An exterior-algebra Hodge star also requires an orientation convention. Since $X^TDX=0$, these skew rotations annihilate one another. They occupy harmonics $\pm2$ and $\pm1$ respectively on the outer six vertices. On an axial cube vertex both vanish.

Order the two triangles as $e_1,e_2,e_3$ followed by their antipodes. The restricted matrices are $\Pi_+\otimes N$ and $\Pi_-\otimes N$, where $\Pi_\pm=(I\pm\sigma_x)/2$. With this order the triangle rotation is $N/\sqrt3$. Define

$$
Z=(K+\widetilde K)/\sqrt3,\quad P=-Z^2,\quad
T_1=FZ/2,\quad T_2=DZ/2,\quad T_3=DFP/2 .
$$

Here $P$ is the rank-four transverse projector. The anticommutation of $F,D$ and their commutation with $Z$ give $[T_1,T_2]=T_3$ cyclically and $[Z,T_i]=0$. Each $4T_i^2=-P$. The four independent skew matrices span $\mathfrak u(2)$ on this space. In particular

$$\boxed{3D[T_1,T_2]=\frac{\widetilde K^2-K^2}{2}}.$$

Indeed $K-\widetilde K=F(K+\widetilde K)$ and $Z^2=-P$. The equality holds **before** summing displacement bins. The commutator has support at both 1 and 2 because the transverse projector subtracts the triangle mean. Source parity converts its alternating entries to the second radial profile below.

| Sum at each site | Center | Inner | Midpoint | Outer |
|:---|---:|---:|---:|---:|
| $K^2$ | $-6$ | 1 | 1 | $-1$ |
| $\widetilde K^2$ | $-6$ | $-1$ | 1 | 1 |
| Half sum | $-6$ | 0 | 1 | 0 |
| Dual minus original, halved | 0 | $-1$ | 0 | 1 |

For either $A=K,\widetilde K$, $e^{\phi A/\sqrt3}=I+\sin(\phi)A/\sqrt3+(1-\cos\phi)A^2/3$. The flows commute. At mixing angle $\pi/2$ the transverse map is $FZ$, an exchange accompanied by a quarter-turn. The unprojected constant modes stay fixed.

## 2. The 19-site Hodge–Dirac test

Take the 19 displacement sites, all unit-distance edges and all elementary triangles. The resulting open disk has 19 vertices, 42 edges and 24 faces. Use the counting metric and unweighted coboundaries $d_0,d_1$, with no boundary pinning. This choice of dynamics is an assumption. Orient edges by increasing vertex number, and orient each triangle by its increasing triple.

$$
\mathcal D=
\begin{pmatrix}0&d_0^T&0\\d_0&0&d_1^T\\0&d_1&0\end{pmatrix}.
$$

The $85\times85$ matrix has rank 84. Since $d_1d_0=0$, its square separates the vertex, edge and face Laplacians. Only the constant vertex field is a zero mode. The two radial profiles of Section 1 are sums indexed by displacements. They alone do not specify this propagation operator.

### Reduction to three radial amplitudes

On each ring use the phase $e^{im\theta}$ with angles $j\pi/3$ on the inner and outer rings, and an offset of $\pi/6$ on the midpoint ring. For $m=1,2$ the center amplitude is zero. Two staggered links contribute $2\cos(m\pi/6)=c_m$. The vertex Laplacian reduces to

$$
L_m=\begin{pmatrix}
6-2\cos(m\pi/3)&-c_m&-1\\
-c_m&4&-c_m\\
-1&-c_m&3
\end{pmatrix}.
$$

| Modes | Characteristic polynomial | Eigenvalues |
|:---|:---|:---|
| $\pm1$ | $t^3-12t^2+40t-26$ | 0.85257, 4.81856, 6.32887 |
| $\pm2$ | $(t-2)(t^2-12t+34)$ | 2, 4.58579, 7.41421 |

These polynomials have no common root. A linear map intertwining the two radial blocks must vanish. In particular, a chamber generator exchanging these harmonics cannot be a symmetry of this vertex propagation.

### Robustness under reweighting

Allow any positive edge weights invariant under a $60^\circ$ rotation. The code treats all seven edge orbits independently, including the two directions of staggered links. With the vertex metric fixed, the two traces satisfy

$$\operatorname{tr}(L_2)-\operatorname{tr}(L_1)=2w_{\rm inner}>0.$$

Only the edges within the inner ring contribute an angular term on the diagonal. Thus tuning positive orbit weights cannot make the sectors isospectral. Other complexes, signed links or a different propagation law require a separate derivation.

## 3. When a sextic is allowed and when it fails

Write $v=(x,y,z)$, $x+y+z=0$, $r=|v|$, $w=Nv$, $I_3=xyz$, and $\Delta=w_xw_yw_z$. Measure $\theta$ from $(2,-1,-1)/\sqrt6$. The discriminant of the cubic with roots $x,y,z$ gives

$$
\Delta^2+27I_3^2=r^6/2,\quad
I_3^2=\frac{r^6}{108}(1+\cos6\theta),\quad
\Delta^2=\frac{r^6}{4}(1-\cos6\theta).
$$

For even permutation-invariant polynomials on the plane, the elementary symmetric generators reduce to $r^2$ and $I_3^2$. The first angular dependence is of degree six. A single chamber can admit the cubic, and nonanalytic directional costs need not obey a polynomial degree rule. A quartic in unrestricted three-dimensional space can also distinguish directions.

Direct expansion gives $\sum w_i^4=9r^4/2$ and $\sum w_i^6=27r^6/4+3\Delta^2$. Pinning the six main radii to 2 in the channel $p$-norm gives

$$r_{\rm mid}(p)=\frac{2\sqrt3}{(1+2^{p-1})^{1/p}}.$$

The values for $p=2,4,6,\infty$ are $2,2,1.934216,\sqrt3$. In particular the sixth power of the channel norm corresponds to $\lambda=4/9$ in $V=r^6+\lambda\Delta^2$.

### Sharp convexity bound for the homogeneous proposal

Set $a=1+\lambda/4$, $b=\lambda/4$ and $f=a-b\cos6\theta$. The Hessian of $V=r^6f$ in the orthonormal polar frame is

$$r^4\begin{pmatrix}30f&5f'\\5f'&6f+f''\end{pmatrix},
\quad\det=180r^8(a^2-5b^2+4ab\cos6\theta).$$

Checking the angular endpoints and the radial entry gives precisely $-2/3\le\lambda\le1$ for convexity. Among these laws the smallest midpoint radius at level 64 is $2(3/2)^{-1/6}=1.869311$.

The prescribed $\sqrt3$ midpoint requires $\lambda=74/27$. The tangential Hessian entry there is $6r^4(1-\lambda)<0$. At $15^\circ$ the fitted sextic radius is 1.833392, whereas the straight hexagon side has radius 1.793151. This rules out the proposed homogeneous law as a convex realization of the entire hexagon. A sextic correction added to a larger energy must be tested using the full Hessian.

## 4. Testing the vacancy cost and AQUAL

[Proof 27](../../../proofs/collective-tetrad-settlement/PROOF.md) uses one collective magnitude $b$ and $W(b)=-b-\log(1-b)$. The normalized tetrahedral frame sends a transverse $v$ to $(0,x,y,z)$ and $Nv$ to $(0,w_x,w_y,w_z)$. Both norms are independent of angle at fixed radius. The drained and bound scalar laws $x(1-\mu)^{1+b_{\rm branch}}=\mu$ also depend only on magnitude. None forces a local sixfold term. A driven boundary can still select an orientation.

### A conditional convex route to straight sides

Give each of the three active channels two opposed shares $(1\pm t w_i)/2$, and sum their vacancy costs. This is an extra assumption of separate channel limits. Subtracting the zero-drive costs gives exactly

$$
E_t=-\sum_i\log(1-t^2w_i^2)
=-\log\left[(1-3t^2r^2/2)^2-t^6\Delta^2\right]
$$

on $|tw_i|<1$ for every channel. Each summand is strictly convex in its argument. For $t>0$ the circulation map is injective on the plane, so this energy is strictly convex there. Its expansion is $3t^2r^2+9t^4r^4/4+t^6(9r^6/4+\Delta^2)+O(t^8r^8)$. The sextic term therefore arises without selecting a separate angular coefficient.

Let $h=\sqrt6\,t$ be the largest absolute channel load on a main ray at radius 2. The pinned contour has product $(1-h^2)^2$. Its midpoint radius is 1.993936 at $h=0.5$, 1.864264 at 0.9 and 1.748931 at 0.99. As $h$ tends to one, the product tends to zero. Monotonicity along rays forces approach to the first channel limit, the hexagon $\|Nv\|_\infty=\sqrt6$. The circle is the limit as $h$ tends to zero. No identification of $h$ with the AQUAL share has been derived.

### Direct angular test on the earlier field solutions

For the second-order potential $U=c_0+c_4H_4+c_6H_6$ in Study 03, $H_4=-1/10$ everywhere on the unit transverse circle. The only variation of $H_6$ comes from $I_3^2$. At the **same radius** the six main directions minus the six intermediate directions give

$$G=U(0)-U(\pi/6)=c_6/54.$$

At inner share 0.5, observation radius 2 and outer radius 8, the dimensionless gaps are 0.000991790 drained and 0.000305081 bound with the same unit tensor normalization. Use inversion averaging to cancel an odd first-order drive. Higher harmonics could contaminate this difference.

With $D_d$ the d doublet minus triplet, the f singlet and axial triplet shifts relative to the cyclic triplet are $F_s=-7D_d/11+720G/1573$ and $F_a=28D_d/55+480G/1573$. Both identities reproduce all eight examples. These are fixed-radius angular responses. Atomic energies require radial matrix elements and physical coupling.
