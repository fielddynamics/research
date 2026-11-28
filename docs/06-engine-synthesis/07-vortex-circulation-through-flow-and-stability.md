# Vortex circulation, through-flow and stability

*GFD engine synthesis · Research note 07 · Historical DFP + current GFD*

![Vortex circulation, through-flow and stability](../diagrams/engine-synthesis/07-vortex-observables.svg)

## Separate the observables

The original fluid and stability modules are valuable because they attempt actual simulations rather than only numerical correspondences. They implement discrete exterior calculus, conductance, diffusion, perturbations, phase/coherence measures and vorticity continuity. However, the conductance explicitly uses $\min(s,k)/k$ with an oversampling penalty beyond $k$, and the continuity factor peaks at $s=k$. The dissipative stability simulation likewise multiplies geometry by coverage and assumed random-phase overlap loss. A preference for four channels is therefore partly built into the model, not independently selected. Preserve these as comparison models, then rerun with unpenalized alternatives.

The coupled-rotation module applies the same rotation matrix to both chambers; this verifies preservation under a chosen rigid rotation, not that relative rotations are dynamically forbidden. Several compression/spin comparisons assign unchanged spin and opposite compression signs. Preserve their conceptual distinction but treat the physical claim as a hypothesis. In a vortex, circulation, angular momentum and through-flow are different quantities: $\Gamma=\oint\mathbf v\cdot d\ell$, $\mathbf L=\int\mathbf r\times\rho\mathbf v\,dV$, and $Q=\int\mathbf v\cdot n\,dA$. Radial forces may produce zero torque even with four channels.

The winding probes project a vertex trace about an axis. A projected phase winding depends on the axis, path and closure; it is not a topological invariant of arbitrary three-dimensional open paths. Compare actual closed H36 ring currents and a zero-circulation control. For a complex polar triplet $b$, the modern axial read $-i\bar b\times b$ is distinct from the phase-neutral polar read $2\operatorname{Re}(a^* b)$. An axial circulating state can have zero polar gravity read.

## Next research

Build an energy and norm ledger across all eight rings and the central degrees of freedom. Vary initial phases, coupling kernels, resolution, perturbation amplitude, time step and seed. Distinguish Lyapunov stability of a conservative system from convergence of a dissipative system. Derive torque from the generator rather than from a face ratio. If spin-1/2 is a target, test the rotational representation (including 2π/4π behaviour), not merely the arithmetic $2/8\times2=1/2$.

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| For every tetrahedrally symmetric Hamiltonian on the stated graphs there are exactly three vortices and three antivortices about each axis, stationary states with exact current $I=(E-\Delta_f-2h)\lvert \rho\rvert ^2$ through the Field Origin. This supplies the closed ring currents and zero-circulation control requested above. | [vortices of the stellated octahedron](../../proofs/vortices-of-the-stellated-octahedron/) |
| The 2π/4π test requested above has a proved answer in the closed frame: uniform transport round every Hamiltonian cycle of the cube is the identity on vectors and exactly $-1$ on spinors. With TetB steps transposed, the closure is chiral with exact angles. | [chiral holonomy closed frame](../../proofs/chiral-holonomy-closed-frame/) |
| Proofs 24 and 25 reconstruct the flywheel current and the core incidence from five realizations of one tetrahedral Gram matrix. | [tetrad flywheel convergence](../../proofs/tetrad-flywheel-convergence/) |

## Historical test traceability

The following 16 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_triad_fluid_dynamics.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/stability/test_triad_fluid_dynamics.py): `DECStructureTest`, `ChannelConductanceTest`, `VortexContinuityTest`, `CoherenceRateComparisonTest`, `ComprehensiveComparisonTest`.
- [test_triad_stability_rigorous.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/stability/test_triad_stability_rigorous.py): `GeometryEncodingTest`, `CouplingDerivationTest`, `CoherenceEmergenceTest`, `IncompleteTriadsWeakerCoherenceTest`, `StabilityComparisonRigorous`.
- [test_coupled_rotation.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/spin/test_coupled_rotation.py): `RotationCoupling`, `CompressionIndependentOfSpin`, `BindingChangesCompressionNotSpin`.
- [test_winding_number.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/field_probing/topology_geometry/test_winding_number.py): `WindingNumberProbe`, `WindingDistributionProbe`.
- [test_angular_momentum_transfer.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/test_angular_momentum_transfer.py): `AngularMomentumTimeFacePartition`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
