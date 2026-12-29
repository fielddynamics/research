# Which circulation does TIME select?

**The observer's TIME face determines a line in the circulation space.** The rotations of the marked tetrahedron and the signal on its own tiles give independent tests.

## The mark and the four triangles

The [GFD frame convention](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/hadamard-null-cone-vortex-flywheel/vertex-research/SCHEME_AND_TIME_FACE.md) sets the uniform-sign face apart once the observer axes are fixed. Use $t$ for its opposite tip. With the $+++$ tip labeled 0 and the remaining tips $+--,-+-,--+$ in that order, use $t=0$. Inversion preserves the labels between chambers. A regular tetrahedron in isolation has four equivalent choices.

An inner word $ijk\ell$ is a permutation of $0123$. The first three digits give the address and $\ell$ is missing. Let $\chi_{ijk\ell}$ be its permutation sign, positive on $0123$. Extend by zero to repeats. Put

$$
(v_t)_{ij}=\sum_\ell\chi_{ijt\ell},\qquad V=[v_0\ v_1\ v_2\ v_3].
$$

Here $v_0$ is $+1$ along $1\to2\to3\to1$, $-1$ in reverse and zero elsewhere. Each triangle is skew with zero row sums. These conditions define the three-dimensional circulation space $\mathcal C$ on 12 directed pairs. Two distinct triangles share one edge with opposite orientations, giving

$$V^TV=8I-2\mathbf1\mathbf1^T,\qquad \sum_t v_t=0,\qquad P_{\mathcal C}=VV^T/8.$$

In a pure $v_0$ state, the four scores $v_t^T v_0/6$ are $1,-1/3,-1/3,-1/3$. They are amplitudes. Their squares cannot be read as four exclusive probabilities.

## The unique rotation-invariant line

For the permutation action $U_p$ on ordered pairs, $U_pv_s=\operatorname{sgn}(p)v_{p(s)}$ by alternation. Let $Q$ be a third-turn around the TIME normal. It fixes $t$ and cycles the other three labels. Averaging the orbit of any $v_s$ gives $v_t$ for $s=t$ and $-v_t/3$ otherwise. Consequently

$$
\boxed{\frac{I+Q+Q^2}{3}P_{\mathcal C}=\frac{v_tv_t^T}{6}.}
$$

Any linear conversion respecting those proper rotations must send the invariant input $\chi$ into this line when projected on $\mathcal C$. The zero map also obeys the symmetry. Reflection fixing $t$ reverses $v_t$ and $\chi$. A fully reflection-even preparation and evolution cannot generate this component. A signed preparation allows it.

## The same line is invisible on the marked face

In [Study 21](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/tetrad-comparisons/study.tex), tile $(i,j)$ adjoins tip $i$ on the face omitting $j$. Reading the TIME face on the lateral array therefore takes **column** $t$. Write $J_t$ for that restriction. For $z\in\mathcal C$,

$$\|J_t z\|^2=\frac38\left(\|z\|^2-\frac{|v_t^T z|^2}{6}\right).$$

Indeed the restriction kills $v_t$. On the perpendicular plane the symmetric squared read commutes with a third-turn and is scalar. Its trace is $3/4$ since the four column energies sum to the full norm and have equal trace. Hence the two eigenvalues are $3/8$. The three lateral readings sum to zero, so adding a zero central tile and applying either Proof 46 port multiplies them by $2/9$. The same kernel remains. A detector that only sums lateral readings misses all three directions.

## How an incident face reaches the other tiles

There are two different locations at which one might select TIME. The six incoming records with $\ell=t$ live **before** the pair sum. A lateral tile on face $t$ is read **after** it. Let $E_t$ keep the six records, $R$ sum the two at each $ij$, and $M$ replace each entry by the sum of the other two in its row. Study 21's local load into TetB is $Z=MR$. Swapping the last two digits reverses the sign, and $Mv_t=-v_t$. Thus

$$
RE_t\chi=-v_t,\qquad ZE_t\chi=v_t,\qquad Z\chi=0.
$$

For example the two records $1230$ and $1203$ have opposite signs. Keeping the TIME incidence $1230$ gives $-1$ in row 1, column 2 before $M$. At the same tip $1320$ contributes $+1$ in column 3. Sharing with adjacent tiles leaves zero in column 0 and reverses the other two entries. Routing each record solely to its own face would cancel both contributions there.

Give the four faces incidence gains $g_\ell$ before pooling. Then

$$Z\sum_\ell g_\ell E_\ell\chi=Vg,\qquad \|Vg\|^2=8\sum_\ell |g_\ell-\bar g|^2.$$

