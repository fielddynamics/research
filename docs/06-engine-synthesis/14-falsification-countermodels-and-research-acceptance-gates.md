# Falsification, countermodels and research acceptance gates

*GFD engine synthesis · Research note 14 · Historical DFP + current GFD*

![Falsification, countermodels and research acceptance gates](../diagrams/engine-synthesis/14-falsification-gates.svg)

## Preserve the original questions, improve the test design

The historical falsification module asks whether edge-only coupling, expanded vertex states or continuous interfaces could replace the Triforce. Its answers rely on proposed channel requirements and capacity restrictions. A continuous field can support arbitrarily many orthogonal modes, and six edge values can encode four independent linear combinations. Therefore the alternatives must be tested as explicit operators, not dismissed by counts. An equal-sized interface can have arbitrary phase mismatch. A fixed four-channel partition does not imply zero entropy production or torque. These are productive countermodels.

## Evidence ladder

[T] exact algebra/geometry: prove identity and scope. [D] conditional model result: state the Hamiltonian, functional, coupling, boundary data and measured observable. [E] physical hypothesis: identify a discriminating prediction. [O] empirical observation: cite independently measured data, uncertainty and units. A historic DFP `PASS` means its model values meet its comparison criteria. The original framework can mark unreferenced metrics as passing; the curated runner should report no-comparison cases separately. Do not equate a test count with evidential strength.

A high-value test changes one assumption while holding others fixed. For interface selection compare full overlap, central branch, arbitrary reciprocal rank-four matrices and detuning. For timing compare π with random/shuffled controls and exact permutation baselines. For vortex dynamics compare independent ring perturbations, conserved currents, convergence and disconnected controls. For constants audit measured inputs and fit freedom. For continuum physics check all modes, not only the target response.

## Development order

1. Pin and run the legacy suite; log failures, skipped cases and no-comparison metrics without modifying historical sources.
2. Produce a shared authoritative step/tetragram ledger and independent geometric data.
3. Build two-cell complex transport, then a connected mesh with local conservation.
4. Derive or falsify the proposed central completion and autonomous three-sweep generator.
5. Integrate boundary gluing, retained inventory and actual response operators. Test gravitational and electromagnetic normalization only after the operator is specified.

The objective is not to prove that every original idea is right. It is to turn the original engine into a research laboratory in which the strongest ideas survive independent tests and the unresolved mechanisms become precise mathematical questions.

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| Several gates on this ladder are now passed at grade [T] or [T+L]: the forced frame, the two bounded regions, the constitutive law within its class, the AQUAL energy, the net-field rule and the closure surface. The proof index lists each with its premises. | [proof index](../../proofs/README.md) |
| Proof 26 passes development step 4 at the level of the read: the three-sweep factorization is proved, and the autonomous physical generator is the remaining step. | [recursive field closure response](../../proofs/recursive-field-closure-response/) |

## Historical test traceability

The following 7 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_triad_falsification_attempts.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/stability/test_triad_falsification_attempts.py): `EdgeOnlyHypothesis`, `EdgeOnlyChannelMismatch`, `VertexStateExpansion`, `DimensionalSpanLimit`, `ContinuousFieldHypothesis`, `NyquistSamplingArgument`, `FalsificationSummary`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
