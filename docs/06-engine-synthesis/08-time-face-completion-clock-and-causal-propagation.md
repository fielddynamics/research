# TIME-face completion, clock and causal propagation

*GFD engine synthesis · Research note 08 · Historical DFP + current GFD*

![TIME-face completion, clock and causal propagation](../diagrams/engine-synthesis/08-time-face-completion.svg)

## Exact timing control

In a tetrahedron with four vertices, each face excludes one vertex. On the third distinct vertex read, exactly the face omitting the fourth vertex completes. The fourth distinct read completes the remaining three faces simultaneously. This holds regardless of repeated visits and of the ordering of the two chambers. For any designated TIME face, strict completion after all three spatial faces is impossible. If the order of the four first visits is uniformly distributed, the TIME face ties for last with probability $3/4$ and is first with probability $1/4$. This exactly explains the historical weak 3+1 expectation under the null; it is not itself evidence of a physical throat delay.

The original timing tests track face accumulation and use step counts for completion. A common read timestamp indicates simultaneous registration in the algorithm; it does not establish instantaneous physical communication. A digit step, orbit, face completion and macro-cycle are separate events. Some historical tests compare an assigned Compton-period step to a light-crossing scale; the assumed length and frequency cannot independently determine a physical clock. A macro-cycle may contain many steps, so calibration must say which event takes which duration.

## From registration to lapse

The modern GFD interpretation links the coupled TIME faces to the Field Origin and possible lapse response. A suitable physical model must define a causal propagating degree of freedom and its clock observable, establish a dispersion relation and bound front velocity, then derive time dilation with a consistent metric. Algebraic complement $7-v$ is local address reconstruction, not a channel carrying independent messages. In a discrete propagation network with finite bond delay, causality can be checked using maximum graph reach per step; continuous hopping generally develops small immediate tails and needs a separate relativistic interpretation.

**Next:** compare π first-visit orders with all 24 permutations and shuffled traces, using ties explicitly. Separate shared reference phase, local clock phase and physical signal speed. A throat-controlled phase hypothesis should predict a measurable shift under a controlled TetB inventory change rather than rely on the combinatorial 75% benchmark.

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| The clock is one of the four derived ports: a field object's temporal channel is its lapse. | [sst mountain scale](../../proofs/sst-mountain-scale/) |
| With $y=c^4a_\mu a^\mu/a_0^2$ from the time leg's acceleration, $\Phi$ is exactly the static lapse ($c^2a_i=\partial_i\Phi$), and the SST is Blanchet–Marsat preferred-foliation gravity. This is the consistent metric in which a time-dilation prediction must be stated. | [sst covariant time leg](../../proofs/sst-covariant-time-leg/) |
| The preferred foliation is stable at every acceleration for $x/(1+x)$, and around a point mass a khronon mode oscillates at $\omega^2=[2/(2-\mu)]\Omega^2$. | [sst khronon preferred frame](../../proofs/sst-khronon-preferred-frame/) |

## Historical test traceability

The following 7 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_time_face_completion.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/field_closure/hourglass_partition/test_time_face_completion.py): `TimeFaceCompleteLater`, `TimeFaceRareVisitation`, `NeckVsBulbCompletionOrder`.
- [test_time_face_simultaneity.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/timing/test_time_face_simultaneity.py): `TimeFaceSimultaneity`.
- [test_face_reads_accumulate.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/timing/test_face_reads_accumulate.py): `FaceReadsAccumulate`.
- [test_macro_cycle_completion_time.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/timing/test_macro_cycle_completion_time.py): `MacroCycleCompletionTime`.
- [test_step_duration_vs_light_crossing.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/timing/test_step_duration_vs_light_crossing.py): `StepDurationVsLightCrossing`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
