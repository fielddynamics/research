# Independent audit of the reduced solver

**The required number of complex coordinates depends on the measurement.** The isolated model needs 125 coordinates to reproduce every parent trajectory and 130 to include every long-time mean face current. Preserving all instantaneous currents for arbitrary initial fields requires all 132. With two cells joined by a resolved interface, even the mean-current requirement uses the entire field.

| Geometry | Distinct energies | Parent amplitudes | Parents and mean currents | Parents and instantaneous currents |
|---|---:|---:|---:|---:|
| One cell | 52 | 125 | 130 | 132 |
| Uniform pair | 156 | 250 | 260 | 264 |
| Resolved pair | 172 | 258 | 264 | 264 |

These are numerical ranks for complex-linear state compression at unit hopping, with zero depth and vacancy terms. All four bond orientations per interface law give the same ranks. Individual currents can still change markedly with the bond and launch.

## Independent reference

Run `python -B reduction_audit.py` from the engine folder with Node, NumPy and SciPy. It reconstructs the [GFD64 cell](reference/gfd64/model.py) from its triangulation and obtains the [port overlaps](INTERFACE_AUDIT.md) by integer triangle counts. The uniform control averages the 16 links between each pair of parent tiles. SciPy diagonalizes each real symmetric Hamiltonian by divide and conquer. The script uses neither the engine's Hamiltonian nor the reduced solver's eigenvectors as reference data.

Let $U$ contain orthonormal real columns for one energy. Write $E$ for the [parent embedding](MEMORY.md), and $R_l$ for the real skew matrix of [loop](CIRCULATION.md) $l$. A field $x+iy$ has oriented current $x^T R_l y$. For each energy, the script independently calculates the row spaces of three vertically stacked matrices by singular value decomposition.

| Target | Rows to retain inside that energy |
|---|---|
| Parents | $E^T U$ |
| Parents and time means | $E^T U$ and every $U^T R_l U$ |
| Parents and instantaneous currents | $E^T U$ and every $R_l U$ |

For the time mean, only equal-energy interference survives. For instantaneous currents a discarded direction must pair to zero even with fields at other energies. The last row tests that stronger condition directly. The numerical cutoff is $10^{-8}$ for energy gaps and singular values. Within-group gaps were below $10^{-11}$, the smallest distinct gap exceeded $7\times10^{-6}$, and the smallest retained singular value exceeded $0.0017$. These separations support the numerical ranks for the tested model. They do not prove a general exact rank theorem.

## What gets compared

For each geometry and target the script encodes and decodes **every coordinate unit vector** and compares the resulting orthogonal projector to the spectral reference. Eight normalized inputs then test evolution at times 0, 0.037, 0.43, 1, 3.15 and 12. They include general complex, uniform-child and real fields, an invisible current-carrying state and its conjugate, the signed Pascal shell, a mixed shell and the [v5 hidden-current launch](CIRCULATION.md).

The direct prediction for each time uses the full dense spectral propagator. The infinite-time mean uses a separate calculation,

$$
\overline J_l(z)=\sum_\lambda J_l(\Pi_\lambda z),
\qquad \Pi_\lambda=U_\lambda U_\lambda^T.
$$

Each term uses a whole energy projector, preserving interference within degenerate eigenspaces. The six time samples test transient currents separately. They play no role in computing the reference mean.

For every reduced model the decoded field, retained hidden component, all parent amplitudes, all 8 or 16 loops and their means must match the independently propagated **projected input**. The promised observables must also match the **original input**. The script uses the Euclidean norm across each output and the spectral norm for the projector. The acceptance threshold is $10^{-9}$. The observed discrepancies were below $4\times10^{-12}$ across all checks.

## Three controls that distinguish the outputs

1. The real random launch has zero mean current on every loop and nonzero currents during the run. In the opposite direction, the audit maximizes cell 0 A0 current within the globally parent-invisible energy-5 subspace. This gives a stationary current of +0.31491833 on a resolved port-0 pair, or its negative under conjugation, with identical zero parent histories.
2. For the unit opposite signed Pascal field $s$ in cell 0, choose $b=R_{B0}^T s/\|R_{B0}^T s\|$ and launch $(s+ib)/\sqrt{2}$. The initial B0 current is $\sqrt5/2$. In isolation or with a uniform link every time mean is zero. Removing $s$ loses the initial current even though all parent amplitudes and mean currents remain accurate.
3. The v5 hidden-current launch is defined by a **single cell**. Its globally invisible power on a resolved pair is 20.13986% at port 0. For this launch and port all 16 means agree with the parent model to within $10^{-10}$. Changing the port to 3 raises the invisible power to 70.00999%. The same comparison then exposes errors, including a sign change.

| Cell 0 loop, port 3 | Full mean | Parent-only mean |
|---|---:|---:|
| A3 | −0.09496326 | −0.00429030 |
| B0 | −0.04163790 | −0.00327626 |
| B1 | +0.01590456 | −0.00327626 |

The resolved port itself singles out two loops. For port $p$, cell 0 B$p$ and cell 1 A$p$ have vanishing current forms on the six-dimensional globally invisible subspace. The other fourteen forms have nonzero restrictions. A zero discrepancy on one face or preparation cannot validate a current model for arbitrary fields.

## A smaller launch code for a restricted family

The [history solver](MEMORY.md) provides a separate test. Choose a random unit field $u$ with uniform children and a random unit field $d$ from the orthogonal complement of the complete parent support computed above. This latter subspace stays invisible at all times. A single bank per geometry predicts $u$, $d$ and $(u\pm d)/\sqrt2$. A generic complex field outside this launch family must be rejected.

At 21 samples from time 0 to 1 the audit compares every parent and every loop against full-field diagonalization. It also compares the reading with the hidden launch omitted to the separate evolution of the uniform-child part. Reversing $d$ leaves all parents unchanged but alters the instantaneous currents. This checks that the solver adds the two complex fields **before** calculating currents.

| Geometry | Uniform-child coordinates | Permanently invisible coordinates | Total launch coordinates |
|---|---:|---:|---:|
| Single | 36 | 7 | 43 |
| Uniform pair | 72 | 14 | 86 |
| Resolved pair | 72 | 6 | 78 |

The total describes only the allowed initial data. The solver also stores a response bank and the parent history. These costs remain even when the launch code is small.

Across the nine geometries the compact solver's largest vector error was below $3\times10^{-14}$. In the resolved port-3 case, reversing the invisible component changed a loop current by 0.2644 while preserving all 72 parent amplitudes.
