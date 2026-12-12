# Recursive tetrahedral networks and the 21 invariant loop modes

[Verifier](verify_recursive_quartets.py) · [Results](recursive-quartets.json) · [Full scan](quartets-full.csv) · [Filtered scan](quartets-filtered.csv) · [Figure PDF](recursive-quartets.pdf) · [Previous study](PACKING_RESONANCE.md)

The [follow-up polynomial calculation](DELTA_POLYNOMIAL.md) counts the zero-, one- and two-loop additions and derives the filtered weights for the sequential scan.

**Result.** The 64-cell network has 63 independent graph cycles. A threefold rotation leaves 21 independent combinations unchanged. With the filtered Flower interface all 63 cycles occur at a single model frequency. Synchronized input has zero overlap with that group. Independent clockwise and counterclockwise input components can span it. The test of nuclear shell positions fails beyond 8.

![Peak weights and the invariant input span](recursive-quartets.png)

## 1. How the quartets connect

Use the repository's 36-coordinate [Stage IX cell](../hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py) and both [Flower matrices](../hadamard-null-cone-vortex-flywheel/closure-audit/flower-pair/solve_flower_pair.py). Label cells by base-four words of length $d$. Within each prefix, for $i<j$, connect the word ending in $i\,j^k$ to the word ending in $j\,i^k$, where $j^k$ means $k$ copies of the digit. Use port $j$ on the first cell and $i$ on the second. At $k=0$ this reproduces the same-chamber [six-link quartet](TETRAHEDRAL_DRIVE.md). At $k>0$ it uses a spare port on the corresponding corner of each smaller assembly. Matching uses the same transposition of outer tile labels. All levels use the existing weights.

This is a candidate extension on the Sierpiński graph $S(d,4)$. It has $V=4^d$ cells, $E=4E_{d-1}+6=2V-2$ links, and exactly four spare ports. The verifier checks port use explicitly. The largest system has 2,304 internal coordinates. These are resonant connections between cells. The graph does not specify distances, nucleon species or a Pauli occupation law.

## 2. An exact counting result

Pick an orientation on each edge. A current with zero net inflow at every vertex belongs to the kernel of the oriented incidence matrix. On a connected graph that kernel has dimension $E-V+1=V-1$. Rotate the tetrahedron by cycling digits $1,2,3$ simultaneously at every depth, fixing 0. Only the all-zero vertex is fixed. No edge is fixed, since an order-three rotation cannot interchange two endpoints. The trace on vertices is one and on edges is zero. Removing the constant vertex mode leaves vertex trace zero. By the incidence map, the trace on cycles is therefore zero for each nonidentity rotation.

Averaging the three rotations gives the invariant rank $(V-1)/3$. The cycle count alone is shared by other connected graphs with this edge count. The invariant split also uses the specified symmetry.

| Cells | Links | Independent cycles | Rotation-invariant cycles |
|---:|---:|---:|---:|
| 4 | 6 | 3 | 1 |
| 16 | 30 | 15 | 5 |
| 64 | 126 | 63 | 21 |

Contracting each child assembly to a vertex gives a $K_4$ graph with three independent cycles. At depth three the internal nodes give $3,12,48$ new cycle dimensions from coarse to fine. At the root there is one invariant. On each lower level the all-zero prefix is fixed and contributes one invariant. Every orbit of three other prefixes contributes three. This gives **1, 4 and 16**. Assigning weight $s$ to the middle grade yields $1+4s+16$. The graded count matches the [earlier hierarchy](SIERPINSKI_COUNTS.md). Identifying a physical middle-grade sign or energy still requires a dynamical argument.

## 3. When the graph cycles are also frequency modes

The filtered interface has rank one, $W=vv^T$ with $v=(1,1,1,6)^T/\sqrt{54}$. Write $A$ for the four columns that insert $v$ at the four local A ports. Let $h$ be the isolated cell operator. At a frequency $\lambda$ outside its spectrum, the four input amplitudes $t_i$ at cell $i$ produce

$$x_i=(h-\lambda I)^{-1}A t_i,\qquad
y_i=A^Tx_i=(aI+b\mathbf1\mathbf1^T)t_i.$$

The two scalar coefficients follow from tetrahedral symmetry. On a link the input at each end equals the other end's output. An unused input is zero. The code computes $a$ on a contrast and $a+4b$ on the common vector by exact rational linear algebra. It isolates one root each of $a=+1$ and $a=-1$ in $(-6,-5)$ and checks that neither is a pole of the isolated cell. The degree-seven polynomials are in the results file.

| $a$ | $\lambda$ in model units | $b$ | Edge constraint | Dimension at 64 cells |
|---|---:|---:|---|---:|
| +1 | −5.511594294 | −0.279723002 | Equal at the ends | 62 |
| −1 | −5.040470961 | +0.231396421 | Opposite at the ends | 63 |

**Proof of multiplicities.** Put $c_i=\mathbf1^T t_i$. Substituting the two end equations on each link at $a=\pm1$ gives $c_i=-a c_j$, since $b\ne0$. At $a=+1$ the graph contains a triangle, so every $c_i$ vanishes by connectivity. At $a=-1$ every $c_i$ equals a common $c$. Summing all edge ends gives $Vc=bEc$. Here $b<1/2$ and $E<2V$, so again $c=0$.

Thus $y_i=a t_i$ and every edge carries just one free amplitude before the vertex sums are imposed. At $a=-1$ the vertex constraint is oriented incidence and has rank $V-1$. At $a=+1$ the unsigned incidence has rank $V$, because a left null vector would alternate signs around a triangle. The solution dimensions are $V-1$ and $V-2$ respectively. The local inverse lifts these solutions uniquely into the full cell coordinates. The verifier compares these lifted spaces with the entire numerical eigenspaces at depths 1, 2 and 3.

