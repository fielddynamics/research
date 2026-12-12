# Test 54 · BBP factors, the 50/50 read and the octahedral core

**Completed · Exact algebra on two specified representations**

[Task](TASK.md) · [Illustrated PDF](bbp-core.pdf) · [Python](verify_core.py) · [Cell groups](groups.csv) · [Currents](current.csv)

![Half-axis walk, six projected directions, and their phases](bbp-core.png)

## Question and inherited results

The GFD [BBP ladder proof, Part III](https://github.com/fielddynamics/research/tree/main/proofs/bbp-coupling-polynomial-ladder) places the Field Origin at the centre of the octahedron shared by the two tetrahedra. In a mirror plane four neighbouring octahedra have centres $\pm1\pm i$, the roots of $p^4+4=0$. The proof derives the Bailey–Borwein–Plouffe formula from the stated pole and formula class, period doubling and closure. The [I Ching study](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/BOOK_OF_CHANGES_AND_PI.md) also explains the TIME-axis selection of BBP. These results precede this test.

Here we check which BBP quantities agree with the [Test 48 midpoint coefficients](../test-48-mode-routing/) and whether the six contributions establish a vortex. We use the [15-site cube graph](https://github.com/fielddynamics/research/tree/main/proofs/vortices-of-the-stellated-octahedron) from the earlier vortex proof. We use its convention for the two corner families. The TetB address atlas names the product-positive triplet family differently. Relabelling A and B together with their parameters leaves the current formula unchanged.

## 1. Exact endpoint correspondence

The primitive for a pole on the half-axis path $0\to x$ involves $\log(1-x/p)$. Use the **arguments** of the logarithms for $p_\pm=1\pm i$.

$$c_\pm=1-\frac{1}{1\pm i}=\frac{1\pm i}{2},\qquad
c_++c_-=1,\quad \frac{c_+}{c_-}=i,\quad |c_\pm|^2=\frac12.$$

Thus the Test 48 phase gate at $z=i$ has exactly the two BBP near-neighbour factors as coefficients, $A(i)u=c_+u+c_-v$. The conjugate gate reverses the order. The condition that a factor and its conjugate sum to one selects this pair out of the eight roots of $p^8=16$. Within the half-axis path the factors sum to $2-x$ and the sum of their squared magnitudes is $1+(1-x)^2$. Both are one only at $x=1$.

This is a match of the **BBP endpoint** to the **register midpoint**. The variables are different. No identification of BBP integration distance with hexagram coverage has been made. The pole factors also occur in the underlying formula family. A physical measurement coupling to these factors, as opposed to their logarithms or the integral, remains an assumption. See [BBP core settlement](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/gravity-time-recursion-bbp/10-g-bbp-core-settlement/BBP_CORE_SETTLEMENT.md) and [native rotation](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/gravity-time-recursion-bbp/11-g-bbp-native-rotation/BBP_NATIVE_ROTATION.md).

## 2. Six equal contributions in the 64-cell atlas

Take the paired-bit address $abc$ and the corner vectors $t_0=(1,1,1)$, $t_1=(1,-1,-1)$, $t_2=(-1,1,-1)$, $t_3=(-1,-1,1)$ of the [coordinate atlas](https://github.com/fielddynamics/research/tree/main/research/exploratory/i-ching/tetb-coordinates). The cell centre is $(4t_a+2t_b+t_c)/8$. Both input lines have $a,b$ distinct and nonzero. Put $k=6-a-b$, the missing nonzero digit. The first line uses $c\in\{a,b\}$ and the partner uses $c\in\{0,k\}$.

Each line has four cells for each $k$. Each has squared weight $1/12$ before multiplication by the pole factor. After multiplication the power of each of the six groups is $4(1/12)(1/2)=1/6$. Across the four cells the first two corner vectors average to $(t_a+t_b)/2=-e_k$ each. The third averages to $-e_k$ or $+e_k$ respectively. The resulting centroids are

$$\bar p_{u,k}=-7e_k/8,\qquad \bar p_{v,k}=-5e_k/8.$$

The six groups therefore occupy **two depths on three rays**. The two layers are separated by exactly $1/4$ in cube units. Their signed amplitudes sum to zero within every group because interchanging $a,b$ reverses the sign. A spatially uniform sum over a group would miss the pattern completely.

There is a second restriction. The order-three rotation of the register leaves both vectors fixed. If a linear map $L$ respects that rotation, $LR=PL$ for the corresponding axis permutation $P$, then $P L u=L u$ and likewise for $v$. Such a map alone cannot create a nontrivial cyclic phase from either input. In particular, transferring the six squared weights to six core sites requires more information than counting cells.

## 3. A conditional construction on the 15-site graph

Use three oriented equatorial patterns with the BBP coefficients as relative amplitudes on their two positive axes. Extend by a minus sign at the antipodes. On positive axes the three vectors are

$$r_x=(0,c_-,c_+),\quad r_y=(c_+,0,c_-),\quad r_z=(c_-,c_+,0).$$

Let $\omega=(-1+i\sqrt3)/2$ and choose $w=1,\omega,\bar\omega$. Direct multiplication yields

$$r_x+w r_y+w^2r_z=(w c_++w^2c_-)(1,w,w^2).$$

The prefactor is nonzero in all three cases. Absorb it in the overall amplitude and put $b=(1,w,w^2)$. The equal-phase drive $w=1$ and both windings have equal magnitudes on all six octahedron sites. **Selecting a nontrivial phase between the rings is an added condition.**

For clarity, take $i\dot\psi=H\psi$. The graph has the centre, six octahedron vertices and eight cube corners. Retain all 50 real bonds of the vortex proof, including the 12 octahedron edges with matrix entry $h$. Let $D_f$ be the common vertex energy, and let $\epsilon_t,g_t$ be the on-site energy and vertex–corner coupling of family $t=A,B$. For $E\ne\epsilon_A,\epsilon_B$ set

$$\psi_O=0,\qquad \psi_{\pm e_j}=\pm\rho b_j,\qquad
\psi_q=\rho\frac{g_t}{E-\epsilon_t}\,(q\cdot b)$$

at a corner $q$ of family $t$. Opposite face signals cancel at the centre. Both corner families separately sum to zero. At a face vertex the four perpendicular face amplitudes sum to zero. Its two adjacent corners of each family contribute the term $2g_t^2/(E-\epsilon_t)$ times its own amplitude. Thus all 15 equations hold provided

$$E-D_f=\frac{2g_A^2}{E-\epsilon_A}+\frac{2g_B^2}{E-\epsilon_B}.$$

The verifier checks symbolically with arbitrary $b$. The six equal shares refer to the power **on the octahedron vertices**. The eight corners can also carry power.

## 4. Current about the body diagonal

For $w=\omega$, the two corners on the TIME line $(1,1,1)$ and its negative vanish because $1+\omega+\omega^2=0$. Viewed along the positive diagonal, the six projected rays in right-handed order are $+x,-z,+y,-x,+z,-y$. Their phase ratio is $\xi=-\omega^2=e^{i\pi/3}$. Each projected off-axis corner lies on one of these rays. A bond between distinct rays subtends one or two sectors. Using the earlier proof's convention $J_{i\to j}=2\Im(\bar\psi_j H_{ji}\psi_i)$, sum each oriented bond over the cuts it crosses.

On each cut, one nearest-ray and two next-nearest-ray core bonds contribute $-3\sqrt3 h|\rho|^2$. One crossing bond from each corner family adds $-2\sqrt3 g_t^2|\rho|^2/(E-\epsilon_t)$. Substitution gives the signed flux

$$\boxed{I_{111}=-\sqrt3\,(E-D_f+3h)|\rho|^2.}$$

The conjugate mode reverses the sign. The equal-phase state is real up to a global phase and every bond current vanishes. All six cuts are checked in each case. At $E-D_f=-3h$ even the winding state has zero net flux. The older coordinate-axis vortex formula uses another axis and another amplitude convention.

## 5. Where the coupling numbers occur

For each unit phase $z$ evaluate $|4-z|^2=17-8\Re z$. Equivalently $s=-2\Re z$ in $17+4s$ for this comparison. This is a separate character evaluation from the phase gate of Test 48.

| Operation | Phase ratio | Cyclotomic value |
|---|---|---:|
| One projected ray along the diagonal winding | $e^{i\pi/3}$ | $\Phi_6(4)=13$ |
| Two BBP near-pole factors in a mirror plane | $i$ | $\Phi_4(4)=17$ |
| Cyclic permutation of three axes | $\omega$ | $\Phi_3(4)=21$ |

These are three operations. Their arithmetic alone does not order the operations in time. The winding and its time reverse have the same three real values. A direction-sensitive input or a choice of initial state is required to select between them.

## Reproduction and scope

Run **python test-54-bbp-core/verify_core.py --plot** from the lab root. Inputs are the Test 48 mode table, SymPy, NumPy and Matplotlib. The calculation treats the two stored vectors and the 15-site Hamiltonian separately. The direct geometric bridge is the pole identity. The graph calculation is an explicit possible assembly. The next test would derive a phase-sensitive coupling to an independent winding degree of freedom and verify the sign of the flux. No nuclear mass, impedance or energy calibration is inferred.
