# From four ports to a twelve-direction settlement equation

**Research continuation · GFD electromagnetic and gravitational field algebra**

The exact unloaded Stage VII lattice reduction in Chapter 15 produces a scalar screened FCC Laplacian. This study develops its band edge, normalization and source selection, then intersects that operator with the independently established conditional collective vacancy energy of Proof 27. These are two distinct results, not a claimed derivation of the nonlinear vacancy law from the microscopic Hamiltonian.

## Reading order

1. [Four-port geometry and the coupling polynomial](01-four-port-geometry.md) — 13, 17, 21 as neighbourhood versus route counts, exact FCC operator and anisotropy.
2. [Native spectral edge and long-range response](02-native-band-edge-and-green-function.md) — rational band-edge equations, effective norm, dispersion, staggered source, continuum Green function and infrared tests.
3. [Collective nonlinear settlement on the FCC lattice](03-collective-aqual-discretization.md) — local four-face capacity, exact six-edge flux, conservative twelve-neighbour assembly, Hessian and continuum AQUAL.
4. [Research synthesis and next experiment](04-native-to-settlement-bridge.md) — what is now connected and what remains open.

See [Verification](VERIFICATION.md) and [Sources](SOURCES.md). The inherited modules are copied unchanged from the preceding study. `twelve_direction.py` implements the new equations. `generate.py` produces all figures and numerical records. The archive is additive and intended for `research/em/geometric-algebra-atlas/studies/twelve-direction-settlement/`.

```sh
pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python -m pytest -q test_twelve_direction.py
OPENBLAS_NUM_THREADS=1 python generate.py
```
