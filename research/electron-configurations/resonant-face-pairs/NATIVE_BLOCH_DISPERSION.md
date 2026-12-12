# Native lattice propagation of the balanced modes

The [local resonance audit](TORSION_RESONANCE.md) found identical \(d\)- and \(f\)-sector pole sets both in the local Stage VII model and at the zone centre of the Stage IX Flower lattice. This test keeps the inherited Stage IX Hamiltonian and both versions of its matched-face port. It varies only the Bloch wave vector. The result gives a propagation-induced spectrum and the surviving flat modes. The lattice links in this model are spatial matched-face links. [Native Bloch operator](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-hydrogen-recruitment/native_cell.py)

## Exactly flat modes at finite wave vector

Let \(D\) be the five-dimensional space of ordered-pair arrays \(x\) with \(x_{ii}=0\) and zero row and column sums. In an isolated Stage IX cell the two chambers carry copies of \(D\). The local chamber operator is \(I\) on each copy and the inherited cross block is \(-\tau_D\), where \(\tau_D x=x^{\mathsf T}\). Both facts are from the [native face-pair calculation](README.md). In the two-cell Bloch operator, write the four chamber slots as \(A_1,B_1,A_2,B_2\), suppressing their ordinary Origin coordinates when the arrays are in \(D\).

In the filtered port the vector of weights is \((1,1,1,6)\) on the three outer tiles and one central tile of each contact. It has zero read on \(D\), so the intercell block annihilates all these modes at every wave vector. The \(0,2\) poles in this sector are exactly flat for the filtered lattice.

For the full port, the outer block is \(2(J_3-I_3)/9\). It acts by \(-2/9\) on an outer row of sum zero. The central-coordinate response to that row is also zero. Consequently the intercell \(A_1\)–\(B_2\) block acts from a balanced \(B_2\) array as \(sR_\zeta\), where \(s=2/9\), \(R_\zeta x\) multiplies row \(i\) by \(\zeta_i=\exp(i n_i\cdot k)\), and \(n_i\) are the tetrahedral sign vectors. The minus sign in the hopping convention converts the port eigenvalue to \(+s\).

Row phase multiplication preserves zero row sums. It preserves zero column sums on precisely

$$
D_\zeta=\ker M_\zeta,\qquad (M_\zeta x)_j=\sum_i\zeta_i x_{ij},\quad x\in D .
$$

The output has zero total sum, so \(\dim D_\zeta\geq2\) for every wave vector. For any \(x\in D_\zeta\), use the four profiles
\((R_\zeta x,\tau_D R_\zeta x,\tau_D x,x)\) in the four chamber slots. On the scalar amplitudes multiplying those profiles, the full lattice reduces exactly to the chain \(B_1\!-\!A_1\!-\!B_2\!-\!A_2\) with on-site energy \(1\) and bond strengths \(-1,s,-1\). Each eigenvalue of that chain is

$$
\lambda=1\pm\frac{\sqrt{82}\pm1}{9},
$$

where the two signs are independent. Thus every one of the four zone-centre poles has **at least two exactly flat Bloch eigenvectors at every wave vector**.

The dimension of the constructed space can be given exactly. A vector \(y\) in the algebraic cokernel of \(M_\zeta\) must make the bilinear read of every balanced rectangle vanish. Taking distinct rows \(i,l\) and their two complementary columns \(j,m\) gives \((\zeta_i-\zeta_l)(y_j-y_m)=0\). Whenever two rows have unequal phases, this ties the two complementary column values together. For phase multiplicities \(2+2\), \(2+1+1\), or \(1+1+1+1\) the graph of these column ties is connected. The cokernel then consists of constants and \(M_\zeta\) has rank three. For \(3+1\) the graph ties three column labels and leaves the fourth free. The map is proportional to the remaining distinct row, which has two independent values, so the rank is exactly two. For equal phases the map is zero. Therefore the constructed flat multiplicity per branch is two for generic \(k\), three along a generic body diagonal, and five when all phases coincide. Accidental eigenvalue coincidences with additional modes are outside this dimension count.

## Leading dispersion and the column-read map

