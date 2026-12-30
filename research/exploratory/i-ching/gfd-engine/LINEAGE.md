# A signed child lift across recursive meshes

The four signed modes at refinement depth 2 have a direct formula. Shift the two address slots used in the Pascal sign one step deeper and leave the first channel as the coefficient. The resulting pattern captures all four even energy-6 states. It also gives a sequence of four-dimensional trial spaces at every further depth with a controlled limit.

## One formula for both chambers

Use [Study 19 depth](CHILD_DEPTH.md) $d\ge2$, $n=2^d$, native affine labels $(f,c,a_1,\ldots,a_{d-2},u,v)$, and the [hexagram sign](UNIFICATION.md) in tile order $\chi(f,u,v)=\varepsilon_{u,v,f\oplus u\oplus v,f}$. For a four-component label amplitude $x$ set, in both chambers,

$$
(D_d x)_{f,c,\ldots,u,v}=\chi(f,u,v)x_c,\qquad
D_d^\dagger D_d=3n^2 I,\qquad U_d=D_d/(\sqrt3 n).
$$

Origins vanish. Every final child quartet sums to zero. The choice uses the original one-hit Yang Hui mask and the same orientation at the last two subdivisions. It is a new preparation. The physical refined Hamiltonian is unmodified. The intermediate digits are spectators in this trial pattern.

At depth 1 the [integral folded embedding](folded.py) has the signed part $2\chi(f,c,u)x_c$ and a correction on the bases. Its label is recovered by $C^\top Gx/24=x$ using the channel-grouped sign $C$. The child map keeps the same label and evaluates the sign on $(f,u,v)$. The new sign already cancels at every child center. Every relabeling of the tips acts by the signed permutation on $x$. In particular $U_2 F^\dagger$ is a covariant isometry between the two four-dimensional spaces, restricted to the range of the normalized depth-1 embedding $F$.

At depth 2 the identity $H_2 U_2=6U_2$ and the exact count in [the depth audit](CHILD_DEPTH.md) show that this is the entire even energy-6 sector. Write $J$ for the all-ones matrix. In the common label coordinates the difference of generators is

$$
6I-(5I-J)=I+J.
$$

The three contrasts shift by 1 and the uniform direction by 5. The relative phase disappears. The maps commute with evolution up to one global phase on the whole quartet only at $t\in(\pi/2)\mathbb Z$, the scalar revival times. No uniform refinement can prepare this quartet by evolving longer, since the lifted state starts orthogonal to the entire eigenspace. This also differs from the [extremal repeated suffix](SIGNED_SUFFIX.md), which conditions a Walsh read on the missing digit.

## A boundary calculation at every depth

Write $U_d=B+Y$ with $B$ the entries on subtiles with two internal neighbors and $Y$ the rest. Each active entry occupies one of the six marked boundary subtiles of a triangular block four segments across. Every such block lies within an original primary triangle. The two entries in each of its three corner quartets have opposite values. Along each block edge the two active subtiles occupy the middle two segments.

* Across a boundary between blocks in one primary triangle, adjacent charts exchange the two endpoint labels. This follows at the first central/corner split, and subsequent subdivisions along the shared edge preserve the order within each chart. Opposite signs on the paired subtiles contribute 2 through their unit Laplacian link. Two more internal links to zero sites contribute 2.
* Across primary triangles the contributions satisfy the depth-2 external cancellation separately on each group of four consecutive segments. Subdividing an edge into smaller blocks leaves its ordered endpoint labels unchanged in each chart. The depth-2 sum over incident subtiles is zero, checked on the entire mesh. Thus external hopping contributes $n$ in addition to the two internal links.
* At the remaining sites the two opposite entries cancel at quartet centers. Every active site contributes to a zero total within its primary triangle and thus to zero origin drive.

Each primary has $6(n/4)^2$ active entries. Of these $6(n/4)$ face the original exterior. Consequently

$$
B^\dagger B=(4/n)I,\quad Y^\dagger Y=(1-4/n)I,\quad
H_d U_d=(n+2)B+4Y .
$$

The coefficients in this last identity are local action values. For $d>2$, $B$ and $Y$ separately have a residual. The mean energy is $8-8/n$ and the variance is $(n-2)^2(4/n)(1-4/n)$ for every unit label.

Exactly three corner quartets per primary have both active entries on its exterior. Thus $3n/2-6$ quartets have just one exterior entry. If $P$ reads the next coarser amplitudes by half sums and leaves origins intact, each mixed quartet contributes $(n-2)/2$ times its signed entry to $P H_d U_d$. For every unit label the first parent power is

$$
\|P e^{-itH_d}U_d x\|^2=\frac{(n-2)^2(n-4)}{n^2}t^2+O(t^3).
$$

## A common frequency in the fixed-time limit

Erase the exterior entries. The only uncanceled drives from $Y$ are at the centers of those same mixed quartets. All exterior contributions to the origin cancel in pairs along the primary edges. With $R=(H_d-4I)Y$, counting the mixed quartets now gives

$$
R^\dagger R=\frac{4(n-4)}{n^2}I,\qquad
(H_d-(n+2)I)B=-R .
$$

For $d>2$, normalize $Y$ by dividing by $\sqrt{1-4/n}$. On its four-dimensional range the norm of $H_d-4I$ is exactly $2/\sqrt n$ on every unit vector. The min-max principle applied to $(H_d-4I)^2$ therefore guarantees at least four eigenvalues of $H_d$ in $[4-2/\sqrt n,4+2/\sqrt n]$, counted with multiplicity.

Unitarity and integration of the residual yield the independent time-domain bound

$$
\big\|e^{-itH_d}U_d-e^{-4it}U_d\big\|
\le 2\|B\|+|t|\,\|R\|
=4/\sqrt n + 2|t|\sqrt{n-4}/n .
$$

The entire quartet therefore approaches one common phase for bounded model time. The rising short-time parent coefficient and energy variance can coexist with this limit because the vanishing boundary fraction sees increasingly large local energies. The estimate does not control evolution on growing time scales. It supplies no persistent cube splitting.

Run `python -B lineage.py` from the engine folder. Integer checks reconstruct all affine labels from actual mesh vertices, check covariance for all 24 permutations at depth 2, and verify the boundary identities, residuals and parent coefficients at depths 2, 3 and 4.
