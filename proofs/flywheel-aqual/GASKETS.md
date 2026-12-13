# Gasket masks, shell operators and transmission

[Return to the proof](README.md) · [Exact verifier](verify_flywheel_aqual.py)

## 1. Which sign belongs to which face?

Use most-significant bit first and $w_i=2a_i+b_i$. Mask $G_m$ omits $m$ in each of three positions. A permutation of three distinct digits has a unique omitted digit. In the sign convention of [the original tensor](../../research/lattice/lattice.py), $K_{012}=+1/2$ in word notation. A word of length three can use at most three of the four labels, so the four masks cover the table. The 24 single-mask entries are exactly the signed support.

Order the six nonaxial triples as the three weight-one triples followed by their complements. Put $N=[(1,1,1)]_\times$. Each entry in the signed-block column denotes a block equal to $N/2$ with all other blocks zero. The last column gives the unsigned restriction to two copies of the zero-sum triangle, with the identity on its two coordinates implicit.

| Omitted digit | Binary condition | Signed block | Unsigned restriction $g_m$ |
|---|---|---|---|
| 3 | No joint one | Top left | $\left(\begin{smallmatrix}-1&1\\1&0\end{smallmatrix}\right)$ |
| 2 | $a\subseteq b$ | Top right | $\left(\begin{smallmatrix}1&-1\\0&1\end{smallmatrix}\right)$ |
| 1 | $b\subseteq a$ | Bottom left | $\left(\begin{smallmatrix}1&0\\-1&1\end{smallmatrix}\right)$ |
| 0 | No joint zero | Bottom right | $\left(\begin{smallmatrix}0&1\\1&-1\end{smallmatrix}\right)$ |

Write $K_m=K\odot G_m$. The two off-diagonal blocks square to zero, with $K_1K_2=K_0^2$ and $K_2K_1=K_3^2$. The omitted digits 3 and 0 give displacements at projected radius $\sqrt3$ on the signed support. The other two give radius 1.

On the transverse space set $F=(g_0+g_3+I)/2$ and $D=g_3-g_0$. They exchange the two chambers and multiply them by parity, respectively. Then

$$
 K^2=-\tfrac32(I+F),\qquad
 \widetilde K^2=-\tfrac32(I-F),\qquad
 T_3=DF/2=(g_2-g_1)/2.
$$

These are restricted identities. The two symmetric matrices have characteristic polynomial $x^2+x-1$, hence eigenvalues $-\varphi$ and $1/\varphi$. The two triangular matrices are unimodular shears with $g_0^2=g_1g_2$ and $g_3^2=g_2g_1$. A spectral ratio of a mask is not yet a physical frequency.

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

The flywheel generator $T_1=(K-\widetilde K)/(2\sqrt3)$ commutes with $L$. A state initially trapped cannot acquire an odd component under this generator alone. As a controlled alternative, add an explicit parity perturbation $\eta D$ to the six-site block. On the four transverse coordinates,

$$
 (L+\eta D-7I)^2=(1+\eta^2)I .
$$

Each root $7\pm\sqrt{1+\eta^2}$ occurs twice. In either transverse direction the perturbation is the two-by-two matrix with diagonal $8,6$ and off-diagonal $-\eta$ in the even and odd basis. For a unit upper eigenvector the squared corner sum is $1-1/\sqrt{1+\eta^2}$. This follows because $R$ multiplies the norm of the odd component by $\sqrt2$. This testable perturbation changes the operator. No such coefficient has been identified in the native graph.

## 4. Why pooling is a separate question

The scalar $2/3$ comes from the static quadratic reduction. The spectral map $\lambda(6-\lambda)$ concerns eigenvalues. The ratio $2/\sqrt3$ concerns projected lengths. They describe different operations. The proof uses the first one to normalize a collective cost and directly tests the failure of four independent costs. The paper derives the result for arbitrary depth and the verifier explicitly checks the four, sixteen and sixty-four child maps.