Write \(k=t n\) with \(n\) real and \(q_i=n_i\cdot n\). The weighted column read at first order is \(M_n x=x^{\mathsf T}q\). Let \(K_n=M_n^\dagger M_n\) on \(D\). The five-dimensional cluster at each zone-centre energy has no linear shift, and its quadratic effective operator is \(a_\lambda K_n\). The number \(a_\lambda\) follows from the inherited bright-sector resolvent.

To derive the factorization, let \(R\) be the eight-dimensional space of zero-diagonal arrays with zero row sums, and \(C:R\to\mathbf1^\perp\) its ordinary column-sum map. The adjoint satisfies \((C^\dagger y)_{ij}=y_j+y_i/3\) for \(i\ne j\), so \(CC^\dagger=(8/3)I\) and the projector onto \(R\ominus D\) is \(3C^\dagger C/8\). If \(Q=\operatorname{diag}(q_i)\) acts by row multiplication, the squared norm of the part of \(Qx\) outside \(D\) is therefore \(3\|M_nx\|^2/8\).

Choose a normalized real chain eigenvector \(v\) in the gauge with the two intrachamber-pair signs removed, and write \(v_A,v_B\) for its \(A_1,B_2\) entries. The linear Bloch derivative contributes \(isQ\) and its adjoint on the intercell bond. Its compression to the cluster is zero because the two endpoint copies enter with opposite imaginary signs. In the dark space, replacing the row phase by the exponential of the compressed \(Q\) would be a pure rephasing of an entire cell after the chain gauge change. Thus the dark-sector virtual contribution cancels the term proportional to the square of the compressed \(Q\). The Taylor coefficient that remains directly from the hopping is \(-s v_Av_B\) times the Gram of the part of \(Qx\) outside \(D\).

The remaining first-order coupling goes to \(R\ominus D\), a single tetrahedral vector representation at each affected endpoint. Let \(\hat y\) be any unit vector of \(\mathbf1^\perp\) and \(z=\sqrt{3/8}C^\dagger\hat y\) its unit lift to \(R\ominus D\). Form \(w\) by inserting \(v_B z\) at \(A_1\), \(-v_A z\) at \(B_2\), and zeros elsewhere. Tetrahedral symmetry makes the compression of the bright-sector resolvent to the resulting three-dimensional input scalar. Hence

$$
a_\lambda=\frac38\left[-s v_Av_B+s^2\langle w,(\lambda-H_{\rm bright})^{-1}w\rangle\right].
$$

The calculation uses the full \(72\)-coordinate \(H(0)\). Each \(\lambda\) is isolated from the bright spectrum: the verifier computes the integer characteristic polynomial of \(9H(0)\) and checks that the branch quartic
\((z-9)^4-166(z-9)^2+6561\) has exactly multiplicity five in it, with no common factor in the remaining polynomial.

## What spreads and what stays equal

There is a closed form for the geometric part of the dispersion. Use the tetrahedral isometry \(N/2\) from \(\mathbb R^3\) to zero-sum column vectors, with rows \(n_i\). A normalized \(d\)-sector profile can be represented by the three matching values \(y_i/2\), where \(\sum y_i=0\). In these coordinates \(M_d y=2\operatorname{diag}(n)y\). The \(f\)-sector profile can be represented by \((n_i\times n_j)\cdot z/(2\sqrt8)\), for which \(M_f z=\sqrt2(z\times n)\). The full column Gram on the three output coordinates is therefore

$$
M_nM_n^\dagger
=2|n|^2 I+4\operatorname{diag}(n_i^2)-\frac{10}{3}nn^\mathsf{T}.
$$

This operator's nonzero eigenvalues are those of \(K_n\). The normalized quadratic centroid of either angular sector is \(4a_\lambda |n|^2/3\), since the traces of the respective compressed Grams divided by their dimensions \(2,3\) are both \(4|n|^2/3\). Nevertheless the \(d\) and \(f\) spaces mix in the moving branches:

$$
\left\|M_d^\dagger M_f\right\|_F^2
=8\left(|n|^4-\sum_i n_i^4\right).
$$

That block is zero on a cube axis and nonzero off the axes. The spread of the shifts has an exact cubic signature,

$$
\operatorname{tr}K_n^2=\frac{232}{9}|n|^4-\frac{32}{3}\sum_i n_i^4.
$$

