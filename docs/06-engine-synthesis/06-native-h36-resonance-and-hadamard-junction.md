# Native H36 resonance and the Hadamard junction

*GFD engine synthesis · Research note 06 · Historical DFP + current GFD*

![Native H36 resonance and the Hadamard junction](../diagrams/engine-synthesis/06-common-directional-resonance.svg)

## Historical evidence and modern dynamical candidate

The historical coupled-integration tests use chamber counts, transition fractions, normal-mode analogies and mutual information. Complementary counts anticorrelate automatically when their total is fixed. A normalized partition sums to one by construction. Those metrics are helpful diagnostics but do not prove physical coupling or angular momentum conservation. FFT peaks in an address history are not automatically eigenfrequencies of a Hamiltonian. A bispectrum is a phase-coupling diagnostic only relative to suitable surrogate ensembles; a non-Gaussian linear signal can have nonzero bispectrum.

An ideal reciprocal equal-impedance junction has scattering matrix $S=J_4/2-I=2P-I$, where $P=J_4/4$. It is unitary, symmetric, and an involution. Its common mode is +1 and three directional modes are −1. A single incoming port gives four outgoing amplitudes of magnitude 1/2, with the reflected component negative. This is a conditional lossless junction, not yet a native derivation. With $D=\operatorname{diag}(-1,1,1,1)$ and the chosen Hadamard ordering, $h_4=-DSD$. A distinguished port phase is a basis relation; physical TIME-face modulation requires its own mechanism.

In the earlier four-port discovery suite, the reconstructed H36 and chosen central-mediated coupling yield $S_{native}=s_0(\omega)P+s_1(\omega)(I-P)$. Opposite phase $s_0=-s_1$ produces the ideal junction up to a common phase. The exact condition $1+g^4k_0(\omega)k_1(\omega)=0$ uses projected resolvents and dimensionless coupling $g$. At $g=1$, the earlier degree-12 numerator has eight real roots; the count changes with $g$. The eight resonances are not identified with the eight vortices. See the accompanying previous numerical record in [`tests/engine-synthesis/verification/`](../../tests/engine-synthesis/verification/) for the source of this result.

## The decisive experiment

A closed mesh should determine its own normal modes: $\det[I-\mathcal P(\omega,\mathbf k)S_{native}(\omega)]=0$, with a specified propagation operator. Search for self-consistent branches, test dispersion, phase stability and response to detuning. A static real-frequency scattering root is not proof of synchronization or autonomous oscillation. An exact lossless network preserves norm; attraction to a phase-locked state needs dissipation, coarse graining, or a justified dynamical selection rule.

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| A single coupling knot at the Field Origin settles at the strength-weighted mean of the two chambers, and removing it leaves their series combination. This is why a central junction gives a clean share $\mu=x/(1+x)$, and why direct edge links spoil it. | [constitutive law tug of war](../../proofs/constitutive-law-tug-of-war/) |
| The cube's Walsh matrix is exactly $H_2\otimes\hat H$, parity times frame, which is the basis relation behind $h_4=-DSD$. | [hadamard cube frame](../../proofs/hadamard-cube-frame/) |
| Proof 26 computes the exact fixed-geometry vortex susceptibility on the inherited flywheel branch: settlement changes the vortex state, not the geometry. | [recursive field closure response](../../proofs/recursive-field-closure-response/) |

## Historical test traceability

The following 9 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_coupled_integration.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/field_closure/resonance_coupling/test_coupled_integration.py): `CrossChamberCorrelation`, `TotalMerkabaConservation`, `CoupledOscillatorModes`, `MutualInformationCoupling`, `ResonanceFieldContinuity`.
- [test_mode_coupling.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/field_probing/stability_response/test_mode_coupling.py): `BispectrumProbe`, `PhaseSynchronizationProbe`.
- [test_resonance_modes.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/field_probing/stability_response/test_resonance_modes.py): `SpectralAnalysisProbe`, `OscillationModeProbe`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
