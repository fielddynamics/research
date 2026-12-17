# Study 20 · One vortex and two measured outlets

[Six-page report](study.pdf) · [30 Python tests](test_throat_transport.py) · [Test output](checks.txt) · [Report source](study.tex) · [Figure generator](figures.py)

**Can the two outlets tell us which way the current crosses the Field Origin?** In the 36-coordinate cell studied here, reversing the relative phase of the inputs reverses the internal current while both complex outlet signals remain identical. This extends [Study 19](../native-transfer/), which separated chamber occupation from total outflow.

| Relative input phase | Outlet A | Outlet B | Total supplied | Transfer from the polar Origin into A |
|---|---:|---:|---:|---:|
| +90° | 2/15 | 2/15 | 4/15 | +2/15 |
| −90° | 2/15 | 2/15 | 4/15 | −2/15 |

Test 18 derives the result on an invariant subspace, checks the equations in all 36 coordinates and repeats the calculation numerically. The rates are equal and fixed at 1/2, the graph frequency is zero and the forcing has unit norm. A and B follow the port positions in Stage VIII. The current measures wave occupation. A physical interpretation as gravitational drive or brake requires a separate coupling law.

The [frequency experiment](results/resonance.pdf) keeps unequal outlet rates fixed while changing the frequency. The [phase experiment](results/direction.pdf) holds the frequency fixed. Pages 5 and 6 treat the static loading experiment and the separate condition under which a matched interface yields the simple GFD response.

## Reproduce

From this directory, run the same checks used by the [gravity suite](../verify_all.py) with Python 3.10 or later, NumPy, SciPy and SymPy.

    python -B -m unittest -v

To reproduce the numerical tables and figures, use the [tested package versions](requirements.txt) in a Python 3.12 environment.

    python -m pip install -r requirements.txt
    python -B test_throat_transport.py --tables results
    python -B figures.py

The module also supports `python -m pytest -q test_throat_transport.py`. It reconstructs the cell locally. No network, repository checkout or external measurements are required. The checks include exact rational and symbolic identities. Full linear solves use singular-value least squares with explicit residual and null-space checks. To rebuild the PDF, run `pdflatex study.tex` twice with Latin Modern, microtype, fancyhdr, geometry, hyperref and booktabs available.

## Reading the tests

| Tests | Question |
|---|---|
| 01–02 | Does a torque-free streamline obey the same rate equation as the rolling construction? How does a passive torque conserve angular momentum while dissipating kinetic energy? |
| 03–05 | Does the reconstructed cell match the two pinned integer matrices? Does it reproduce the upstream 6/5 output and 3/20 per ring? |
| 06–12 | What causes the two complex signals to agree? Do asymmetric input, a missing direction, altered coupling, detuning, a direct polar input or dark modes affect the conclusion? |
| 13–16 | Does the exact chamber-odd resolvent predict full graph results at new frequencies? What happens at all four bare poles and on both edges of the positive reversal interval? |
| 17–18 | Can output shares determine total flow or internal transfer? What part of the measurement is lost under relative phase reversal? |
| 19–22 | Does the active sector balance its axial charge? What changes when explicit receiver chains replace the sink? Are occupation, Hamiltonian energy and axial charge conserved with finite receiving chains? |
| 23–25 | Is acceleration dependence forced by input amplitude or conservation? What would separate two independent rate functions from a joint law? |
| 26–28 | Which angular signals reach the polar coordinates under a hypothetical static load? Does measuring one side alone give the same response? |
| 29–30 | What mismatch is hidden by independent calibrations on a 64-address interface? What AQUAL tangent follows if the polar response is identified with the correction to the field? |

## Numerical outputs

* [direction.csv](results/direction.csv) compares the two ports and the internal transfer as the relative input phase varies in the 36-coordinate cell. At ±90 degrees even the complex amplitudes coincide. Only one of their three components is printed per side. Test 18 compares all components.
* [matched.csv](results/matched.csv) uses 61 specified ratios of damping rates. The first column is an experimental setting in model units. It does not come from a measured acceleration.
* [frequency.csv](results/frequency.csv) varies graph frequency with equal phased inputs and rates 2 and 1/2. The rate-model solution is compared with an analytic calculation and explicit open receivers of common hopping 4. Truly dark points have no defined share and are omitted. Near-duplicate frequencies can arise where the fine grid crosses the coarse grid. The fraction of signed internal current is a current divided by the total outgoing flow. Recirculation allows magnitudes above one.
* [phase.csv](results/phase.csv) is the separate 33-site control comparing frequencies 1 and 2.
* [static.csv](results/static.csv) uses a positive shift and a load on the paired contacts. This experiment uses different boundary conditions and a different observable from the flowing graph. The parameters s and k have no assigned SI units.

The initial direction in the generated examples is (1,i,0)/sqrt(2). The tests also use other polarizations. Graph occupation means the squared wave amplitude. The axial charge is the generator of rotations in the excited triplet sector. A steady state can exchange occupation while preserving total occupation, with the source replacing losses. The dimensionless zero-frequency example has no implied nonzero mechanical power. The gravitational, angular momentum and energy identifications require independent physics.

## Repository basis

All source links point to revision 28fdf13f0e628c083af5ab0177cfa37f6b267841 of fielddynamics/research. The H and C arrays were compared directly with native_cell.py. The test fixes their hashes after conversion to little-endian 64-bit integers, with row-major byte order. It reconstructs the geometry from vertex indices. No other repository files are required.

* [36-coordinate geometry](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/research/gravity/paired-core/native_cell.py)
* [Stage VIII outlet and ring geometry](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/research/hadamard-null-cone-vortex-flywheel/verify_open_throat.py)
* [Study 19](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/research/gravity/native-transfer/throat.py)
* [Proof 18](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/proofs/constitutive-law-tug-of-war/constitutive_law_tug_of_war.tex)
* [Proof 27](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/proofs/collective-tetrad-settlement/PROOF.md)
* [Hourglass](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/research/vortex-hourglass/ROLL_RATIO.md)
* [Settlement](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/research/aqual/chapters/07_settlement_bridge.md)

The new loading, phase and frequency experiments are conditional extensions. No physical scale or Milky Way data were fit. The tests check the stated model properties. Establishing whether the proposed chambers exist is an open physical question.
