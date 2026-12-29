# From six lines to one selected face

Use the [GFD convention](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/HEXAGRAMS_AND_THE_CLOSURE_READ.md). A solid line is one. Read bottom to top with weights 4, 2 and 1. The lower trigram has bits $a$, the upper has bits $b$. This ordering labels a pattern independently of its King Wen number. The construction is a modern algebraic interpretation. It does not establish what the historical authors intended.

## The cube is already in the parity bits

Write the vertices of a cube as $((-1)^{a_1},(-1)^{a_2},(-1)^{a_3})$. Two distinct strings of the same parity differ in two positions. Their dot product is therefore $-1$. The four even vertices form a regular tetrahedron, as do the four odd vertices. Complementing all three bits exchanges the two. This is the [cube and dual frame](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/hadamard-cube-frame) in binary coordinates.

Pair corresponding lines. Put $d_s=2a_s+b_s$ and $(i,j,k)=(d_1,d_2,d_3)$. This gives an invertible correspondence of 64 labels. The [TetB address atlas](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/tetb-coordinates/README.md) assigns the point

$$
p=\frac18\left(7-2a,\ 7-2b,\ 7-2(a\oplus b)\right)
$$

where $a,b$ now denote integer trigrams. The Cartesian sign frame attaches to the paired digits. The dynamical TetB diagram may be globally inverted without changing labels. Pairing lines and grouping them as two trigrams are two readings of exactly the same six bits.

## A parity test for the TIME record

The [Chinese triangle calculation](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/pascal-synthesis) assigns weights $4,2,1$ to digits $i,j,k$. On 24 words they go to distinct corners and the multinomial coefficient is 105. Let $\pi(a)$ be the XOR of the three bits of $a$. The missing digit on these words is

$$
\boxed{\ell=i\oplus j\oplus k=2\pi(a)+\pi(b).}
$$

The first equality uses $0\oplus1\oplus2\oplus3=0$. For TIME opposite 0, both trigrams must be even. Among the even cube vertices, remove Earth $000$ and exclude equal pairs. The six ordered pairs left are exactly the six signed TIME incidences. The restriction to distinct digits matters. Parity alone would keep sixteen addresses.

| Lower and upper | Address | Sign | Lower and upper | Address | Sign |
|:---|:---|---:|:---|:---|---:|
| Wind, Fire | 123 | $-1$ | Fire, Wind | 213 | $+1$ |
| Wind, Lake | 132 | $+1$ | Lake, Wind | 231 | $-1$ |
| Fire, Lake | 312 | $-1$ | Lake, Fire | 321 | $+1$ |

For example, Wind below Fire is $011$ below $101$. The corresponding pairs are $01,10,11$. These give $123$, missing 0. The partner at the same contact is $120$, missing 3. Both trigrams of the partner are odd. A phase acting on the even-even subset can distinguish them. Binary parity identifies where to act. It supplies no elapsed phase.

## The parity gate and the angular mode

Denote by $\chi$ the 64-vector of permutation signs on distinct words with the missing digit appended. Set it to zero on repeats. Let $E_t$ retain words whose digit XOR is $t$. For the [Study 20 sign convention](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/pascal-selection), the unitary Walsh operator is $W=(H/2)^{\otimes3}$ with

$$
H=\begin{pmatrix}1&1&1&1\\1&1&-1&-1\\1&-1&1&-1\\1&-1&-1&1\end{pmatrix}.
$$

Expanding the alternating sum over four distinct labels gives a determinant of four Walsh rows. The fourth row is row zero. Since $\det H=-16$,

$$
W\chi=-2E_0\chi,\qquad T_tW\chi=-2E_t\chi.
$$

Here $T_t$ translates all three digits by XOR with $t$. Translation is an even permutation. The TIME selection in the earlier phase experiment therefore has three exactly equivalent specifications on the signed input. One can mark the missing face, test the parity of both trigrams, or read the Walsh image of $\chi$.