The full interface transmits additional transverse tile differences. It has no eigenvalue at either of these two frequencies for the three completed networks tested. The graph still has 63 cycles at depth three. Treating them as degenerate modes uses the filtered dynamics.

## 4. How rotation and phase select the response

Repeat the normalized [circular inputs](PACKING_RESONANCE.md) on every quartet. Within a quartet the axes are indexed by the last address digit. The table gives squared input projection onto the **63-dimensional oriented cycle group** for the filtered 64-cell network. Two signs denote a phase difference of $\pi$.

| Input | Projected weight |
|---|---:|
| Synchronized, same handedness | 0 within numerical precision |
| Repeated $+,-,+,-$ | 49.6719% |
| Largest of 64 Walsh sign patterns | 52.8914% |
| Maximum over all complex amplitudes, fixed common handedness | 55.1910% |

The projection norm measures the fraction of a prepared input in a frequency group. The number of independent projections measures something different. For a matrix $F$ of input columns and an orthonormal basis $Q$ of the cycle modes, the accessible dimension is the rank of $Q^\dagger F$. Applying the rotation average before taking the rank gives the invariant dimension.

| Cells | One handedness | Both independently | Invariant, one | Invariant, both |
|---:|---:|---:|---:|---:|
| 4 | 3 | 3 | 1 | 1 |
| 16 | 12 | 15 | 4 | 5 |
| 64 | 48 | 63 | 16 | 21 |

**Why the rank changes.** For the isolated polar triplet embedding $Y$, tetrahedral symmetry makes the four rows of $A^T(h-\lambda I)^{-1}Y$ proportional to the tetrahedral sign vectors. The coefficient is nonzero at the cycle frequency. In the local frames used here the circular polarizations satisfy $s_i^T h_i=0$ and $s_j^T h_i=s_i^T h_j$ for a common handedness. Thus synchronized drive within a quartet has no external-port read and equal reads across each internal link. An antisymmetric edge input has zero overlap with it. This accounts for one null direction in each of the 16 quartets. The local triangle cycles alone give rank three per quartet, as checked at depth one.

With both circular polarizations available independently, a cycle orthogonal to all inputs would have a local polar vector parallel to the cell's remaining port axis. Zero-sum port amplitudes must then be proportional to $(3,-1,-1,-1)$, with the 3 on that axis. Along each internal edge the local coefficients would have to be opposites. A triangle forces all of them to vanish. Thus the full cycle space is accessible. This enlarged drive allows a superposition of both handedness components on a cell. It does not establish that one physically retained vortex can realize every such drive.

The other frequency group, with **62** dimensions, receives 99.2861% of the synchronized input. This same fraction already occurs in a single quartet. The synchronized quartet is transverse at its spare ports, so the filtered ports cannot transmit that excitation to the next level. The persistence of the large fraction is consistent with independent quartets, without collective synchronization across all 64 cells.

## 5. Test of the shell positions

For each prefix of the 64 addresses, retain both endpoints of every internal link and omit links to vacant cells. At each occupancy solve the whole operator, grouping equal eigenvalues. The score is the largest squared projection of the unit synchronized input at any one frequency. A local peak must exceed both neighboring scores by more than $10^{-7}$. Results are unchanged when the line grouping tolerance changes from $10^{-11}$ to $10^{-7}$. The CSVs include the separate time-mean return $\sum_\lambda w_\lambda^2$ in the grouped spectrum.

Only after the scan, compare with one-species pair counts $M/2=1,4,10,14,25,41,63$. This assumes one pair per occupied cell for the species under consideration. An alpha interpretation would require both species. A cell count and the dimension of a frequency space cannot be interchanged.

| Occupied cells | Candidate closure | Full weight | Filtered weight | Local peak |
|---:|---:|---:|---:|---|
| 1 | 2 | 100.00% | 100.00% | Endpoint |
| 4 | 8 | 98.68% | 99.29% | Both |
| 10 | 20 | 29.60% | 81.16% | Neither |
| 14 | 28 | 21.03% | 86.34% | Neither |
| 25 | 50 | 33.92% | 95.31% | Neither |
| 41 | 82 | 21.10% | 96.86% | Neither |
| 63 | 126 | 45.41% | 95.87% | Neither |

All 15 interior multiples of four are peaks with the filtered interface. The full interface gives 14 peaks, 13 of them multiples of four. Its synchronized weights at 4, 16 and 64 cells are 98.68%, 77.48% and 54.31%. Interchanging the two remaining outer tile labels on each higher-level link changes the latter two to 64.68% and 56.93%. This is a wiring sensitivity test.

**Conclusion.** Recursive wiring provides a concrete 21-dimensional invariant mode space under the filtered equation. The numerical coincidence $2\times63=126$ is not a prediction of the neutron shell. At the corresponding occupancy of 63 cells neither interface produces a peak. The next question is which of the available loop polarizations remain accessible under a derived local inventory constraint, and which energy changes when a pair is added. This calculation has no mass calibration or binding prediction.

## Reproduction

Run **python verify_recursive_quartets.py --plot** in this directory with NumPy, SciPy, SymPy and Matplotlib. Setting OPENBLAS_NUM_THREADS=1 can reduce runtime. The default recomputes all 128 spectra in the two scans plus the completed-network controls. The optional **--reuse-scans** reads the CSVs and repeats the symbolic and completed-network checks.