Equal gains on the three spatial faces give exactly $(g_T-g_S)v_t$. This identifies the missing physical ingredient for this family of links. Multiplying all links by a common clock factor leaves the cancellation intact. Proof 46's central and lateral weights describe children **within one face**. They do not prescribe $g_T$ and $g_S$ across four faces.

## What the native matrices do

On the skew, zero-sum sector the [vertex factorization](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/hadamard-null-cone-vortex-flywheel/vertex-research/VERTEX_FACTORIZATION.md) loses every row, column and central term. The same-chamber block acts by $e-r$ and the cross block by $-d$ on all three directions. A unitary rewrite at 16 TIME subaddresses preserves this degeneracy. In [Study 19](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/native-transfer), each chamber's triangle is sent to the sum of both. A prepared triangle can transfer. A common exchange gain cannot select a triangle from zero.

An exact six-coordinate calculation tests this conclusion after adding the aperture. Set $f_r(w)=\chi_w[w_r=t]$ for positions $r=1,2,3,4$. Use $f_1,\ldots,f_4$, then $v_t$ in TetA and TetB, all of norm $\sqrt6$. In this basis the unit linear generator of Study 21 restricts to

$$
L=\begin{pmatrix}
-1&1&0&0&0&0\\
1&-2&1&0&0&0\\
0&1&-1&0&0&-1\\
0&0&0&0&0&1\\
0&0&0&0&1&1\\
0&0&-1&1&1&1
\end{pmatrix}.
$$

Each shell swap reverses $\chi$ and swaps the position labels. The first two $f_r$ cancel in the pair sum. The last two give $-v_t,+v_t$ after $M$. These observations prove invariance, checked directly against all 60 rows. The state $(1,1,1,1,0,0)$ is stationary. Real reciprocal gains replace the two off-diagonal links $-1,+1$ by $-g_S,+g_T$ in both directions. For a pure signed start the initial TetB slope becomes $-i(g_T-g_S)$. An added onsite shift $\delta$ only on the TIME incidences instead gives zero initial slope and $c_B(\tau)=-\delta\tau^2/2+O(\tau^3)$. These changes are test interventions.

## Does the existing angular port supply a contrast?

The [Hadamard junction note](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/docs/06-engine-synthesis/06-native-h36-resonance-and-hadamard-junction.md) distinguishes a symmetric junction $S=\mathbf1\mathbf1^T/2-I$ from its Walsh representation $H=-DSD$, with $D$ reversing the phase of label 0. We can test both alongside the flat $F$ and angular $K$ operators of [Proof 46](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/proof-46-conservation-across-the-hexagonal-port/proof.tex).

**Test assumption.** Treat the three address digits as registered sets of four children with the same central label $t$. Apply an identical map $A$ to each digit before the ordinary unweighted Study 21 sum. This is a proposed three-level use of a single-face map. The GFD registration itself does not prescribe that cascade.

For $b(w)_{ijk}=\sum_\ell\chi_{ijk\ell}w_\ell$ on the full 64 addresses, expanding the three minors gives $A^{\otimes3}b(w)=b(\operatorname{cof}(A)w)$. Repeated output labels vanish by antisymmetry. Hence with $\chi=b(\mathbf1)$,

$$
\boxed{ Z A^{\otimes3}\chi=V\operatorname{cof}(A)\mathbf1.}
$$

Here $Z$ reads the 24 distinct addresses. For invertible $A$ the cofactor matrix is $\det(A)A^{-T}$. Cancellation is equivalent to all **column sums** being equal. For a map commuting with permutations of the three outer children the surviving output must be parallel to $v_t$.

| Active map on each digit | Output divided by $v_t$ |
|:---|---:|
| Identity, equal-impedance junction $S$, or flat $F$ | $0$ |
| Normalized Walsh $H$ | $-2$ |
| Angular means $K$ | $-64/2187$ |
| Transpose $K^T$ | $0$ |

For $t=0$, $K$ has rows $(21,2,2,2)/27$ and the three permutations of $(6,11,5,5)/27$ on the lateral labels. Its determinant is $20/729$, and $K^{-T}\mathbf1=(1/5,19/15,19/15,19/15)^T$. Taking the central minus outer component proves the coefficient. The Walsh sign above includes $M$. The earlier [Pascal read](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/pascal-synthesis) used $R$ alone and gives $+2v_0$.

There is a simple way to locate the effect. The column sums of $K$ are $(39,23,23,23)/27$. Applying $K$ only to the third slot, then summing all four outputs including repeated addresses, gives $-16v_0/27$ after $M$. Discarding repeats at this intermediate stage would instead give $-14v_0/27$. Keeping all outputs and acting on the other two slots adds a factor $(2/9)^2$, since the surviving triangle has zero lateral sums along both indices. This isolates the source of the contrast without assigning independent gains to four different physical faces.

