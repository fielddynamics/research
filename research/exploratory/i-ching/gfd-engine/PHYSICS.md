# Independent physics checks

This file covers the original cell and uniform network baseline. See [INTERFACE_AUDIT.md](INTERFACE_AUDIT.md) for the resolved network.

The tested implementation agrees with the finite graph equations in [MODEL.md](MODEL.md). The reference is [fielddynamics/research at e686fec](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7) and the accompanying *Four faces and the dynamics of 64 addresses* analysis.

## What was checked

- **Return graph.** Recover the three origin couplings from the target scalar eigenvalues in Proof 31. Verify the spectrum and the complete return matrix at π. This timing is specific to the tuned 15-site graph.
- **Geometry and lattice.** Rebuild both surfaces with integer vertices. Find adjacency by intersecting triangle vertex sets. Locate each port by its apex and the physical base centroid. A base belongs to the opposite surface from its apex. Check every displacement and matrix entry in open clusters of 1, 2, 5 and 17 cells. Fourier summation of the four Stage IX port blocks matches the unfiltered Bloch matrix in `paired-core/native_cell.py` at four independent wavevectors.
- **Registers.** Check the full 132-coordinate matrix, contact indices and 64 bottom-first trigram labels against GFD64. Compare Walsh sweeps with tensor products and grade powers with orthogonal projectors, including the average over three spatial rotations.
- **Transport.** Test complex inputs with every cell occupied. For each cell, its power derivative equals incoming minus outgoing interface flux. The diagonal pair force contributes zero directly to this derivative. Each face loop sums oriented currents on its 12 edges, including depth coupling. Signed power sums squared projections onto the normalized alternating pattern. Neither measurement implies the other.

## Numerical results

Errors below are the largest absolute differences in complex amplitudes from a local run. The random tests use fixed seeds and elapsed time 0.375. Results can vary slightly across platforms.

| Test | Independent reference | Maximum error |
|---|---|---:|
| All linear sizes | SciPy exponential action | < 1 × 10⁻¹⁴ |
| 17 refined cells, 2,244 amplitudes, g = 1.25, ω = 0.75 | SciPy DOP853 | < 1 × 10⁻¹¹ |
| Single TetB contrast, g = ω = 1, time 2 | DOP853 in compare.py | < 1 × 10⁻¹¹ |
| Opposite signed chambers, radius 0.975, time 0.15 | Exact phase evolution | < 1 × 10⁻¹⁰ |

**Existing GFD64 experiment.** With the standard TetB contrast and g = 1, we compared every sample of both signed power traces in `power.csv` from time 0 to 32 at intervals of 0.01. With ω = 0 the sampled peak was 4.61323% at 13.38. With ω = 1 it was 8.24845% at 18.93. The maximum discrepancy across 6,402 values was below 0.00000001 percentage points. These peaks measure projection onto the signed pattern. Circulation requires a separate current measurement.

For the exact phase test the bare eigenvalue is 5 and the depth eigenvalue is 2. Each occupied pair stays at radius r. The exact phase multiplier is exp[−it(5 + 2ω + gr/(1−r))], with g = 1.25 and ω = 0.75. Very close to capacity the frequency diverges. The audit checks that exhausting the integration budget restores the entire prior state. These short trajectories give no uniform long-time error bound.

The finite lattice uses the overlapping-origin placement. The uniform refined port lift, continuous depth term and placement of Study 22's pair interaction on refined tiles remain model choices. The tests establish consistency with those choices. They do not establish a physical gravitational scale or spontaneous preparation of a signed background.

## Reproduce

Run the first command with Node, Python 3.10+, NumPy and SciPy. The optional source comparisons execute Python from trusted local research folders. The final comparison also requires SymPy.

    python -B audit_physics.py
    python -B audit_physics.py --research /path/to/research --gfd64 /path/to/gfd64
    python -B compare.py /path/to/research