For unit \(n\), this is \(872/45-(32/3)H_4(n)\), where \(H_4(n)=\sum_i n_i^4-3/5\) is also the cubic harmonic of the [AQUAL mode-conversion calculation](../../aqual/tetrahedral-mode-conversion/). Here it controls the spread and the degree of angular mixing. It produces zero difference between the two projected centroids at quadratic order.

## Parameter-free calculation in the inherited model units

| Zone-centre pole | \(a_\lambda\) |
| ---: | ---: |
| \(-0.117265015\) | \(+0.015327111\) |
| \(+0.104957207\) | \(-0.031347025\) |
| \(+1.895042793\) | \(+0.021074050\) |
| \(+2.117265015\) | \(-0.022207347\) |

For example, the lowest cluster has leading shifts \((0,0,0.03065422,0.03065422,0.04087230)|k|^2\) on a cube axis and \((0,0,0,0.05109037,0.05109037)|k|^2\) on a body diagonal. The verifier computes the coefficients directly from the resolvent, tests the full-matrix eigenvectors of the flat branches at finite momenta, and checks the quadratic shifts by independent small-momentum diagonalization. The construction of the two Bloch kernels was also cross-checked against the archived native cell matrices at 13 momenta per kernel.

## The centroids separate at fourth order

Since the moving modes generally mix, define the \(d/f\) centroids using the zone-centre probes transported into their isolated five-mode cluster. If \(P\) has the five zone-centre basis vectors as columns and \(\Pi(k)\) is the nearby spectral projector, use the isometry

$$
U(k)=\Pi(k)P\,[P^\dagger\Pi(k)P]^{-1/2}.
$$

Take the normalized traces on the transported doublet and triplet of \(U(k)^\dagger H(k)U(k)\). This defines an angular-probe centroid for each family even at directions where individual eigenvectors have mixed character.

The verifier calculates the quartic coefficient by expanding the resolvent on a contour around the cluster. Writing \(H=\sum_{j\geq0}t^jH_j\), \(R_0(z)=(z-H_0)^{-1}\), the higher terms obey \(R_n=R_0\sum_{j=1}^n H_jR_{n-j}\). Contour integration of \(P^\dagger R_nP\) gives the coefficients of \(S=P^\dagger\Pi P\); a factor \(z-\lambda\) gives the coefficients of \(B=P^\dagger(H-\lambda)\Pi P\). Since \(S_1=B_0=B_1=0\), the operator at order four is

$$F_4=B_4-\tfrac12(S_2B_2+B_2S_2).$$

The centroid contrast is even in \(k\) by real hopping and is tetrahedrally invariant. At degree four those symmetries allow only \(|k|^4\) and \(\sum_i k_i^4\). On a body diagonal the contrast vanishes wherever the cluster remains isolated. In the chain gauge, the three flat profiles there have a zero distinct row and are an invariant profile space at every cell position. The remaining two-dimensional profile space carries the standard representation of the three coordinate permutations fixing the body diagonal. The cluster operator is scalar on that active space, and its projection has equal normalized trace on the two angular probes, as follows from the column Gram at that direction. Thus the quartic difference has the angular form

$$
\overline E_f-\overline E_d
=c_\lambda\,\frac{3\sum_i n_i^4-1}{2}\,|k|^4+O(|k|^6).
$$

The direction factor is the same cubic function \(H_4\) up to scale and an additive constant. The native contour calculation gives the following coefficients along a cube axis.

| Zone-centre pole | \(c_\lambda\) |
| ---: | ---: |
| \(-0.117265015\) | \(-0.001409886\) |
| \(+0.104957207\) | \(-0.010988666\) |
| \(+1.895042793\) | \(-0.000668746\) |
| \(+2.117265015\) | \(+0.000008835\) |

The script checks the coefficients at multiple contour radii and compares them with an independent direct diagonalization of the transported cluster. The first three pole families have a lower \(f\)-probe centroid on the cube axis at small momentum, while the highest family reverses the ordering. For the same \(|k|\), the face-diagonal contrast is one quarter as large to this order.

The native spatial lattice thus lifts part of the fivefold degeneracy at finite momentum and produces a direction-dependent \(d/f\) centroid shift at fourth order. These are collective band energies in the inherited units. An atomic prediction requires radial confinement and an electron coupling that specifies how those bands are sampled.

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
python verify_native_bloch.py
~~~
