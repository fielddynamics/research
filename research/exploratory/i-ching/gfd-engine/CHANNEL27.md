# Do 21 contrasts act as separate channels?

At zero momentum and unit resolved hopping, use the periodic vacuum response from B0 to A1 in [COLLECTIVE_READ](COLLECTIVE_READ.md). Use the same orthonormal contrast frame Q at both ends, so that the compressed transfer is K(t) = Qᵀ U(t)[A1,B0] Q. The smallest subspaces preserved at **every** read time have these dimensions.

| Frame | Yang Hui | Other swap-odd | Swap-even | Dimension of generated matrix algebra |
|---|---:|---:|---:|---:|
| Orientation | 1 | 6 | 14 | 233 |
| Grade | 1 | 6 | 4 + 10 | 153 |

This classifies the compressed transfers. The full 21-space can lose amplitude to the omitted direction. A singular vector decomposition at one time can still give 21 input and output directions. It cannot establish 21 successive physical transmissions.

## Exact certificate

1. All 24 permutations of the four labels commute with the periodic Hamiltonian when lifted to both sites, including their tetrahedral action on the Origin triplet. Exchanging sites and chambers together and reversing the triplet is also a symmetry, so the transfer block is symmetric under transpose.
2. The order-three permutation of nonzero labels fixes a 22-dimensional space. Swapping labels 1 and 2 exchanges the trigrams, preserves both contrasts and leaves 7 odd dimensions. The sign representation occurs once on the 64 tiles. Only triples of distinct labels can support it, since every other triple has an odd stabilizer. Those distinct triples are one orbit with alternating vector χ. This isolates χ from the other six odd dimensions. In the grade frame averaging over all 24 permutations further splits the even part into 4 invariant-label dimensions and their 10-dimensional complement.
3. To exclude further common invariant pieces, use the integer frame D from [GRAVITY_UNITS](GRAVITY_UNITS.md) and dual (DᵀD)⁻¹Dᵀ. Clear the dual denominator and form the first eight compressed powers of 36H using that dual on the left and D on the right. Apart from nonzero scalar factors these are the Taylor coefficients of K in the D basis. A common invariant subspace must be preserved by each coefficient.
4. Form two matrices by summing the eight powers with weights 1 and n respectively for n from 1 to 8. Starting at identity, multiply independent words on the right by either matrix. Elimination modulo 1009 certifies at least 233 or 153 independent integer matrices, hence at least that many over the complex numbers. These equal the sums of squared sector dimensions above, the symmetry upper bounds. Thus the generated algebra contains every matrix within each sector, independently. In particular there is no finer splitting. This argument concerns the family over time, without assuming that two numerical sample times determine it.

## One signed launch

On the four copies of χ ordered A0, B0, A1, B1 the full Hamiltonian restricts exactly to

    3 I + [ 0  -2    0   2/3 ]
          [-2   0    0    0  ]
          [ 0   0    0   -2  ]
          [2/3  0   -2    0  ]

The shortest route B0 → A0 → B1 → A1 gives amplitude i4t³/9 at leading order and power 16t⁶/81. The signed launch therefore samples just one of the contrast sectors. The 24 occupied words give eight orbit directions in the orientation frame. That shell is not invariant under the whole transfer family, since no sum of 1, 6 and 14 equals 8.

## Testing the proposed count

Both involutions in [NORM_AUDIT](NORM_AUDIT.md) have rank 21, positive projector rank 17 and trace 13. Their normalized signed expectations are −1 for Heaven and +1 for grade. Hence neither trace measures the response of χ. Let P± be the two eigenspace projectors of each involution. The cross column below gives ‖P+ K P−‖²_F. The excluded column gives ‖(I−QQᵀ) U[A1,B0] Q‖²_F. These are sums across unit inputs.

| Frame | Time | Signed power | Cross | Excluded |
|---|---:|---:|---:|---:|
| Orientation | π/4 | 0.02701664 | 0.01948942 | 0.03823600 |
| Grade | π/4 | 0.02701664 | 0.10223370 | 0.01906267 |
| Orientation | 1 | 0.08050740 | 0.03701222 | 0.04390645 |
| Grade | 1 | 0.08050740 | 0.12449332 | 0.02613257 |

The two 17/4 splits both mix. In grade the four-dimensional negative space differs from the four-dimensional label-invariant sector. Neither the trace ratio nor an intensity raised to power 21 follows from this single launch. The exterior volume read remains a separate observable.

Run `OPENBLAS_NUM_THREADS=1 python -B channel27.py` in this directory.
