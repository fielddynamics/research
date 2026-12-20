# Four-port field closure and Triforce coupling

Research notes on tetrahedral quadrature, the Chapter 5 connection addresses, the Chapter 6 Hadamard circuit and the Chapter 10 solar boundary problem. The source document is preserved as supplied. The notes distinguish exact identities, modelling choices and numerical comparisons.

**Main result.** Five Singer contrasts identify all 24 difference addresses after subtraction of their mean. Reflection of uncovered tips conserves the mean while leaving mixing between contrasts. A depth-weighted Green function gives $17/13$ in the diagonal model. The two reflected operators tested here do not produce this fraction exactly. The solar calculation gives the response to a prescribed shell perturbation. A physical law assigning that perturbation remains open.

## Reading order

1. [Original nine-page PDF](Four-Port%20Field%20Closure%20and%20Triforce%20Coupling.pdf) and [field equations and quadrature](00-field-math.md). The PDF records the original claims, including the ones corrected below.
2. [Mathematical review and corrections](01-review.md). This covers the symmetry distinction, stagnation expansion, flux coefficients, duality and limits of the original tidal estimate.
3. [The five contrasts and the 64-address bond](02-addresses.md). The address indicator, five quartets, mean exchange and serial-return obstruction are derived here.
4. [Receivers and gravitational calibration](03-receivers.md). This compares the rank sequences, the two decompositions of 21 and the physical assumptions behind the proposed gravitational constant.
5. [Reflection, finite-field routing, resolvent and solar interface](04-closure.md). This gives both tensor spectra, the repaired generator, the signed trace and the exact anisotropic quadrupole coefficient.
6. [The signed torsion line and its cyclic basis](torsion-line/README.md). This extends the five-contrast identity to every cyclic $(21,5,1)$ support with two plus signs, checks all 420 signed vectors and gives the two exact Gram matrices and Green functions.
7. [Physical response and two-stage Hadamard reflections](response-law/README.md). Four diagrams, the passive junction model, all 21 gains, the signed circuit tests and a separate comparison with hexagram coordinates.
8. [v4 spectrum, reconstruction and Gram versus tensor sectors](v4/README.md). Exact period projectors, sector intersections, damped modes, bond generators and both detector inverses.
9. [Chapter 6 highlight equation and v4 test](highlight/README.md). The diagonal return identity, the condition for a 17/13 trace ratio and the response to each of the 21 shifted torsion masks.
10. [Testing the two-state constitutive law in v4](v4/constitutive/). Signed traces, transition ranks, the interval test for 17/13 and the gauge, flag and dissipation audit.
11. [Dual-chamber wiring and the signed cycle](v4/wiring/). Two balanced measurements, the three-port recurrence, feedback tests and the obstruction in the full tensor engine.
12. [Hexagonal boundary and chamber polarization](hexagon/). Six-sector integration, exchange symmetry, all six local references, the lossless detector test, and exact bond and Floquet checks.
13. [Logarithmic vacancy cost and AQUAL](hexagon/vacancy/). A conditional statistical derivation, a closed-system counterexample, the angular frame and field energy, and finite-reservoir tests.
14. [Does the 64-address field supply the reservoir?](hexagon/reservoir/). Exact dipole overlaps, seven-pair stationarity, Gaussian drive, fixed-energy controls and AQUAL normalization.
15. [Cluster, dual-chamber and Singer equilibrium tests](hexagon/reservoir/cluster/). Microscopic swaps, complementary coupling, memory and the stationary AQUAL criterion.

Related work includes [the four-port model](../four-port-field-model/), [the Hadamard circuit](../../proofs/hadamard-gravity/), [the mountain scale](../../proofs/sst-mountain-scale/) and [the gravitational calibration](../g_from_topology/).

## Reproduction

Use Python 3 with NumPy, SymPy and mpmath. Run from this directory with assertions enabled. The first script uses floating-point quadrature. The other scripts use exact algebra with numerical evaluation of selected quantities. [Reference output](checks.txt) records the runs.

```sh
python gfd_checks.py
python bond.py
python closure_exact.py
python receiver_check.py
```

The bond script writes five CSVs and checks the matrix round trips. Columns are inputs and rows are outputs. Open address labels as text to preserve leading zeros.

| File | Contents |
|---|---|
| [address-map.csv](address-map.csv) | Difference indicator and all 21 unnormalised contrasts |
| [bond64.csv](bond64.csv) | Original face-relative bond, before any average removal |
| [bond22.csv](bond22.csv) | Restriction in the basis of the constant and 21 unnormalised contrasts |
| [bond21.csv](bond21.csv) | Transmission after global mean removal |
| [return21.csv](return21.csv) | Exact 21-step return with the Chapter 6 switch |

For the orthonormal form of the 22-dimensional matrix, divide the off-diagonal entries of the mean row by $\sqrt3$ and multiply those of the mean column by $\sqrt3$. The scripts use central-first or lateral-first order as documented in each calculation.

The original PDF has SHA-256 digest `1efea7460cd5029318aeb8a3bff1f32f643ae5235745506b9f45294037e770c4`.