Write $R$ for summing partners at fixed $i,j$ and $M$ for sending each entry to the other two lateral tiles in its row. The rotation-oriented triangle $v^{(t)}$ has entries $(v^{(t)})_{ij}=\sum_\ell\varepsilon_{ijt\ell}$. The [Study 21 link](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/tetrad-comparisons) gives

$$
MR\chi=0,\qquad MR E_t\chi=v^{(t)},\qquad
MR\,e^{i\delta E_t}\chi=(e^{i\delta}-1)v^{(t)} .
$$

These are identities on the signed amplitude. The first sum cancels even though every individual incidence is nonzero. A physical device that measures only intensities cannot infer the relative sign. The factor $1/2$ for the half-capacity preparation multiplies the final loads as well.

## Which rotation produces the 21 directions?

The hexagram operation $\mathcal R(a,b)=(b,a\oplus b)$ rotates the three nonzero digit labels and fixes 0. Its action is simultaneous on all three digits. Only the zero address is fixed. There are $1+63/3=22$ independent invariant amplitudes. Removing the uniform amplitude leaves 21. Sorting by the position of the last nonzero digit gives $1,4,16$ nonzero orbits. This is the [Proof 26](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/proofs/recursive-field-closure-response) label action.

Cycling the three positions **within** each trigram is a different operation. It fixes four addresses and gives 24 invariant amplitudes, or 23 contrasts. The cube alone admits both operations. The distinction matters when translating the algebra into an actual dynamical symmetry.

## Can both reads represent the same time evolution?

The encoding $J$ constructed on the following page keeps all distinct triples and assigns the repeated classes $iij,iji$ to TetA and TetB laterals. A stronger unification would require one linear generator $G$ on 64 amplitudes satisfying

$$
JG=KJ,\qquad JWG=KJW
$$

with the **same** physical cell matrix $K$ in both trials. There is an exact counterexample. The signed vector satisfies $KJ\chi=0$, so $G\chi$ must be hidden from $J$. Every such hidden input has support on $ijj$ and is symmetric under exchange of slots two and three. Walsh preserves this symmetry, so $JWG\chi$ must give equal TetA and TetB lateral arrays. But $W\chi=-2E_0\chi$, and $KJW\chi$ gives zero on TetA and $-2v^{(0)}$ on TetB. This is impossible.

The same contradiction applies to a differentiable nonlinear common evolution at zero because the vacancy correction has zero derivative there. The two preparations are informative precisely because they drive the cell differently. A passive basis change must transform the generator as well. Other physical couplings remain possible.

## How much of a hexagram field fits inside the cell?

Assign one complex amplitude to each of the 64 GFD addresses to form $X$. The separate cell space $Y$ has 60 complex coordinates in the unit [Study 22 model](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source). Require a **linear** encoding to commute with simultaneous relabeling of all four tips. This keeps the unmarked symmetry explicit. It does not require a particular physical encoding.

Under these permutations let $F$ be the four-tip space, $L$ the twelve ordered distinct pairs, and $D$ the 24 distinct triples. The origin scalar and its three polar components transform as $F$ in the orthonormal tetrahedral frame. Directly counting coordinates gives

$$X=D\oplus3L\oplus F,\qquad Y=D\oplus2L\oplus3F.$$

The three copies of $L$ in $X$ correspond to $iij,iji,ijj$. In $Y$ the two copies are the chamber laterals. The three copies of $F$ are the two central records and the four origin components. The fully symmetric subspaces have dimensions five and six. Averaging over permutations commutes with an equivariant map, so its image misses at least one scalar in $Y$. The maximum rank is therefore at most 59.

### A construction attaining 59

Copy distinct triples to the aperture, $iij$ to TetA lateral $ij$, and $iji$ to TetB lateral $ij$. Send the all-equal entries $iii$ to the origin by $H^T/2$. For the remaining array $d_{ij}=X_{ijj}$ form its four row sums and four column sums by the map $S$. Send them to the two central arrays after normalization,

$$
J_{\rm central}=(SS^T)^{+1/2} S .
$$

