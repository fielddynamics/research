# Chapters 14–15 — verification register

Source: exact previous package `gfd_flywheel_radial_continuation.zip`, including original `stage_vii.py`, `continuation.py`, Chapters 12–13 and recorded states. These files were reopened and reused without altering the inherited Hamiltonian, gain or intercell law. New code is in `next_algebra.py`. This is additive research; no upstream files, numbered proofs or Lean files changed. All units dimensionless.

## Reproduction

```sh
pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python generate_next.py --dense
OPENBLAS_NUM_THREADS=1 python -m pytest -q
```

Without `--dense`, generation reads the two saved 41-cell eigenspectra. The dense option recomputes them. `next-generation.log` records actual generation. The complete suite log is `next-verification.log`.

## New test coverage

| Test | Independent check |
|---|---|
| general collective Gram and embedding | Native RHS and generic rank-three integration; energy and Gram |
| energy landscape and derivative | Original energy and central differences across N,g |
| collective energy extremum and full counterexample | Constrained stiffness and explicit higher-energy full-space perturbation |
| fold scaling and energy difference | Root solves, energy difference and soft eigenvalue vs asymptotic coefficients under refinement |
| second-neighbour screened symbol | Full H66 Schur determinant and small-momentum limit |
| effective scalar source and dipole (2) | Padded source, bulk elimination, monopole, circular dipole, Fourier derivative |
| disjoint port weighted exterior bound (2) | Sparse singular value of conjugation difference and tail bound |
| equal norm saved states (2) | Recompute gains and full residual; compare at equal total norm |
| fixed norm weak coupling (2) | Independent finite differences of κ, fixed-gain and fixed-norm stationary solves |

13 new cases (9 functions). The earlier 52 cases were rerun. Dense eigenspectra were separately calculated using SciPy's full dense eigenvalue routine, not inferred from the small-patch spectra. Counts are computational cases, not independent physical proofs.

## Corrections and limitations

An initial fixed-norm search jumped too far from the stored root and the eigensolver lost branch overlap. The search was repeated with steps ≤0.015, then checked using the unprojected stationary residual. The first exterior weight estimate used the degree-four row-sum bound; exploiting disjoint active port coordinates gave a stronger exact operator-norm bound, checked against the actual sparse matrix. The fold coefficients use numerical second derivatives, and claims are asymptotic. The equal-norm solves use 41 cells; the coherent-source and frozen-tail computations use the previously converged 147-cell states at fixed root gain. Full 41-cell spectra likewise refer to fixed-root-gain states. Finite-domain padding errors are reported. No physical charge, infinite nonlinear existence, physical clock, or large-lattice nonlinear stability is claimed. No calibrated interpretation of the earlier geometric plates is needed for these results.
