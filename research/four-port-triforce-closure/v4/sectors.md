# The two decompositions of 21 have different eigenspaces

**Result.** In the Chapter 6 Singer ordering, the Gram sectors of dimensions 7, 12 and 2 share respectively **one, four and zero** dimensions with the corresponding sectors of the central-zero reflected tensor. The Gram sectors describe periodicity along the cycle. The tensor sectors count the circulating factors in a three-digit amplitude. Both are orthogonal decompositions, but their projectors do not commute across decompositions.

## Compare the operators on the same space

Use the [chapter's signed line](../torsion-line/) with support $+7,+14,-9,-15,-18$ in zero-based indexing. Take the unit station basis $u_j=h_j/\sqrt{192}$ and $Ce_j=e_{j+1}$ modulo 21. The mapping $B=[v,Cv,\ldots,C^{20}v]$ sends detector coefficients to stations. Its Gram matrix $G=B^TB$ acts on detector indices. For comparison on physical station coordinates one needs $BB^T$. These agree here because $B$ is circulant. The [script](compare.py) checks that equality explicitly.

The all-ones vector in the 21 station coordinates is a superposition of contrasts. It is **distinct from the uniform 64-address mode**, which was removed before the comparison.

## Singer periods give all four Gram eigenvalues

Let $L_m$ project onto vectors periodic with period dividing $m$ for $m=1,3,7$. It averages the stations in each residue class modulo $m$.

$$
 L_m=\frac{m}{21}\sum_{j=0}^{21/m-1}C^{jm},\qquad L_3L_7=L_1.
$$

The autocorrelation of the signed line at lag $k$ is exactly

$$
 r_k=2[k=0]+2[7\mid k]+2[3\mid k]-1,\qquad 0\le k<21.
$$

Indeed, among nonzero lags the positive differences come from the two ordered differences of the plus pair and the six ordered differences of the minus triple. These are exactly the nonzero multiples of seven or three. Each remaining lag compares opposite signs. Thus

$$
 G=2I+6L_7+14L_3-21L_1.
$$

| Fourier order | Gram eigenvalue | Orthogonal projector | Rank |
|---|---:|---|---:|
| 1 | 1 | $L_1$ | 1 |
| 3 | 16 | $L_3-L_1$ | 2 |
| 7 | 8 | $L_7-L_1$ | 6 |
| 21 | 2 | $I-L_3-L_7+L_1$ | 12 |

The proposed grouping therefore gives $A_7=L_7$, $A_{12}=I-L_3-L_7+L_1$ and $A_2=L_3-L_1$. A second construction computes each spectral projector as $\prod_{b\ne a}(G-bI)/(a-b)$ using the four eigenvalues. The implementations agree exactly.

## Tensor projectors and a short obstruction

Put $d=(3,-1,-1,-1)^T$, $E=\mathbf1\mathbf1^T/4+dd^T/12$ and $Z=I_4-E$. On the 64-address space, sum all tensor products with $k$ factors $Z$ and $3-k$ factors $E$. Restrict the sum to the station space to obtain $Q_k$. The ranks of $Q_0,Q_2,Q_3$ are 7, 12 and 2. A single circulating factor cannot survive the simultaneous third-turn.

Every Gram spectral projector is circulant, so its diagonal is constant. The diagonal of $A_7$ is $1/3$. But station 0 has frequency 100 and is wholly bright, whereas station 3 has frequency 211 and squared bright projection $1/9$. Hence $Q_0$ cannot equal $A_7$, even after simply permuting station labels. In fact, station 0 and its seventh shift have different bright projections. This simple test concerns the specified tensor alignment. The [receiver analysis](../03-receivers.md) explains coordinate conventions.

## Exact intersections

For orthogonal projectors $A,Q$, the nullspace of $2I-A-Q$ is their common range. Its quadratic form is the sum of the squared residuals from the two ranges. As a second test, use $\operatorname{rank}A+\operatorname{rank}Q-\operatorname{rank}[A\ Q]$.

| Gram sector | Bright $Q_0$ | Two circulating $Q_2$ | Three circulating $Q_3$ |
|---|---:|---:|---:|
| $A_7$ | 1 | 0 | 0 |
| $A_{12}$ | 0 | 4 | 0 |
| $A_2$ | 0 | 0 | 0 |

The common bright direction is $\sum_{i=0}^{20}e_i$. The four shared directions of the 12-dimensional pair include $e_3-e_6-e_{10}+e_{13}$. [Exact output](comparison.txt) lists a complete integer basis for each intersection. The dimension bound for any two 12-dimensional spaces in 21 dimensions is three, so the observed four exceed this lower bound by one.

## How much of one sector projects onto another?

The trace $\operatorname{tr}(AQ)$ sums squared projection lengths over an orthonormal basis of the first sector. It can be positive even for a zero-dimensional intersection. It equals the sum of the squared cosines of the principal angles.

| Gram sector | Bright | Two circulating | Three circulating |
|---|---:|---:|---:|
| $A_7$ | $73/27$ | $32/9$ | $20/27$ |
| $A_{12}$ | $680/189$ | $460/63$ | $208/189$ |
| $A_2$ | $44/63$ | $8/7$ | $10/63$ |

The commutators of the three matched pairs have ranks 10, 16 and 4. For the two-dimensional pair, the squared principal cosines are $1/7$ and $1/63$. The seven-dimensional pair has one common direction and one right angle. The script gives the full characteristic polynomials of $AQA$ on all 21 coordinates. Remove $21-\operatorname{rank}A$ structural zero roots when reading the matched principal angles.

Only five independent directions can be assigned simultaneously to a single grouped Gram sector and a single tensor sector. The other sixteen require superpositions in at least one description. This rules out an identification by the shared dimension counts. Neither classification by itself supplies a dynamical response law.
