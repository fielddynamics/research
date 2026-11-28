# Electromagnetic field algebra — research programme

*Field Dynamics Research · 28 November 2026 · exploratory working edition*

This programme connects the algebra reference to all three branches of the electromagnetic research: the SST Maxwell action, the Clifford cube, and the older geometric coupling/particle assignments. It starts from the existing equations and investigates how they function together. It neither changes the SST nor promotes a proposed microscopic identification to a physical theorem. Each task has an initial derivation, a precise research question, links to inherited work and a next mathematical investigation.

## Reading order

| Task | Research subject | Initial result or direction |
|---|---|---|
| [EM01](tasks/EM01-signed-clifford-cube.md) | Signed Clifford coupling versus unsigned cube | Face holonomy and distinct spectra |
| [EM02](tasks/EM02-sst-maxwell-duality.md) | SST Maxwell equations on the cube | Grade-projected medium equation, dual medium and energy exchange |
| [EM03](tasks/EM03-spinor-phase-and-gauge.md) | Complex polynomial, spinor and electromagnetic phase | Exact phase circle, two-angle curvature and holonomy |
| [EM04](tasks/EM04-native-charge-and-spectral-inventory.md) | Native H36 charge and conserved inventory | Exact zero dephased chamber-odd occupation |
| [EM05](tasks/EM05-gauge-links-and-continuity.md) | Gauge transport and discrete Maxwell | Cochain action and closed-loop phase |
| [EM06](tasks/EM06-four-port-polar-axial-response.md) | Neighbour phase and Origin observables | Scalar, polar and axial selection by Hadamard coordinates |
| [EM07](tasks/EM07-vortex-recruitment-and-photons.md) | Radial electric recruitment and propagating modes | Discrete scalar/vector propagator and impedance distinction |
| [EM08](tasks/EM08-electromagnetic-closure-and-boundaries.md) | Field closure, multipoles and electrostatic energy | Weighted boundary functional and exact radial energy |
| [EM09](tasks/EM09-fine-structure-and-gravity.md) | Fine structure, pair algebra and constants | Sensitivity and eliminated constant relation |
| [EM10](tasks/EM10-gauge-groups-and-mixing.md) | A4, V4, electroweak mixing and unification | Representation distinction and quantitative running |
| [EM11](tasks/EM11-charge-quantization-and-anomalies.md) | Popcount, charge sign and anomaly cancellation | Walsh charge map and general colour-number family |
| [EM12](tasks/EM12-electromagnetic-backreaction-and-clock.md) | Electromagnetic energy, lapse and gravity | Work-conjugate lapse variation and closure response |

## Executed algebra

[Initial findings](INITIAL_FINDINGS.md) summarizes the calculations in `verify_algebra.py`; `results.json` contains the complete recorded results. Exact symbolic checks validate the algebra, not a physical interpretation. The native geometry is the inherited H36 transcription used in the previous exploratory suites. See [sources](SOURCES.md). These are new research notes and initial calculations, not twelve completed proofs. No existing EM note or test is overwritten.

```sh
python -m pip install numpy sympy
python verify_algebra.py
```

## Approach

Compute observables across states, retain counterexamples and alternative interpretations, distinguish algebraic coordinate changes from dynamical mechanisms, and follow useful patterns even when they do not match an anticipated result. The eventual goal is a physically normalized electromagnetic response derived from the GFD geometry and state, not an imposed target that every model must satisfy.

The three observation figures can be regenerated after installing matplotlib: `python plot_results.py`.
