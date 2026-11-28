# Bound/unbound states, hydrogen and TetB inventory

*GFD engine synthesis · Research note 09 · Historical DFP + current GFD*

![Bound/unbound states, hydrogen and TetB inventory](../diagrams/engine-synthesis/09-bound-unbound-inventory.svg)

## Historical hypothesis

The original binding modules describe an unbound field with empty TetB and inward compression, then a bound state with retained inventory and an outward response. Hydrogen is proposed as one activated field with an electron vortex; closure in one TetB is distinguished from collecting separate partial closures. The historical tests often set the compression sign or occupancy label before checking it. This captures the intended model but is not a computed capture mechanism, binding energy or proof of nuclear stability.

A packing count is not sufficient to establish a stable physical state: $k=4$ describes a regular three-dimensional simplex, whereas the dynamics depend on energy, boundary conditions, interactions and permitted transitions. Retained inventory should be a separately defined conserved or exchanged variable $N_B$, not automatically equal to the optical norm of H36. A gate/retention hypothesis can be represented by an energy functional $E(N_B,q)$ with a throat coordinate $q$. Stationary states satisfy $\partial_qE=0$; stable states require an appropriate positive second variation. A capture barrier must emerge from the chosen energy landscape and obey detailed energy accounting.

## Connection to current closure research

The proposed unbound constitutive relation is $x(1-\mu)=\mu$. The bound relation is $x(1-\mu)^2=\mu$. Defining $r=\mu/(1-\mu)$ gives $x=r$ and $x=r+r^2$. Their interpolation follows from a candidate generator $C_b(r)=r^2/2+br^3/3$ with discrete $b=0,1$; this is a conditional variational representation, not a microscopic derivation of the feedback choice. The drainless regime is distinct. A microscopic model must explain why occupancy changes the relevant response sector and how the exterior read remains causal.

**Next:** start with $N_B=0,1$, fixed geometry and a specified energy transfer. Compute equilibrium, susceptibility, charge-compatible exterior response and barrier height. Test whether the same interaction produces the expected inward/outward sign, radial falloff and clock change. Do not assume that the proton/electron are physically the proposed field/vortex merely because the count matches hydrogen.

## Historical test traceability

The following 6 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_bidirectional_compression.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/binding/test_bidirectional_compression.py): `BareFieldTorsionDirection`, `BoundFieldCompressionShift`, `HydrogenAsActivatedField`.
- [test_closure_geometry.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/binding/test_closure_geometry.py): `SingleTetBClosure`, `KValueGeometryMapping`.
- [test_compression_blocking.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/binding/test_compression_blocking.py): `CompressionDirectionBarrier`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