**A decisive control.** Angular means conserve the measure $a=(3,1,1,1)^T/6$, with $K^Ta=a$. If both the input $b(a)$ and third-digit contraction use $a$, the output vanishes. The cofactor sends $a$ to $\det(K)a$, and contraction then contains two identical factors in alternating slots. This changes the preparation and read together. A consistent passive change of coordinates also cannot create an observable. The nonzero entry in the table is a precise prediction for a particular active use of the port. A derivation of which records propagate is still needed.

## Does a continuously coupled port favor that triangle?

A separate simulation replaces $Z$ with $Z B^T A^{\otimes3} B$, where $B$ embeds the 24 words into 64, and uses the adjoint link in reverse. Start from the standard directional drive on the next page with no phase pulse. With $\eta=1$ at model time 2 the flat and angular variants give respectively $3.013\times10^{-6}$ and $3.900\times10^{-6}$ for $|c_t|$. In the angular run the ratio $\sqrt6|c_t|/\|P_{\mathcal C}z_B\|$ is only 0.01718. Other components dominate. Both linear controls give $|c_t|<10^{-13}$.

The pure signed test isolates one conversion. The continuously coupled nonlinear drive also excites other modes, so even the flat operator can give a nonzero projection. All four choices of mark reproduce these magnitudes. The added links are model assumptions. Neither their strengths nor their placement have been inferred from a physical clock.

## A single-face experiment without injecting a triangle

Start [Study 22](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source) with the aperture and TetA empty and $z_{B,ij}=x_{i\oplus j}$, $x=(1,0,-1)$. Use the published unit settings and pair radius $r^2=|s|^2+\eta|d|^2$, with mean $s$ and half-difference $d$. Simultaneous two-bit translations preserve this preparation, the linear matrix and the nonlinear response. All lateral arrays remain symmetric while the solution stays inside capacity. Consequently $c_t=v_t^Tz_B/6=0$ for every face, even as $\alpha=\chi^Tb/24$ grows in the aperture.

**One face reads the complete signed coefficient for this preparation.** For general aperture data set $s_t=v_t^TZE_t b/6$. On a retained word, the coefficient of $v_t^T Z$ equals $\chi$ by the sign swap. Thus $\sum_t s_t/4=\alpha$. Translations are even permutations and exchange all four faces. For any translation-invariant aperture state all $s_t$ coincide, so each equals $\alpha$.

At a fixed time apply a phase $e^{i\varphi}$ to the six incoming TIME records. Keep the cell fixed at that instant. The Study 22 nonlinearity acts only on the aperture, so the exact initial derivative jump is

$$
\boxed{\Delta\dot c_t=-i(e^{i\varphi}-1)\alpha.}
$$

A phase reversal gives $2i\alpha$. Reversing all 24 gives zero. A single run can include other circulation components. Averaging the response over the three proper rotations removes them by the projector on the first page of this section. For a pure $\chi$ preparation the jump already lies entirely along $v_t$.

| Sensitivity $\eta$ | $\lvert\alpha\rvert$ at $\tau=0.32$ | $\lvert\Delta\dot c_t\rvert$ for a phase reversal |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0.25 | 0.00012116 | 0.00024231 |
| 0.50 | 0.00023695 | 0.00047389 |
| 1 | 0.00045862 | 0.00091724 |

These are dimensionless simulations. All four pre-intervention projections were below $10^{-13}$. The pulse preserves amplitude norm but can change Hamiltonian energy. A complex mode amplitude alone does not measure a circulating current. A further physical claim would require a phase-sensitive link current and an energy balance for the actuator.

## What would establish autonomous selection?

Determine the transfer from the two incident records to the two adjoining tiles **before** the pair sum, with the observer frame fixed. Apply a small signed perturbation and its negative, holding the common input fixed. Measure the TetB phase derivative on all twelve lateral tiles. Test whether its component along $v_t$ survives with all phase interventions off, whether it follows the mark under relabeling, and whether it reverses under reflection. The native equal-weight link predicts zero. A face contrast gives the first-order slope above. An onsite shift has the later quadratic onset. A common scalar lapse cannot distinguish the two records.

The [verification code](verify.py) checks every mark, the complete three-slot maps, both ports and the full nonlinear derivative jumps. The reconstructed $H_{36},H_{60},\chi,v_0$ matched the upstream matrices and vectors exactly. See [numerical checks](results.txt).
