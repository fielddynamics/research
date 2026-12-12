# Test 41 · One receiver and four tetrahedral neighbors

[Task](TASK.md) · [Verifier](verify_star.py) · [Exact polynomials](certificates.json) · [Visible frequencies](modes.csv) · [Summary figure](../test-43-polarization/four-neighbors.pdf)

## Question and geometry

Can four neighbors generate the [Test 34 two-level profile](../test-34-four-gains/) in a single autonomous mode? Use the four direct neighbors of one receiver on the [Test 38 diamond graph](../test-38-facing-ports/). The five cells have 180 complex coordinates. Each neighbor interacts with the receiver through one reciprocal port. The four neighbors are on the same sublattice and have no direct links to one another. This is a finite truncation, with no exterior lattice or forcing. Identifying the four sources with alpha inventories is a hypothesis. No alpha particle is represented by a measured wavefunction here.

For both full and filtered unit-strength interfaces, the central **intensity** score in any single-frequency state is at most **1/3**. This includes coherent superpositions of degenerate eigenvectors. The bound is different from the 80% limit for amplitudes in [Test 35](../test-35-native-midpoint/).

## Exact spectral check

On the central eight triangles, use the Walsh columns $(1,p)$ and the three pairs $(s_i,p s_i)$ with $p=s_xs_ys_z$. The script multiplies the complete star Hamiltonian by 9 or 54 to obtain an integer matrix $M$. For the eight embedded columns $B$, it computes $B^TM^jB$ exactly. The scalar and vector pairs decouple, with three identical vector blocks. The following are the numbers of distinct frequencies visible in each sector.

| Interface | Scalar | Vector | Shared roots |
|---|---:|---:|---:|
| Full | 17 | 28 | 0 |
| Filtered | 17 | 19 | 0 |

The polynomial degree candidates were identified in a numerical pilot. The verifier solves for each monic polynomial using traces of the two-column moment matrices, verifies that it annihilates the actual columns and checks square-freeness and coprimality. By the recurrence the moment block identities extend to all orders. For each sector the rational resolvent is $N(x)/q(x)$. The verifier computes $N$ by multiplying the large-$x$ moment series by $q$ and retaining the polynomial part. The determinant of each two-by-two numerator vanishes modulo $q$ while its trace is coprime to $q$. Thus the visible residue has rank one per block at each root. Neither visible polynomial shares a root with the rescaled [Test 40 drive cubic](../test-40-resonant-step/). Invisible modes cannot change the eight recorded amplitudes.

## Proof of the shape ceiling

For four layer means $g_1,\ldots,g_4$ let $J=(g_3+g_4-g_1-g_2)/2$, $u=g_2-g_1$, $v=g_4-g_3$ and

$$S=\frac{J^2}{J^2+(u^2+v^2)/2}.$$

A constant profile has no step. A scalar-sector amplitude $a+dp$ alternates between two values, so the intensity has $J=0$. By the rank and disjointness checks every nonzero vector-sector amplitude is $(b+ep)(s\cdot z)$ with a common complex unit vector $z$. This covers all relative phases in the triplet. Set $m=|b-e|^2$, $l=|b+e|^2$, $R=|z_x+z_y+z_z|^2$ and $Q=(4-R)/3$. Each group of four tetrahedral signs has second moment $4I$. Thus the four mean intensities are

$$(mR,\ lQ,\ mQ,\ lR).$$

Here $2J=(l-m)(R-Q)$, $u+v=(l-m)(R+Q)$ and $u-v=(l+m)(Q-R)$. Since $m,l,R,Q$ are nonnegative, both $|u+v|$ and $|u-v|$ are at least $2|J|$. Therefore $(u^2+v^2)/2\ge 2J^2$ and $S\le1/3$.

The largest scores across orientations in each vector mode occur for $R=0$, since $|R-Q|/(R+Q)$ is then maximal. Numerical maxima are 0.333212 and 0.333333 for full and filtered interfaces. For a linear amplitude read the scalar sector still has zero jump and the vector sector has zero parity, giving the separate 80% bound.

Run **python verify_star.py** after Test 38. The score is nonlinear, so this argument cannot be applied to averages of different modes. [Test 42](../test-42-neighbor-phases/) computes those averages directly.
