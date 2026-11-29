# Consolidated verification register

The extended atlas, the complete energy/spatial continuation (including the earlier nonlinear stability and transit studies), and the twelve-direction settlement archive were reopened and integrated into this single atlas. Chapters 10 and 11 contain the complete algebraic derivations from those study chapters; Chapter 07 links the twelve-direction geometry directly to the settlement equation. The original studies, data, SVGs and execution records remain available under `studies/`.

## Fresh execution

Run `python verify_all.py` from the atlas root. Each suite runs separately because the inherited standalone modules have overlapping names.

| Suite | Fresh result | Execution record |
|---|---:|---|
| Geometry atlas and original flywheel/interface extension | 30 passed | [log](consolidated-atlas.log) |
| Collective flywheel and radial recruitment continuations | 65 passed | [log](consolidated-collective.log) |
| Twelve-direction settlement | 17 passed | [log](consolidated-settlement.log) |

All 112 executed cases passed. Twelve interface cases are repeated between the atlas and collective suites; these counts are not independent physical results. The 224 inherited compact-mode constructions are checked within the atlas suite. Previous numerical data and separately generated eigenspectra are preserved; the full data-generation programs and upstream Lean proofs were not rerun during this consolidation.

## Scope and provenance

The original numerical implementations were preserved except for internal module/file names and the low-acceleration test name; imports were updated accordingly. Earlier logs remain historical records. The consolidated documents retain the original mathematical premises, exceptions, numerical uncertainties and conditional conclusions.

- [Atlas verification](VERIFICATION.md)
- [Collective study verification](studies/collective-flywheel-and-recruitment/VERIFICATION.md)
- [Nonlinear continuation verification](studies/collective-flywheel-and-recruitment/CONTINUATION_VERIFICATION.md)
- [Energy and spatial verification](studies/collective-flywheel-and-recruitment/NEXT_VERIFICATION.md)
- [Twelve-direction settlement verification](studies/twelve-direction-settlement/VERIFICATION.md)
- [Model dictionary](MODEL_DICTIONARY.md)

The nonlinear gravitational equation follows from Proof 27's imported energy and the tetrahedral/FCC geometry. Its constitutive factor, source normalization and physical interpretation are not derived from the native Hamiltonian. No direct observation of TetB is implied. No upstream repository files were modified.
