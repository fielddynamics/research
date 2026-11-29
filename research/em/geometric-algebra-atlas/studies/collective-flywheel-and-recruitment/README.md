# Eightfold flywheel and radial recruitment — collective algebra studies

Two standalone additions to the Geometric Algebra Atlas. These studies start from the existing four paired faces and the native collective models, not from a proposed physical interpretation of the geometric designs.

| Study | Focus |
|---|---|
| [10 — Eightfold collective flywheel](10-eightfold-collective-flywheel.md) | Elliptic orientation, joint Walsh reconstruction, exact temporal read, doubly-dark preparation, sharp read capacity |
| [11 — Radial vortex recruitment](11-radial-vortex-recruitment.md) | Rank-two native transit, spectral response, multi-shell expansion, coherent path counting, self-consistent nonlinear reversal |

## Reproduce

```bash
pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python -m pytest -q
OPENBLAS_NUM_THREADS=1 python generate_findings.py
```

[Verification and source register](VERIFICATION.md). The package includes all needed Python helpers; diagrams and numerical data are local. Existing upstream files remain unchanged.

## Continuation: two focused tasks

| Task | Research advancement |
|---|---|
| [12 — Full-state flywheel stability and branch selection](12-eightfold-flywheel-stability-and-branch-selection.md) | Full 66-real-coordinate linearization, exact turning-point criterion, equal-norm stationary branches |
| [13 — Self-consistent nonlinear radial recruitment](13-radial-recruitment-self-consistent-lattice.md) | Conservative all-cell candidate, exact unloaded band edge and scalar transmission law, nonlinear stationary continuation and boundary elimination |

Reproduce the expanded test suite with the same pytest command above (52 cases). Run `OPENBLAS_NUM_THREADS=1 python generate_continuation.py` to regenerate the new results and figures. See [continuation verification](CONTINUATION_VERIFICATION.md) for assumptions, numerical corrections, source provenance and test scope. The earlier chapters are retained unmodified.

## Further algebraic continuation

| Task | Research advancement |
|---|---|
| [14 — Energy and orientation invariants](14-eightfold-flywheel-energy-and-orientation-invariants.md) | Full collective Gram invariant; constrained energy landscape; saddle obstruction and fold scaling |
| [15 — Fixed inventory and screened exterior](15-radial-recruitment-fixed-inventory-and-screened-exterior.md) | Fixed-norm compensation, exact second-neighbour equation, coherent source multipoles, weighted tail estimate and 41-cell spectra |

[New verification register](NEXT_VERIFICATION.md). Run `OPENBLAS_NUM_THREADS=1 python generate_next.py --dense` to reproduce the two additional diagrams and numerical results.
