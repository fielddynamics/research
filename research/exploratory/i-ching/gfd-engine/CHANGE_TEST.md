# A scalar appears five bonds away

The original alternating Yang Hui field, launched on central B without changing any lines, **generates a local scalar at 24 sites five bonds from the source**. Every scalar vanishes through four bonds. At the fifth, opposite signs cancel in the spatial mean. This is a spatially alternating signal. It gives no preferred global line change.

## Six distinguishable outcomes from 24 masks

Use the [six-line convention](LINE_GATE.md). Let $v_m(i)=\chi(i\oplus m)$, with squared norm 24. The alternating sign is unchanged by adding the same two-bit digit to each of the three paired digits. These four translations are even permutations of the tetrahedral labels. The 24 active line operations therefore act on this particular input in groups of four.

| Mask indices yielding identical fields | Yang Hui sign |
|---|---:|
| 10, 13, 50, 53 | +1 |
| 11, 12, 51, 52 | −1 |
| 17, 22, 41, 46 | −1 |
| 19, 20, 43, 44 | +1 |
| 25, 30, 33, 38 | +1 |
| 26, 29, 34, 37 | −1 |

Take one column per row in $V$ and let $a$ be the sign column. Direct counts give

$$
V^T V=16I+8aa^T,\qquad V\mathbf 1=2\chi,\qquad w=Va,\qquad w^T w=384.
$$

All six are independent. A face permutation acts on $V$ by its parity times a permutation of the six columns. The action on columns is transitive. The direction $w$ is invariant under the face permutations and orthogonal to $\chi$. Thus $w^Tz/\sqrt{384}$ extracts the invariant part of the six matched-filter amplitudes in a local chamber. This is a separate read from the scalar Field Origin coordinate.

## Where the obstruction ends

For a site $x$ at graph depth $d$ let $S_i$ be the four tetrahedral vectors and define integer coordinates

$$
c_i=\frac{S_i\cdot x+(d\bmod 2)}4,\qquad
x=\sum_i c_i S_i,\qquad \sum_i c_i=d\bmod 2.
$$

Each step adds or subtracts one digit, alternating signs. Face permutations permute the four coordinates. As in [the 17-cell proof](SPATIAL_SOURCE.md), the Hamiltonian commutes with the spatial and internal action together. The contact law is equivariant. Uniqueness of the evolution forces the signed launch to retain its alternating character.

Where two coordinates coincide, their transposition fixes the site. Both the invariant read and the scalar origin must equal their own negatives. The smallest sum of absolute values of four *distinct* integers with sum zero is six. For sum one it is five, achieved by permutations of $(-2,0,1,2)$. All 24 permutations occur at depth five. Thus the first possible scalar orbit is completely specified by the lattice.

A separate bound tests a full change of lines. For a nonempty chamber with state $z$, define the match $|v_m^T z|^2/(24\|z\|^2)$. Project $v_m$ onto the alternating subspace of the subgroup fixing the site. Cauchy–Schwarz bounds the match by the squared norm of this projection divided by 24. At the center and first shell each projection equals $\chi/3$, so the bound is $1/9$. Through four bonds an odd transposition always remains. It interchanges two targets having inner product $-8$ after the parity is accounted for. Their average has squared norm 8, giving a bound of $1/3$. The same center bound applies if a single neighbor is retained, because the three remaining labels still permute freely. At a generic fifth-shell site symmetry permits a larger match.

## Native propagation test

At $x=(-5,-3,-1)$, site 134 in the [nested graph](LATTICE_SCALE.md), use the original central B launch $\chi/2$. Exact integer powers of $36H$ on graphs with 147, 239 and 363 cells give the same linear onset. All components vanish through order 14 there. The two unnormalized invariant reads in chambers A and B first appear at order 15,

$$
\begin{pmatrix}w^T z_A\\ w^T z_B\end{pmatrix}
=\frac{(-it)^{15}}{15!}\frac{1}{2187}
\begin{pmatrix}192512\\-481280\end{pmatrix}+O(t^{16}).
$$

The scalar origin appears one order later,

$$
o_x(t)=\frac{48128}{729}\frac{(-it)^{16}}{16!}+O(t^{17}).
$$

The coefficient gives an exact witness that native linear dynamics generate the local scalar. In a separate nonlinear integration at $g=1$ and $t=2$, its magnitude is $5.33052450\times10^{-9}$ with 147 cells and $5.33052546\times10^{-9}$ with 239 cells. Both normalized invariant reads are also nonzero. These are small transient amplitudes in model units.

Sites related by an odd permutation have opposite scalar signals. The full spatially summed match power is identical for each of the six templates, by transitivity. Locally the overlaps can differ from the second shell onward. Selecting a location or taking the absolute value changes the measurement. Neither operation establishes that evolution applies an XOR permutation to the field, nor that a persistent scalar monopole exists.

Run **OPENBLAS_NUM_THREADS=1 python -B change_test.py** for the integer identities, stabilizer bounds, Taylor coefficients, nonlinear propagation and cancellation checks.
