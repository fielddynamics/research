# Deterministic engine ledger and snapshot registration

*GFD engine synthesis · Research note 03 · Historical DFP + current GFD*

![Deterministic engine ledger and snapshot registration](../diagrams/engine-synthesis/03-authoritative-ledger.svg)

## One pass, one ledger

The original TraversalAnalyzer processes a fixed digit sequence once and records step, digit, cumulative sum, vertex, chamber, complement, orbit, face accumulation and closure events. TetragramAnalyzer reads that history at sub-face resolution. This is the strongest software architecture in the historical suite: independent research queries should not generate incompatible histories of the same deterministic run.

For digit $d_t$, define $C_t=C_{t-1}+d_t$, $v_t=C_t\bmod8$ and $o_t=\lfloor C_t/8\rfloor$. An orbit boundary is an arithmetic crossing, not a completed face or macro-cycle. For each face $f$, track $A_f(t)=A_f(t-1)\cup(\{v_t\}\cap f)$. Complete when $A_f=f$. Only explicit reads advance completion under the pinned definitions; the implicit complement gives address awareness. A macro-cycle ends when all eight face trackers complete and resets them. This is equivalent to seeing all eight distinct vertices at least once, because every vertex appears on some face.

Redundant touches affect timing but not the set of registered vertices. Consequently, the useful-read fraction, visit frequency and physical dwell weight must be reported separately. Finite coverage never forces equal dwell. Under independent uniform draws, the expected full eight-vertex collection time is $8H_8\approx21.742857$ draws. This is a new analytical control, not a measured π-specific mean. Compare the actual trace to matched random and shuffled digits rather than treating any coupon-collector statistic as evidence of a physical engine.

The historical cross-checks examine integrity, complement, per-orbit face targeting and coverage, redundant hits, completion ordering, macro-cycle lengths, origin crossings, autocorrelation and anomalies. A complete cycle is certified only within the defined ledger, not a demonstration of a synchronized physical snapshot of surrounding matter.

## Bridge to hierarchical settlement

An extension can use immutable records with child ID, epoch, boundary signature, owned charge and version. A parent aggregates disjoint owned sources exactly once, while retaining a boundary response functional where required. Reject stale or duplicate records and explicitly define common-time sampling. The current [snapshot accounting](../../FIELD_CLOSURE_AND_SNAPSHOT_ACCOUNTING.md) and [closure of closures](../../CLOSURE_OF_CLOSURES.md) notes motivate this design.

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| Completed blocks contribute nothing to the read's contrasts and everything to the common record, so a parent can hold a closed child as one pointer (inventory conservation). | [recursive field closure response](../../proofs/recursive-field-closure-response/) |
| A complete read registers the same record by any lossless traversal, while early per-face commits can be wrong. This is the formal version of the one-ledger rule above. | [collective tetrad settlement](../../proofs/collective-tetrad-settlement/) |
| Registration with a fixed registered state is exactly balayage, nested registrations telescope ($B_kB_j=B_k$), and ownership is single-valued even where closure spheres overlap. | [sst mountain scale](../../proofs/sst-mountain-scale/) |

## Historical test traceability

The following 26 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_parallel_face_traversal.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/field_closure/coupling_port_completion/test_parallel_face_traversal.py): `TetAFacesUseTetAVertices`, `TetBFacesUseTetBVertices`, `TimeFacesIdentified`, `ParallelTrackingWorks`, `BothTetrahedraMakeProgress`, `AllFacesCompleteEventually`, `CumulativeFaceCoverage`, `SpatialFaceCount`, `EachFaceHasThreeVertices`.
- [test_face_activation_flow.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/field_closure/active_port_dynamics/test_face_activation_flow.py): `FaceActivationUniformity`, `FaceCoactivationPattern`, `FaceTransitionFlow`, `TimeFaceActivationDelay`.
- [test_complementary_pair_completion_order.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_crosschecks/test_complementary_pair_completion_order.py): `ComplementaryPairCompletionOrder`.
- [test_engine_crosschecks.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_crosschecks/test_engine_crosschecks.py): `StepLedgerIntegrity`, `ComplementIntegrity`, `OrbitFaceTargeting`, `PerOrbitFaceCoverage`, `RedundantReadDistribution`, `TrigamCompletionOrder`, `MacroCycleConsistency`, `MacroCycleLengthDistribution`, `CycleToOrbitRatio`, `FieldOriginCrossingPattern`, `VertexAutocorrelation`, `FullAnomalyReport`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
