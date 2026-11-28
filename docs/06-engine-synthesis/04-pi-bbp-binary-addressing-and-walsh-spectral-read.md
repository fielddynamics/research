# Pi, BBP, binary addressing and Walsh spectral read

*GFD engine synthesis · Research note 04 · Historical DFP + current GFD*

![Pi, BBP, binary addressing and Walsh spectral read](../diagrams/engine-synthesis/04-addressing-and-walsh.svg)

## Distinguish the operations

The historical traversal reads octal digits of π, starting with integer part 3, and adds them modulo eight. Each digit is representable in three bits. Chamber membership, face membership and the complementary address are deterministic functions of the vertex. If $V$ is the explicit address, $H(V,7-V)=H(V)$; the pair does not carry six independent Shannon bits. The entire digit sequence cannot generally be reconstructed from its final cumulative sum alone. A full sequence of successive modular differences can recover each digit in 0–7.

The BBP identity is an exact series:

$$\pi=\sum_{n\ge0}\frac1{16^n}\left(\frac4{8n+1}-\frac2{8n+4}-\frac1{8n+5}-\frac1{8n+6}\right).$$

Four terms, coefficient sum zero and powers of 16 are structural identities. The original engine's proposed intake/compression/power/exhaust analogy is an interpretation. It is not a physical timing or force law.

The transition matrix tests form empirical row-stochastic $P_{ij}$ from adjacent vertices, check distributions, self-transitions, coverage and detailed balance. They are finite data diagnostics; row normalization is not a proof of a memoryless stochastic process or physical reversibility. Compare an IID uniform increment control, digit shuffles and other deterministic sequences. Analyze $W_8 P W_8^T$ in a normalized Walsh basis. The octal cyclic shift uses addition in $\mathbb Z_8$, while the Walsh characters belong to $(\mathbb Z_2)^3$. Carries obstruct naive diagonalization by Walsh; XOR complement is a different operation again.

## Three sweep bridge

The modern BBP notes report first full directed-pair coverage at 332 transitions (333 digits including the integer part), distinct from a historical macro-cycle's eight-vertex coverage. Full pair coverage does not imply equal visitation counts. The newer research should compare raw weights, deduplicated registration and balanced schedules. A compensated BBP read or a Walsh tensor product may reproduce an algebraic target without deriving its native physical generation. The decisive test is a local generator and measurable input-output map, with randomized and phase-scrambled controls.

**Next:** record the sequence of operators, not merely visited labels, and compare the realized transform with $h_4^{\otimes3}$ on a full basis. Quantify phase error and test whether the ordering is forced. [Modern π bridge](../../research/unified-closure-action/pi_sweep_extension/PI_SWEEP_GRAVITY_BRIDGE.md).

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| The coupling polynomial's states are $\Phi_6,\Phi_4,\Phi_3$ at $K$. BBP's denominator is the Field Origin column $\Phi_2,\Phi_4,\Phi_8$, and TIME silence and closure select the BBP formula through its last factor. The BBP link is therefore an exact cyclotomic identity, not only a numerical analogy. | [bbp coupling polynomial ladder](../../proofs/bbp-coupling-polynomial-ladder/) |
| The Walsh–Hadamard read factors exactly through a null rotation: null rotation, boost $\ln2$ with a $\pi$ twist, reverse null rotation. | [g null rotation](../../proofs/g-null-rotation/) |
| The three-sweep factorization of the 64-address read is a theorem (Lean); comparing the realized transform with $h_4^{\otimes3}$ is now a comparison against a proved target. | [recursive field closure response](../../proofs/recursive-field-closure-response/) |

## Historical test traceability

The following 21 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_dual_channel_field_origin.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/test_dual_channel_field_origin.py): `DualChannelFieldOriginDynamics`.
- [test_bbp_engine.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/field_closure/traversal_algorithm/test_bbp_engine.py): `BBPComputesPi`, `BBPCoefficientsClosure`, `BBPFourPositions`, `BBPBase16Structure`, `BBPDenominatorSpacing`, `BBPFiringOrder`, `BBPIntakeStroke`, `BBPCompressStroke`, `BBPPowerStroke`, `BBPExhaustStroke`, `BBPLargestAtBlocked`.
- [test_transition_matrix.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/field_closure/statistical_dynamics/test_transition_matrix.py): `TransitionMatrixStochastic`, `StationaryDistributionUniform`, `DetailedBalanceAnalysis`, `DominantEigenvalueUnity`, `SelfTransitionRate`, `AllTransitionsPossible`, `CrossChamberTransitions`.
- [test_bit_propagation.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/information/test_bit_propagation.py): `InputIs3BitsPerStep`, `DerivedInfoCostsZeroBits`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
