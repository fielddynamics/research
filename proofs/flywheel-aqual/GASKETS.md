# Gasket masks, shell operators and transmission

[Return to the proof](README.md) · [Supplement A](supplementary/sierpinski_axial_reconstruction.pdf) · [Exact verifier](verify_flywheel_aqual.py)

## 1. Which sign belongs to which face?

Use most-significant bit first and $w_i=2a_i+b_i$. Mask $G_m$ omits $m$ in each of three positions. A permutation of three distinct digits has a unique omitted digit. In the sign convention of [the original tensor](../../research/lattice/lattice.py), $K_{012}=+1/2$ in word notation. A word of length three can use at most three of the four labels, so the four masks cover the table. The 24 single-mask entries are exactly the signed support.

Use chamber order $(S,-S)$, with $S$ the four positive-parity sign rows. The binary labels are $(0,3,5,6,7,4,2,1)$. Delete labels 0 and 7 to obtain $(3,5,6,4,2,1)$. This puts the complements of the weight-one triples first. The original lattice study used the reverse chamber order. The change conjugates both chamber indices by the exchange matrix.

Put $N=[(1,1,1)]_\times$. On the six remaining sites each signed block below equals $N/2$ with all other blocks zero. The last column gives the unsigned restriction to two copies of the zero-sum triangle, with the identity on its two coordinates implicit.

| Omitted digit | Binary condition | Signed block | Unsigned restriction $g_m$ |
|---|---|---|---|
| 0 | No joint zero | Top left | $\left(\begin{smallmatrix}-1&1\\1&0\end{smallmatrix}\right)$ |
| 1 | $b\subseteq a$ | Top right | $\left(\begin{smallmatrix}1&-1\\0&1\end{smallmatrix}\right)$ |
| 2 | $a\subseteq b$ | Bottom left | $\left(\begin{smallmatrix}1&0\\-1&1\end{smallmatrix}\right)$ |
| 3 | No joint one | Bottom right | $\left(\begin{smallmatrix}0&1\\1&-1\end{smallmatrix}\right)$ |

Write $K_m=K\odot G_m$ after deleting the axial rows and columns from both factors. The two off-diagonal blocks square to zero, with $K_1K_2=K_0^2$ and $K_2K_1=K_3^2$. The omitted digits 3 and 0 give displacements at projected radius $\sqrt3$ on the signed support. The other two give radius 1.

On the transverse space the chamber factors are $\sigma_x=(g_0+g_3+I_2)/2$ and $\sigma_z=g_3-g_0$. With the identity on the zero-sum triangle understood, the following identities hold on that four-dimensional space.

$$
 K^2=-\tfrac32(I+\sigma_x),\qquad
 \widetilde K^2=-\tfrac32(I-\sigma_x),\qquad
 T_3=\sigma_z\sigma_x/2=(g_2-g_1)/2.
$$

In the eight-site basis define $D=\sigma_z\otimes I_4$, $\mathcal P=I_2\otimes P$, and $\mathcal H_\perp=I_2\otimes(P-Q)$ as in Supplement A. The bare masks preserve the four transverse contrasts. For the full six-dimensional contrast space use $\mathcal P G_m\mathcal P$. The rotor $e^{\pi T_1}=I_8-\mathcal H_\perp+\sigma_x\otimes A$ transfers and rotates transverse inputs while leaving the axial and mean coordinates fixed.

The two symmetric matrices have characteristic polynomial $x^2+x-1$, hence eigenvalues $-\varphi$ and $1/\varphi$. The two triangular matrices are unimodular shears with $g_0^2=g_1g_2$ and $g_3^2=g_2g_1$. A spectral ratio of a mask is not yet a physical frequency.

## 2. Projecting the six signed locations

An address with contractions $p\mapsto(p+s_i)/2$ applied from the innermost letter to the outermost has centre $(4s_i+2s_j+s_k)/8$. For three distinct letters, its small tetrahedron touches the corresponding parent face. Its centre is inside the parent volume. Project orthogonally into the face plane before identifying the following ring. With unit-radius face vertices $v_i+v_j+v_k=0$ the projected offsets are $(3v_i+v_j)/8$. Their radius is $\sqrt7/8$ because $v_i\cdot v_j=-1/2$.

The six signs alternate around the circle. Their consecutive squared distances alternate between $3/64$ and $12/64$, by interchanging the second and third labels or the first and second. Thus the six projected locations do not form a regular hexagon. The projected six octahedron vertices are a separate regular hexagon. In the triangular lattice, multiplication by 2 and by $1-\omega$ for $\omega=e^{2\pi i/3}$ has scale 2 and $\sqrt3$, with angles 0 and $-30^\circ$. Their ratio $2/\sqrt3$ describes the earlier geometric comparison. It does not set the nonlinear cost.

## 3. Exactly what can leave the cavity?

For the midpoint block $L=8I-R^TR$ the corner resolvent is

$$
 R(L-\lambda I)^{-1}R^T =
 \frac{6}{2-\lambda}\frac{J_4}{4}+
 \frac{2}{6-\lambda}\left(I-\frac{J_4}{4}\right).
$$

There is no pole at 8 because $RK=0$. The eliminated stiffness at zero is $(8/3)P$ for the unnormalized graph Laplacian. The relative stiffness is $2/3$ since the parent stiffness is $4P$. Ordinary spectral decimation cannot be evaluated by division at 2, 6 or 8. At 8 the corner Schur prefactor vanishes. At 6 the corner maps of different cells can cancel at a shared vertex. Nonzero local transmission does not establish a travelling wave.

The flywheel six-site generator $T_{1,6}=(K-\widetilde K)/(2\sqrt3)$ commutes with $L$. A state initially trapped cannot acquire an odd component under this generator alone. As a controlled alternative, add an explicit parity perturbation $\eta D_6$ with $D_6=\mathrm{diag}(I_3,-I_3)$ to the six-site block. On the four transverse coordinates,

$$
 (L+\eta D_6-7I)^2=(1+\eta^2)I .
$$

Each root $7\pm\sqrt{1+\eta^2}$ occurs twice. In either transverse direction the perturbation is the two-by-two matrix with diagonal $8,6$ and off-diagonal $+\eta$ in the even and odd basis. For a unit upper eigenvector the squared corner sum is $1-1/\sqrt{1+\eta^2}$. This follows because $R$ multiplies the norm of the odd component by $\sqrt2$. This testable perturbation changes the operator. No such coefficient has been identified in the native graph.

## 4. Why pooling is a separate question

The scalar $2/3$ comes from the static quadratic reduction. The spectral map $\lambda(6-\lambda)$ concerns eigenvalues. The ratio $2/\sqrt3$ concerns projected lengths. They describe different operations. The proof uses the first one to normalize a collective cost and directly tests the failure of four independent costs. The paper derives the result for arbitrary depth and the verifier explicitly checks the four, sixteen and sixty-four child maps.
