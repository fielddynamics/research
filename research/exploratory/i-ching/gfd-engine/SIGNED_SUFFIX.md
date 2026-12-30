# What a refined Pascal sign transmits

**Every conditioned suffix produces one oriented tetrahedral triangle in the parent amplitudes.** Its shape stays fixed under isolated linear GFD evolution. The scalar envelope has six frequencies for opposite chamber signs and five for equal signs. In the latter case a sixth frequency is exactly hidden from the parent. This separates a static Walsh label, a circulating field and a propagating parent read.

## Which labels survive refinement?

Start with the [paired I Ching lines and Yang Hui support](UNIFICATION.md). Write $X_{ijk,f}=\varepsilon_{ijkf}$ for the four signed columns in word order, each with six nonzero entries. In the dyadic multinomial construction with $h=2^m$ and depth $3+m$, the largest one, two and three bins sum to at least $4h,6h,7h$. The extremal profile $(4h,2h,h,h-1)$ attains these lower bounds. Convexity of log factorial therefore maximizes the coefficient there. Its 24 words are $ijkf^m$, with $f$ the missing digit. This extends the [original signed register](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis).

Give each extremal word its permutation sign and divide the state by $\sqrt{24}$. Under the normalized Hadamard transform on each digit, an output suffix $y$ of length $m$ contributes the prefix vector

$$
-2^{-m}\,X_{\tau}/\sqrt6,\qquad \tau=y_1\oplus\cdots\oplus y_m .
$$

Indeed the character product equals the character at $\tau$. The remaining sum is the determinant of four Walsh rows, giving the signed column. The empty XOR is zero. For $m\ge1$ each XOR class contains $4^{m-1}$ suffixes. Thus every depth already gives four orthogonal conditioned states of equal total probability. Ignoring the suffix gives the density matrix $XX^\top/24$. A unit projection onto a single uniform XOR class instead has amplitude norm $1/2$. The unnormalized sum over that class grows with the norm of the summing vector. This alone provides no dynamical gain.

## Launch the actual 132-coordinate engine

Use the [native isolated Hamiltonian](MODEL.md) with $g=\omega=0$ and unit internal hopping. Reorder $X$ into tile order $(f,i,j)$ with $f=i\oplus j\oplus k$, calling the reordered matrix $U$. Launch $V_\sigma c/\sqrt{12}$, where $V_\sigma=(U,\sigma U,0)^\top$ denotes vertical stacking of the two chambers and four zero origins, $\sigma=\pm1$, and $c$ is a unit vector of face amplitudes. Let $P$ be the [36-coordinate parent projection](MEMORY.md).

Use the [Study 21](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/tetrad-comparisons) oriented triangles $T_{ij,f}=\sum_k\varepsilon_{ijfk}$. Stack $T,\sigma T,0$ vertically to form $G_\sigma$. Direct multiplication gives

$$
PV_\sigma=0,\quad PHV_\sigma=G_\sigma,\quad
G_\sigma^\top G_\sigma=4(4I-J),
$$

where $J$ is the matrix of ones. The following stronger equation holds for every time,

$$
P e^{-itH}V_\sigma = F_\sigma(t) G_\sigma.
$$

Here $F_\sigma(0)=0$, $F_\sigma'(0)=-i$. For a frequency variable $r$, the scalar function is fixed by the rational matrix element $P(rI-H)^{-1}V_\sigma=R_\sigma(r)G_\sigma$,

$$
R_-(r)=
\frac{(r-5)(r-4)(r-3)^2}
{r^6-10r^5+12r^4+166r^3-665r^2+844r-284},
$$

$$
R_+(r)=
\frac{(r-4)(r-3)(r+1)}
{r^5-9r^4+3r^3+161r^2-464r+356}.
$$

Each simple pole $\lambda$ contributes $\operatorname{Res}_{r=\lambda} R_\sigma(r)\,e^{-it\lambda}$ to $F_\sigma$. Both transfers vanish at 3 and 4. These are zeros of the projected rational function after cancellation. A zero does not guarantee invertibility of the full matrix at that frequency.

**Exact certificate.** The uniform sum is an eigenvector at energy $3-2\sigma$ killed by $P$. On the other three face directions let $Q_-$ be the displayed sextic denominator and $Q_+$ the displayed quintic denominator times $(r-5)$. Applying $Q_\sigma(H)$ to the three independent column differences gives zero. Stacking those differences and their first five powers of $H$ side by side gives 18 independent vectors by exact Gram determinant. Both polynomials are square-free. Consequently each of the three contrasts has six frequencies. The equations $PH^jV_\sigma=a_j G_\sigma$ for $j=0,\ldots,5$ give the rows below. Multiplying this Laurent series by $Q_\sigma$ determines the numerator exactly.

| Chamber sign | First six moments | Energy 5 fraction of a unit contrast |
|---|---|---:|
| Opposite | 0, 1, −5, 21, −97, 453 | 0 |
| Equal | 0, 1, 3, 29, 103, 821 | 1/12 |

In the equal case let $L=Q_+/(r-5)$. Then $L(H)/L(5)$ on the contrast space projects onto energy 5. Its images vanish under $P$ and their Gram matrix is exactly $1/12$ of the original Gram matrix. Thus the pole cancels in $R_+$. The uniform equal state at 1 and the three projected contrasts at 5 supply a folded-cube spectrum centered at 4. It requires spectral selection. Neither sign supplies a contrast eigenvalue of 6 or 2 at the previous shift.

## Readout and falsifiable comparison

For unit $c$ the measured parent power is

$$
\left\|P e^{-itH}V_\sigma c/\sqrt{12}\right\|^2
=\frac{4-|\sum_f c_f|^2}{3}\,|F_\sigma(t)|^2.
$$

A conditioned XOR class gives $|F|^2$. A normalized contrast gives $4|F|^2/3$. A coherent uniform sum stays invisible. A statistical mixture of any face probabilities gives the same power as a single face, even when the directions balance. Therefore parent power alone cannot identify the XOR class. A directional amplitude read can distinguish the four conditioned faces whenever $F\ne0$.

Run `python -B signed_suffix.py` with NumPy, SymPy and Node. The script checks integer Walsh arrays at depths 3 through 8, certifies the transfer identities and compares the residues with all 36 projected JS engine amplitudes at 81 times for six launches in each parity. The largest parent norm error was below $10^{-14}$. Single-face parent power at $t=1$ was 0.170909397 for opposite signs and 0.064546264 for equal signs.

The suffix calculation prepares a state for the existing engine. It assigns no new microscopic Hamiltonian to the suffix, requires no preferred TIME face and gives no evidence of spontaneous circulation.
