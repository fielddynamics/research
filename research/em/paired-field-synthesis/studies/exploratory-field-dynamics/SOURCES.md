# Source register and experiment lineage

Repository reviewed: [fielddynamics/research](https://github.com/fielddynamics/research), main on 28 November 2026 (head observed `e3f8905efa3733fcb01ed152b5779968021da318`). Earlier 223-case library retrieved from the previous ZIP, not regenerated from GitHub.

| Source | Used for | Scope |
|---|---|---|
| [Stage IX native cell](https://github.com/fielddynamics/research/blob/e3f8905efa3733fcb01ed152b5779968021da318/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py), blob `0d15dd19719ea440d5d77f6cfde36444fa65b177` | E01–E20, E31–E50: H36, Origin, port embeddings and Bloch links | Existing linear graph; no new vertex |
| [Stage VII core model](https://github.com/fielddynamics/research/blob/e3f8905efa3733fcb01ed152b5779968021da318/research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/core_model.py), blob `41ab7304e6ae46f1e621d8867b001e096e0a6719` | E21–E30: weighted graph, gain, energy, stationary branch and current | Separate nonlinear model; transcribed in `stage_vii.py` |
| [Energy registration](https://github.com/fielddynamics/research/tree/main/research/distributed-vortex-recruitment/research/energy-registration) | E09, E31–E40: observation, bond-energy split and pair ledger | 64 pair entries, not geometric subchildren |
| [Three-sweep research](https://github.com/fielddynamics/research/tree/main/research/3%20sweep%20understanding) | E14, E31–E40: Walsh and multiresolution vocabulary | Passive analyses; no assumed sweep sequence |
| [Diamond tetrad lattice](https://github.com/fielddynamics/research/tree/main/research/diamond-tetrad-lattice) | E41–E50: spatial dispersion | Finite momentum scans; no physical lattice spacing |
| [Proof 26](https://github.com/fielddynamics/research/tree/main/proofs/recursive-field-closure-response) | Motivation for operator and ledger exploration | Not edited; no claim observed ranks select its invariant contrast sector |
| [Proof 27](https://github.com/fielddynamics/research/tree/main/proofs/collective-tetrad-settlement) | Motivation for collective response | Not imposed; no new rate law or clock |

`laboratory.py` contains analysis and finite-patch assembly utilities only. Local `conftest.py` records results; the parent fixture is unchanged. Some experiments revisit established structure under new observational framing; they are not all independent discoveries.
