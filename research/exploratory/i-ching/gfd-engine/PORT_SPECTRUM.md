# What the marked cell can excite

The [folded trigram cube](UNIFICATION.md) at the original signed energy 5 needs one energy-2 mode and three energy-6 modes. **Opening these ports at unit coupling removes even the single isolated energy-6 mode.** The two natural outer contrasts still exist as independent probes. Their spectral weight remains centered at 5.

## Exact test on open clusters

Run `python -B port_spectrum.py` with NumPy, SciPy, SymPy and Node. It reads the actual fine engine Hamiltonian for one cell, a port-0 pair, the central cell with four neighbors, and the next open shell. All calculations use zero depth and vacancy terms. The pair has two ends, the larger clusters have four or twelve terminal cells.

| Cells | Energy 2, either port law | Energy 5, uniform | Energy 5, resolved | Energy 6, either law |
|---:|---:|---:|---:|---:|
| 1 | 6 | 6 | 6 | 1 |
| 2 | 6 | 12 | 6 | 0 |
| 5 | 12 | 30 | 12 | 0 |
| 17 | 36 | 102 | 36 | 0 |

Multiply H by 36 to clear all mesh and interface denominators. Sparse elimination modulo the prime 1000003 proves a lower bound on the rational rank of 36(H−EI), hence an upper bound on the count. For the reverse inequality, take the isolated rational eigenspace and impose zero transmission to every incident neighbor. These single-cell solutions are independent across cells by disjoint support. Their summed dimensions match the upper bound in every table entry.

All surviving energy-2 states span a direct sum of **three modes per terminal cell**. The energy-2 radial probe on the marked cell has exactly zero overlap with this space, including in the two-cell case where the marked cell itself is terminal. At energy 5 the uniform ports retain all six modes per cell. The resolved ports retain three per terminal cell. These counts concern the tested finite trees at unit coupling.

## Which doublets are accessible?

Label a base tile by the offset f XOR u between its face and final child. Use the four normalized indicators of each offset on base tiles, with opposite signs in the two chambers. The three nonzero offsets give a symmetric sum W and two orthogonal contrasts T with coefficient rows (1,−1,0)/√2 and (1,1,−2)/√6. The central offset gives Z. Also test B = (√3 W−Z)/2, the original energy-6 eigenvector, and S, the signed 24-word Pascal pattern with opposite chambers.

The cycle of tips 1,2,3 about tip 0 rotates the entire cluster and commutes with H. The script checks the permutation on every tile, origin and cell. W, Z and S are fixed. Both contrasts have zero average over that cycle. Thus no linear evolution from W, Z or S can excite these contrasts while the cycle remains a symmetry. The argument holds for arbitrary common coupling, since both the local and intercell blocks separately commute with the cycle. It also explains why observing a radial current alone misses this sector.

For a direct launch in T the first spectral moment stays 5. The intercell hopping has zero expectation on a one-cell state. Uniform coupling leaves both contrasts at energy 5 because each has zero parent sum. Resolved coupling spreads them across doublets. The numerical table gives the closest energy to 6 with visible weight and the largest-weight energy, using the mean squared projection over the two orthonormal contrast probes. A weight of 1 would capture both fully.

| Resolved cells | Closest visible | Weight | Strongest | Weight |
|---:|---:|---:|---:|---:|
| 2 | 5.900617 | 0.00008852 | 4.965397 | 0.3571 |
| 5 | 5.877782 | 0.00077306 | 4.943394 | 0.4866 |
| 17 | 5.939320 | 0.00001075 | 4.990728 | 0.3259 |

The numerical read groups eigenvalues with successive gaps below 10⁻⁸ and calls weights above 10⁻¹⁰ visible. These thresholds do not enter the exact table. In the uniform five-cell cluster a promising-looking triplet at 6.016089 has weight below 10⁻²⁰ for B, T and S. Near-degeneracy alone would misidentify it. A different clock shift, asymmetric drive, nonlinear trajectory, periodic lattice or deeper mesh would require a separate test.
