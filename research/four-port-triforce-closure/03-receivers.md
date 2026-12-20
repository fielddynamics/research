# Receivers, the three grades and the value of G

## Space and coordinates

Write $J_4=\mathbf1\mathbf1^T/4$, $P_k=I_{4^k}\otimes(\mathbf1\mathbf1^T/4^{3-k})$ for $k=0,1,2,3$ with the all-ones vector in the second factor of length $4^{3-k}$. Put $D_k=P_k-P_{k-1}$ for $k=1,2,3$. The rotation $g$ multiplies each digit by $\omega$. Its permutation matrix $G$ gives $Q=(I+G+G^2)/3$. These projectors commute and the following dimensions follow by orbit counting.

$$
\dim Q=22,\quad \dim QP_2=6,\quad
\dim QD_1=1,\quad \dim QD_2=4,\quad \dim QD_3=16.
$$

Here dimensions mean ranks. The 21-station space is $V=\operatorname{im}(Q-P_0)$. The verifier constructs an orbit indicator matrix $B$ with Gram matrix $\operatorname{diag}(1,3,\dots,3)$. Restriction uses $(B^TB)^{-1}B^T T B$ and checks the intertwining identity. The normalized binary Walsh matrix in each digit is

$$
 h=\tfrac12\begin{pmatrix}1&1&1&1\\1&-1&1&-1\\1&1&-1&-1\\1&-1&-1&1\end{pmatrix}.
$$

For $H=h^{\otimes3}$ one has $HGH=G^2$, so the two permutations have identical orbits. Removing the zero frequency and transforming back gives an orthogonal contrast basis.

## Which average is removed?

Use the central-zero bond $T=I_{16}\otimes W$. Its invariant spectrum has multiplicities $6,6,10$ for $7/9,1/3,-2/9$. The dark projector is $Q[I_{16}\otimes(I-J_4-dd^T/12)]$, $d=(3,-1,-1,-1)^T$. Its image has dimension 10 and zero projection onto prefix averages. The remaining twelve dimensions form six bright pairs. The six independent transitions to prefix means are computed in [the address analysis](02-addresses.md).

In the companion experiment the polynomial $X^3+X^2+X+\omega$ gives the forward address permutation $M(a,b,c)=(b+a,c+a,\omega a)$ for coefficients in descending powers. The code verifies $M^{21}=G$ and order 63. Apply the listed receiver first and $M$ second. The ranks below measure the image of the initial 21-dimensional contrast space in the full invariant space. The spectral radii are numerical approximations on that 22-dimensional space.

| Receiver | Operator before routing | Ranks after 1, 2, 3, 4, 21 steps | Spectral radius |
|---|---|---|---:|
| Local removal A | $D_3TD_3$ | 16, 12, 9, 7, 7 | 0.3893101205 |
| Global removal | $(I-P_0)T(I-P_0)$ | 21, 21, 21, 21, 21 | 0.6506892127 |
| Retention B | $T$ | 21, 21, 21, 21, 21 | 0.7177912207 |

Local removal annihilates all five coarser contrasts on the first step. Global removal keeps them. Retention permits exchange with the mean and still contracts every input asymptotically. None of these three rules yields a scalar return at step 21. Equality of two consecutive image ranks implies stable image dimension for all later powers of the same endomorphism.

With the chapter's pullback $f(x)\mapsto f(L^T x)$ and central digit $c=a$, local removal instead gives ranks $16,12,11,10,10,10$ at steps 1 through 6 and 10 at step 21. The change $S(a,b,c)=(a,b,c+a)$ gives $S^2=I$ and commutes with $G$. Changing coordinates throughout sends $MT$ to $(SMS)(STS)$ and leaves ranks unchanged. Keeping a switch fixed while changing which digit is central can change the dynamics.

## Joint decomposition

In central-zero coordinates the one-digit bright projector is $E=J_4+dd^T/12$. Its complement $Z=I-E$ selects lateral circulating modes. For $m=0,2,3$, sum all tensor products of three factors with exactly $m$ copies of $Z$ and the other factors $E$ to form $R_m$. Each factor commutes with $J_4$ and the simultaneous rotation. Consequently the intersections have dimensions $\operatorname{tr}(QD_kR_m)$.

| Grade | All bright | Two circulating | Three circulating | Total |
|---|---:|---:|---:|---:|
| Face | 1 | 0 | 0 | 1 |
| Channel | 2 | 2 | 0 | 4 |
| Subchannel | 4 | 10 | 2 | 16 |
| Total | 7 | 12 | 2 | 21 |

For example, the all-bright basis selects a constant or $d$ at each digit. The last occurrence of $d$ gives the grade. At grade two the two opposite-charge pairs contribute two more dimensions. At grade three the remaining ten opposite-charge combinations and both equal-charge triples complete the count. Thus the four middle stations span two bright and two paired circulating directions. The sector counts alone cannot assign the middle-grade sign.

The stable image of local removal A under the companion switch and the seven all-bright contrasts have zero intersection. In the verifier, let $U$ denote the fourth power of that local step on $V$. Both $U$ and $(I-R_0)U$ have rank seven. The projection onto the complement is therefore injective on the stable image. This statement depends on the stated routing and coordinate conventions.

## The gravitational calibration

For a diagonal amplitude transmission in the routed basis, the complete circuit multiplies intensity by $\mathcal P=|\det T|^2=\prod_i p_i$ where $p_i=|t_i|^2$. With a common fractional intensity adjustment $e$ the finite-pass responses in [Proof 35](../../proofs/hadamard-gravity/) are

$$
 F_E(T,e)=\mathcal P(1+e)^{17},\qquad
 F_U(I,e)=(1+e)^{17}(1-e)^4.
$$

Their slope ratio at zero is $17\mathcal P/13$. For a scan of separate intensities the four marks are $1,4,14,16$ modulo 21. The circulant scan matrix $B_s$ becomes a five-mark incidence matrix $A_s=B_s+I$ by adding position zero. Every nonzero difference occurs once, giving $A_s^TA_s=4I+\mathbf1\mathbf1^T$. Therefore $\|A_s z\|\ge2\|z\|$ and $B_s z=0$ forces $z=0$. Intensities can be recovered without identifying the transmission route.

The scalar field hypothesis gives $\nabla^2\phi=4\pi g\rho/(\kappa m_e)$ and $V(r)=-\hbar c(g^2/\kappa)m_1m_2/(m_e^2r)$. Assuming $g^2/\kappa=17\mathcal P/13$ and $\mathcal P^{1/21}=\alpha$ yields

$$
 G_{\rm tree}=\frac{17}{13}\alpha^{21}\frac{\hbar c}{m_e^2},\qquad
 G_{\rm trial}=G_{\rm tree}\left(1+\frac{\alpha}{2\pi}\right).
$$

At $\alpha^{-1}=137.035999177$ and $m_e=9.1093837139\times10^{-31}$ kg, these are 6.66647654 and 6.67421905 in units of $10^{-11}$ SI. The comparison value is $6.67430\pm0.00015$. The discrepancies are about 52 and 0.54 standard uncertainties. The trial changes the whole ratio once. Changing both couplings alone would introduce the square of the factor. The numerical comparison motivated the trial, so it supplies no independent validation. A common geometric mean also leaves the individual gains undetermined.
