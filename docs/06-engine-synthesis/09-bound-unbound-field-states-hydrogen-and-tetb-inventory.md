# Bound/unbound states, hydrogen and TetB inventory

*GFD engine synthesis · Research note 09 · Historical DFP + current GFD*

![Bound/unbound states, hydrogen and TetB inventory](../diagrams/engine-synthesis/09-bound-unbound-inventory.svg)

## Historical hypothesis

The original binding modules describe an unbound field with empty TetB and inward compression, then a bound state with retained inventory and an outward response. Hydrogen is proposed as one activated field with an electron vortex; closure in one TetB is distinguished from collecting separate partial closures. The historical tests often set the compression sign or occupancy label before checking it. This captures the intended model but is not a computed capture mechanism, binding energy or proof of nuclear stability.

A packing count is not sufficient to establish a stable physical state: $k=4$ describes a regular three-dimensional simplex, whereas the dynamics depend on energy, boundary conditions, interactions and permitted transitions. Retained inventory should be a separately defined conserved or exchanged variable $N_B$, not automatically equal to the optical norm of H36. A gate/retention hypothesis can be represented by an energy functional $E(N_B,q)$ with a throat coordinate $q$. Stationary states satisfy $\partial_qE=0$; stable states require an appropriate positive second variation. A capture barrier must emerge from the chosen energy landscape and obey detailed energy accounting.

## Connection to current closure research

The one-directional law $x(1-\mu)=\mu$, that is $\mu=x/(x+1)$ [T+L], governs a galaxy's exterior field: matter sources the field and the field does not source itself. It is not the law of an unbound state; a galaxy is never unbound, since its TetB is occupied through its drain (`llms.txt`, Rule 10). The bound law $x(1-\mu)^2=\mu$ belongs to nuclei (Paper XIII), the self-consistent form in which each partner is both source and response. Defining $r=\mu/(1-\mu)$ gives $x=r$ and $x=r+r^2$. Their interpolation follows from a candidate generator $C_b(r)=r^2/2+br^3/3$ with discrete $b=0,1$; this is a conditional variational representation, not a microscopic derivation of the feedback choice. The drainless regime is distinct. A microscopic model must explain why occupancy changes the relevant response sector and how the exterior read remains causal.

**Next:** start with $N_B=0,1$, fixed geometry and a specified energy transfer. Compute equilibrium, susceptibility, charge-compatible exterior response and barrier height. Test whether the same interaction produces the expected inward/outward sign, radial falloff and clock change. Do not assume that the proton/electron are physically the proposed field/vortex merely because the count matches hydrogen.

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| The bound law $x(1-\mu)^2=\mu$ is proved **not** exchange-symmetric. It gives $\mu(1)=1/\varphi^2$, 11.8% from the one-directional law's $\tfrac12$, which makes the two sectors observationally distinct. | [constitutive law tug of war](../../proofs/constitutive-law-tug-of-war/) |
| Drainless fields are pure TetA with the bare $G$, with four equivalent no-drain conditions. The drain belongs to a field, not a body, and every field object closes either way. | [net field rule](../../proofs/net-field-rule/) |
| The energy of the one-directional law is unique, $C^2$ and strictly convex, so its stationary states are unique for given boundary data. This is the field-level counterpart of the positive second variation requested above for the one-directional branch. | [aqual energy functional](../../proofs/aqual-energy-functional/) |

## Historical test traceability

The following 6 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_bidirectional_compression.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/binding/test_bidirectional_compression.py): `BareFieldTorsionDirection`, `BoundFieldCompressionShift`, `HydrogenAsActivatedField`.
- [test_closure_geometry.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/binding/test_closure_geometry.py): `SingleTetBClosure`, `KValueGeometryMapping`.
- [test_compression_blocking.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/engine_core/engine_dynamics/binding/test_compression_blocking.py): `CompressionDirectionBarrier`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
