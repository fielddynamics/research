# Every extremal Pascal shell has a diamond orbit

The 24 signed words at any dyadic depth map exactly onto a 24-site orbit of the external lattice. The external wave has a nonzero scalar on each of the first three such orbits in the linear engine. Its signs cancel in the spatial mean at every depth. The relation concerns the locations and their symmetry. It does not identify the internal recursion with the time evolution.

## From the six-line register to space

Pair corresponding bits in the [I Ching trigrams](UNIFICATION.md). The alternating [Yang Hui support](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis) consists of all distinct triples $i,j,k$, with missing digit $l$. At depth $n=3+m$ append $m$ copies of $l$. The [extremal exponents](SIGNED_SUFFIX.md) in this word order are $e=(4h,2h,h,h-1)$ with $h=2^m$. Write $S_j$ for the four tetrahedral vectors and $p_n=2^{-n}\sum e_jS_j$ in the representative ordering $0123$.

Each step on the engine's diamond lattice alternates between adding and subtracting one $S_j$. Since $\sum S_j=0$, subtracting a common number from all four coefficients preserves the position. Reflecting the Pascal coordinate and using this freedom gives

$$
y_h=2h\mathbf1-e=(-2h,0,h,h+1),\qquad
x_h=\sum_j y_{h,j}S_j=-2^np_n=(-4h-1,-2h-1,1-2h).
$$

All four entries are distinct and sum to 1. Any representation of the same position by a path must give these coefficients, because a path's coefficient sum must be 0 or 1 and the only ambiguity is a common integer shift. Hence the distance is at least $\|y_h\|_1=4h+1$. Alternating the $2h+1$ positive and $2h$ negative steps attains it. The Gram matrix gives $|x_h|^2=24h^2+8h+3$. Refinement satisfies $y_{2h}=2y_h-(0,0,0,1)$, or $x_{2h}=2x_h-S_3$. The same permutation acts on every digit in this formula. The sign follows the original word order, including when the last two digits are exchanged.

## Phase relation and cancellation

Let $d_j=S_j\cdot q$. In the full alternating orbit, substituting $a_j=\exp(-i d_j)$ into the determinant gives

$$
D_h(q)=\det[a_j^{y_{h,l}}]
=\sum_p\operatorname{sgn}(p)\exp\left(-i q\cdot\sum_l y_{h,l}S_{p(l)}\right).
$$

At $h=1$ this is exactly the [isolated cell's tenth-order phase determinant](ENERGY_REGISTER.md) up to a common phase. More generally $\theta_j=\bar\theta-S_j\cdot q$ gives the same factor $e^{i\bar\theta}$ at every $h$ because $\sum_l y_{h,l}=1$. The higher determinants describe the refined signed geometry. Deriving these coefficients from a deeper internal Hamiltonian would require an additional dynamical result.

The exponential series requires four distinct powers. The first contribution uses $0,1,2,3$. With $\Delta(d)=\prod_{i<j}(d_j-d_i)$ it gives

$$
D_h(q)=-\tfrac12h^3(3h+1)(h+1)\Delta(d)+O(|q|^7).
$$

The leading coefficient comes from $-\Delta(y_h)/12$. Thus no recursive depth supplies an alternating monopole. Any shell whose amplitudes respect the signed symmetry has this cancellation, regardless of its radial strength.

On the compact Pascal geometry the wave vector in this formula must be divided by $2^n=8h$. The last two columns coalesce. Subtracting the third column from the fourth and multiplying by $h$ gives, for $b_j=S_j\cdot q/8$,

$$
\lim_{h\to\infty} hD_h(q/(8h))
=\det\left[e^{2i b_j},1,e^{-i b_j},-i b_j e^{-i b_j}\right]_{j=0}^3 .
$$

The unscaled signed sum vanishes as $O(1/h)$ at fixed $q$. The surviving derivative is tangential because the limiting coordinate pair has equal final weights and their separation is parallel to $S_k-S_l$.

## Actual propagation in the resolved lattice

Launch $z_0=\chi/2$ on central B, with unit resolved hopping, zero contact and zero depth penalty. For the scalar origin at $x_h$ write $o(t)=A(-it)^j/j!+O(t^{j+1})$. The first reachable power counts sparse matrix hops, distinct from the number of intercell bonds.

| $h$ | Cell bonds | Cells simulated | First reachable | First nonzero $j$ | Exact $A$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 147 | 15 | 16 | 48128/729 |
| 2 | 9 | 729 | 27 | 30 | 7522746368/531441 |
| 4 | 17 | 4493 | 51 | 58 | 927369542185309437952/282429536481 |

The first three orders fit $14h+2$. These checks do not establish an all-depth formula. The middle result also holds when the boundary moves from 9 to 11 bonds. The largest calculation uses 593,076 complex coordinates. It only computes the required powers, without integrating a full time history.

For an independent all-depth propagation bound, separate the linear Hamiltonian into within-cell and intercell terms. The hopping operator has norm at most one by the absolute row and column sums of the disjoint resolved ports. In the interaction picture the remaining within-cell evolution is unitary and never crosses a bond. A time-ordered product needs at least $4h+1$ hops to reach the orbit. Therefore the norm of the field restricted to the orbit obeys

$$
\|z_{\mathrm{orbit}}(t)\|\le\sqrt6\sum_{j\ge4h+1}|t|^j/j!.
$$

This bound also holds along a regular nonlinear trajectory by including its actual real contact shifts in the within-cell generator. At fixed time the remote orbits are strongly suppressed. This does not determine the static or long-time response.

Run **OPENBLAS_NUM_THREADS=1 python -B dual16.py**. The verifier checks the JavaScript atlas and diamond coordinates, tests the determinant and its confluent limit, and evaluates the scalar rows of powers of $36H$ in integer arithmetic. A row entry can be discarded if its graph distance to the occupied launch exceeds the remaining multiplication budget. This pruning is exact.
