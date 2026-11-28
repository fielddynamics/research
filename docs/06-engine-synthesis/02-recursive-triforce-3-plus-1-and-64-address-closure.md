# Recursive Triforce: the 3+1 architecture and 64-address read

*GFD engine synthesis · Research note 02 · Historical DFP + current GFD*

![Recursive Triforce: the 3+1 architecture and 64-address read](../diagrams/engine-synthesis/02-recursive-three-plus-one.svg)

## The architecture recovered from DFP

The historical engine divides each chamber into three designated spatial faces and one TIME face. Each triangular face is subdivided into three corner channels and one medial channel. A corner is registered when its vertex is explicitly visited; the central channel is registered after all three corner flags are set:

$$X=C_1 C_2 C_3,\qquad C_i\in\{0,1\}.$$

The operation is nonlinear in these binary flags, but it is only an accounting rule. It does not assert a nonlinear interaction among complex physical amplitudes. Each vertex touches three original faces. Eight faces contain 24 distinct corner records and eight central completion records, for 32 historical tetragram events per completed macro-cycle. These records need not represent 32 independently propagating modes.

The modern recursive Triforce work introduces paired addresses $(a,b,c)\in\{0,1,2,3\}^3$. A single chamber orientation has four faces, four primary children per face, and four secondary children per primary child: $4\cdot4\cdot4=64$. The complementary chamber is paired through the chosen correspondence; the historical 32 event count is **not** the 64-address count. The diagram is a proposed hierarchical extension, not a claim that the original traversal already executed 64 subreads.

## Spectral accounting

With a normalized positive weight vector $w$ and prefix-averaging projectors $P_0,P_1,P_2,P_3$, let $D_j=P_j-P_{j-1}$. Their full ranks are 3, 12 and 48. Restricting to the specified threefold-invariant subspace yields 1, 4 and 16 contrasts plus a common register. These are the grade ranks used in the modern closure action. Weighted prefix averaging is not identical to unweighted Walsh processing; the physical weights must be justified. Commuting projectors do not prescribe a temporal sweep order.

The original tetragram cross-checks track coverage, corner-before-centre ordering, per-face unique reads, gaps, burst events and closure certification. A good next test is to perturb a single corner flag and confirm which ancestor completion records change; then apply a continuous amplitude model and test gauge covariance. For complex $z_i$, the raw product $z_1z_2z_3$ has phase charge three, not one. A gauge-invariant completion observable or a charge-matched auxiliary state is required.

**Boundary:** the original medial subdivision is exact within its fixed equal-child construction; uniqueness over arbitrary partitions, actual physical phase synchronization and a native three-sweep generator remain separate questions. [Modern unified closure action](../../research/unified-closure-action/unification/UNIFIED_CLOSURE_ACTION.md).

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| The 64 paired addresses are realized exactly on the canonical (Flower) midpoint lattice to depth two, with tetrahedral symmetry on every level, a 40/24 pointing parity and an explicit $A_4$-equivariant graded map to the connection's slots. The hierarchy is therefore a constructed object, not only a proposed extension; whether physics uses this lattice is open. | [recursive triforce closure](../../proofs/recursive-triforce-closure/) |
| The complete reversible read of the 64 addresses is the Walsh–Hadamard transform, factored into three commuting four-way sweeps, with 21 order-three-invariant contrasts in grades 1, 4, 16. The sweep factorization is a theorem; a native physical generator for it is open. | [recursive field closure response](../../proofs/recursive-field-closure-response/) |
| A nonlinear completion cannot be applied face by face: identical independent face maps that preserve the zero-sum space must be linear. This is the formal reason the completion needs shared information. | [collective tetrad settlement](../../proofs/collective-tetrad-settlement/) |

## Historical test traceability

The following 17 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_face_coupling_ports.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/geometry/test_face_coupling_ports.py): `FaceCouplingPortStructure`.
- [test_triad_dynamics.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/field_closure/active_port_dynamics/test_triad_dynamics.py): `TriadActivationCount`, `TriadActivationOrder`, `FaceTriadCompletionSpread`, `TriadPhaseAlignment`.
- [test_tetragram_crosschecks.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_crosschecks/test_tetragram_crosschecks.py): `All32PerCycle`, `CornersBeforeCentrals`, `TetragramVertexBijection`, `FaceReadCountIntegrity`, `ReadProgressionProfile`, `InterReadGapDistribution`, `ReadEfficiency`, `TrigramPathDiversity`, `ThreePlusOneTetragram`, `CompletionBurstAnalysis`, `FullClosureCertification`, `CentralActivationSpacing`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
