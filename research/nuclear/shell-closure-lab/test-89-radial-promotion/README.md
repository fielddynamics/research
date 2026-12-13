# Test 89 · Can radial energies distinguish rows?

**Hypothesis.** Row-specific radial relaxation and relativistic shifts can separate configurations with identical subshell counts. This test supplies a conventional electronic-structure comparison for the GFD count. No nuclear data or 64-address interactions enter these energies.

## Method

[radial.py](radial.py) constructs spherical spin densities at a prescribed occupancy. Each subshell takes maximum spin with fractional occupations uniform over magnetic labels within each spin. Solve radial self-consistency with PBE exchange and correlation. PySCF supplies uncontracted ANO-RCC basis functions, one-electron matrices and LibXC derivatives. The solver integrates the spherical Hartree potential with enclosed and exterior charge sums on a logarithmic radial grid. The one-electron spin-free X2C calculation leaves out spin–orbit interactions and density picture-change corrections. The resulting energy differences approximate configuration energies.

All three sweeps cover 158 configurations on 47 atoms with competing options. Candidate 0 is Madelung, followed by available one- and two-electron s→d moves and an allowed f→d move. Check [the candidate table](../test-90-configuration-energy/candidates.csv) for the actual order. Changing from 1,200 to 2,400 points leaves all winners unchanged. The largest shift in relative energy is 0.01201 eV. Contracted basis checks showed large nonrelativistic sensitivity for W, so the archived results use the same **uncontracted** basis in both calculations. [Closed-shell control](control.py) compares krypton with standard PySCF RKS. The extrapolated total differs by 0.000018 Hartree. This checks the implementation for one closed shell.

## Observations

| One s→d promotion relative to Madelung (eV) | Nonrelativistic | Scalar relativistic |
|---|---:|---:|
| Cr | −2.171 | −1.976 |
| Mo | −2.806 | −2.273 |
| W | −2.523 | −0.733 |
| Ni | −1.518 | −1.155 |
| Pd | −3.970 | −3.053 |
| Pt | −3.765 | −0.868 |

The W promotion becomes less favorable but still wins incorrectly. The Pt minimum changes from double to single promotion, correctly. Pd prefers double promotion. Ni remains wrong.

[ions.py](ions.py) separately removes 4p electrons at fixed nuclear charge from Ga through Kr. It computes relaxed energy differences for each prescribed ionic configuration. No measured anchors enter. Across the [21 comparisons](ions.csv) MAE is 0.275691 eV, with 0.104618 on six neutral atoms and 0.344121 on 15 ions. Across Test 87's four interior neutral atoms the error is 0.107184 eV. Observations come from [NIST](../test-87-shell-occupancy/nist_4p.csv). The calculations omit multiplet and spin–orbit resolution.

**Finding.** Radial dynamics distinguish periods, but approximate spherical energies still misorder several configurations. See [Test 90](../test-90-configuration-energy/) for all 83 decisions.

## Reproduce

Use Python 3.12 with NumPy, SciPy and PySCF 2.11.0. The short audit needs only NumPy and SciPy.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B radial.py --nonrel > nonrel.csv
python3 -B radial.py > pbe.csv
python3 -B radial.py --grid 2400 > fine.csv
python3 -B ions.py
python3 -B control.py
python3 -B verify.py
~~~

[Audit](checks.txt) · [Krypton convergence](kr_control.txt) · [PBE](https://doi.org/10.1103/PhysRevLett.77.3865) · [PySCF](https://pyscf.org/)
