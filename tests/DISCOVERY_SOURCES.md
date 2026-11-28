# Discovery test source register

Repository snapshot used for source links: [`c7c1bce01c14`](https://github.com/fielddynamics/research/tree/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5). Source excerpts were inspected through the repository connector. The fixture was transcribed from the native Stage IX builder, not imported from an invented engine. Its pinned source blob is `0d15dd19719ea440d5d77f6cfde36444fa65b177`.

## Main inherited constructions

| Source | Use in the suite |
|---|---|
| [Native H36 builder](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py) | 36-coordinate cell, bond and port geometry; shared fixture |
| [Field Origin stationary model](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/latest/test_throat.py) | Inherited G, C, M, reference vector, nonlinear gain |
| [Orbital–throat bridge](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/README.md) | Port maps and metric projection |
| [Three-sweep model](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/3%20sweep%20understanding/sweep_engine.py) | Recursive finite Walsh reads; independent implementation for comparisons |
| [Proof 26](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/recursive-field-closure-response/README.md) | Conditional determinant normalization and finite read architecture |
| [Proof 27](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/collective-tetrad-settlement/PROOF.md) | Shared vacancy and effective energy |
| [Closure of closures](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/CLOSURE_OF_CLOSURES.md) | Hierarchical bookkeeping motivation |
| [Diamond tetrad lattice](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/diamond-tetrad-lattice/README.md) | Tetrahedral directions and continuum controls |

## Interpretation

- Inherited results are recomputed where needed to support the integration tests; they are not claimed as new discoveries.
- Parameter sweeps and explicit countermodels probe sensitivity, rather than add independent proofs for each parameter value.
- The six-site loop, XOR reset, additive tree moments, screened Green function and lapse-dressed Hamiltonian are explicitly scoped diagnostics; they are not a unified microscopic GFD theory.
- Native H36 linear tests do not prove nonlinear vortex stability, physical energy-to-clock coupling, the selection of π, or the origin of α and G.
- No observational data were fitted, no new physical parameters were inferred, and no historical or Lean suite was rerun.
- No exhaustive deduplication against all research scripts was attempted. Some checks are deliberate independent reproductions of prior work.