The exponent here means the positive square root of the pseudoinverse. The row and column totals agree. This is the only relation, since a row function plus a column function vanishes on every off-diagonal entry only when both are opposite constants. Hence $S$ has rank seven. The normalization gives an isometry on its kernel complement.

Call the complete encoding $J$. It attains $24+12+12+4+7=59$. Its kernel consists of the $ijj$ arrays with all row and column sums zero. Three directions are antisymmetric circulations and two are symmetric. These five are **hidden address amplitudes**. Their support differs from that of the physical chamber triangles. Assigning the three repeated-digit classes to these roles is our construction. Permuting their roles gives other valid encodings.

### Why this can describe exact dynamics

The one cell direction perpendicular to the image is $d$, equal to $+1$ on all central A records, $-1$ on all central B records and zero elsewhere. Direct multiplication gives $K d=3d$ for the Study 22 matrix $K$. The pair force $N$ touches only the aperture. Thus the image is invariant, and the missing scalar rotates independently. With $P_5$ the projector onto the five-dimensional kernel, $J^*J=I-P_5$. One closed equation on hexagram amplitudes is

$$
\boxed{i\dot X=J^*KJX+J^*N(JX).}
$$

Applying $J$ gives exactly the Study 22 equation on the image. The five remaining amplitudes are constant in this choice. Any independent Hamiltonian on the kernel gives the same visible motion. This is a concrete source of nonuniqueness.

## What a second measurement can recover

### The cell's own observation limit

Let $A$ select the 24 complex aperture records. Multiplying the integer matrix $K$ gives the cumulative ranks of the stacked matrices $A,AK,\ldots,AK^j$,

| Highest power $j$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Exact rank | 24 | 36 | 48 | 55 | 59 |

All annihilate $d$. At the fourth power the only missing direction is its span. This also establishes uniqueness modulo $d$ from a continuous complex aperture history in the nonlinear model. Two trajectories with identical histories have identical nonlinear forces. Their difference then evolves by $K$ alone, and its measured derivatives vanish. Conversely adding a multiple of $e^{-3i\tau}d$ changes no aperture measurement. This statement assumes complete, phase-resolved aperture data on an interval. It is not a claim about reconstructing noisy intensities.

### Two complementary preparations

For $u\in\ker J$, write $u_{ijj}=d_{ij}$. On any output with the last two digits equal,

$$
(Wu)_{abb}=\tfrac18\sum_{i\ne j}H_{ai}H_{bj}^2d_{ij}
=\tfrac18\sum_i H_{ai}\sum_{j\ne i}d_{ij}=0 .
$$

Thus $W$ carries every missing direction entirely outside its original support. In particular $P_5WP_5=0$. Given two repeatable preparations of the same $X$, let $y_0=JX$, $y_1=JWX$. The exact inverse is

$$
\boxed{X=J^*y_0+P_5WJ^*y_1 .}
$$

The first observation supplies 59 components and only five extra independent linear combinations are needed from the second. On the kernel, the second read preserves norm. On the whole space the stacked map has squared singular values 1 or 2, since $P_5$ and $WP_5W$ are orthogonal projectors. This is an ideal full-state read. Deriving the applied Walsh operation physically remains a different problem.

### A falsifiable comparison with 21 directions

For the threefold turn fixing TIME, the kernel retains precisely one direction, $d_{ij}=v^{(0)}_{ij}$ on $ijj$. One can see this by dividing off-diagonal entries into four orbits. Row and column sums force the two orbits touching 0 to vanish and the other two to be negatives. This direction has zero total. Consequently the candidate map sees 20 of the 21 invariant contrasts in one read. The second read restores all 21.

A diagnostic is to prepare equal and opposite amplitudes around $122,233,311$ versus $211,322,133$, all other entries zero. It is invisible to the first encoding and fully visible after Walsh transformation. Swapping which repeated class is sent to the central arrays changes that prediction. Comparing the three placements would decide between concrete encodings that all respect the same binary and tetrahedral symmetries.
