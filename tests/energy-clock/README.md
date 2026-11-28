# Energy, clock and gravitational normalization

**Research question.** What does the energy-to-clock candidate still need before it can select a gravitational source or attenuation?

**Sources:** [primary](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/README.md) · [companion](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/recursive-field-closure-response/README.md). See [source and scope register](../CRITICAL_SOURCES.md).

All quantities are dimensionless unless explicitly indicated. Tests are independently named and unparameterized; loops test a single analytical property, not extra case counts. A counterexample passing means the stated alternative fails, not that GFD is physically validated.

Run: `python -m pytest tests/energy-clock/ -v` from the repository root.

## Individual experiments

### C41 · Uniform lapse scales nonlinear energy not just argument

[Python implementation](test_energy_clock.py#L9) · `test_uniform_lapse_scales_nonlinear_energy_not_just_argument`

**Type:** Independent derivative benchmark.

**Purpose and method.** Compare finite-difference common lapse derivatives of N(E0+F(u)) and N E0+F(Nu). The naive nonlinear scaling has an extra positive work term. u=.7, E0=1.2; normalized benchmark of prior recursive causal work.

**Acceptance.** Naive common-lapse work differs by 2[ln(1+u)−u/(1+u)] >.2.

**Interpretation.** Uniform lapse must scale the whole nonlinear energy if it represents common time rescaling.

### C42 · Energy ownership gauge preserves total not local sources

[Python implementation](test_energy_clock.py#L37) · `test_energy_ownership_gauge_preserves_total_not_local_sources`

**Type:** Native ownership counterexample.

**Purpose and method.** Allocate a native link's Hermitian interaction entirely to one cell versus split equally. Total energy operator is identical; local source expectations differ on a coherent port state. A physical local lapse coupling must select ownership.

**Acceptance.** Total energy unchanged; local expectation differs >.2.

**Interpretation.** A microscopic local source law must select how shared energy is assigned.

### C43 · Mixed lapse derivatives detect shared link energy

[Python implementation](test_energy_clock.py#L63) · `test_mixed_lapse_derivatives_detect_shared_link_energy`

**Type:** Candidate lapse derivative.

**Purpose and method.** For candidate H(N)=DHD, mixed derivative of one link term sqrt(N_A N_B) is one quarter of its original energy at N=1. Independent finite differences show local clock responses are coupled.

**Acceptance.** Mixed finite difference matches one quarter link energy to 1e-6 relative.

**Interpretation.** Local clock derivatives can be coupled under DHD; physical lapse not derived.

### C44 · Clock capacity endpoints do not select interpolation

[Python implementation](test_energy_clock.py#L89) · `test_clock_capacity_endpoints_do_not_select_interpolation`

**Type:** Clock countermodel.

**Purpose and method.** Construct two positive clock factors with the same N(0)=1, N(1)=0 and weak-load slope. At interior load they differ; endpoint matching is not a derivation of lapse.

**Acceptance.** Same endpoints and weak slope; interior difference >.05.

**Interpretation.** Endpoint constraints alone do not determine clock interpolation.

### C45 · Reciprocal clock slowing cannot create one way transfer

[Python implementation](test_energy_clock.py#L112) · `test_reciprocal_clock_slowing_cannot_create_one_way_transfer`

**Type:** Reciprocity countermodel.

**Purpose and method.** A real symmetric lapse-dressed two-site hopping matrix with unequal positive lapses has reciprocal transition probabilities. Even strong clock asymmetry is not a one-way causal horizon.

**Acceptance.** Unequal lapse transition probabilities identical and nonzero.

**Interpretation.** Reciprocal slowing does not create one-way causal transfer.

### C46 · Unitary closed read cannot create alpha attenuation

[Python implementation](test_energy_clock.py#L135) · `test_unitary_closed_read_cannot_create_alpha_attenuation`

**Type:** Unitary obstruction.

**Purpose and method.** The determinant magnitude of a 21-mode unitary evolution is one, not α^(21/2). Compute nontrivial random Hermitian generator evolution; attenuation requires projection, open subsystem, or other physical mechanism.

**Acceptance.** Nontrivial unitary has determinant modulus 1 to 1e-12.

**Interpretation.** Closed reversible evolution cannot generate amplitude attenuation without subsystem selection.

### C47 · Unitary dilation accounts for missing attenuated norm

[Python implementation](test_energy_clock.py#L161) · `test_unitary_dilation_accounts_for_missing_attenuated_norm`

**Type:** Constructive toy dilation.

**Purpose and method.** Embed illustrative gain sqrt(α) into a two-mode unitary rotation. Signal power α, complementary power 1−α and total conserved. Gain alone does not identify a native sink or fix α.

**Acceptance.** Signal/complement powers α and 1−α, norm preserved.

**Interpretation.** A possible missing-channel accounting construction, not a derivation of α.

### C48 · Collective determinant not equal work derivative

[Python implementation](test_energy_clock.py#L187) · `test_collective_determinant_not_equal_work_derivative`

**Type:** Work observable discriminator.

**Purpose and method.** For quadratic energy with 21 equal gains, derivative under common amplitude scaling is additive, while determinant is multiplicative. Explicit finite difference checks the physical work observable differs from α^21 even when determinant arithmetic is exact.

**Acceptance.** Finite-difference work equals 21α; ratio to determinant exceeds 1e40.

**Interpretation.** The physical response must select the determinant rather than ordinary quadratic work.

### C49 · Eliminating auxiliary mode produces frequency dependent response

[Python implementation](test_energy_clock.py#L214) · `test_eliminating_auxiliary_mode_produces_frequency_dependent_response`

**Type:** Dynamic operator reduction.

**Purpose and method.** A stable two-coordinate coupled oscillator is driven at several frequencies. Direct linear solve matches dynamic Schur complement, while static elimination misses finite-frequency susceptibility. No native clock mapping assumed.

**Acceptance.** Direct frequency solves agree with dynamic Schur complement; static differs >.5.

**Interpretation.** Static elimination may fail to represent time-dependent response.

### C50 · Positive static stiffness does not fix propagation speed

[Python implementation](test_energy_clock.py#L238) · `test_positive_static_stiffness_does_not_fix_propagation_speed`

**Type:** Kinetic countermodel.

**Purpose and method.** Two oscillator chains have identical positive stiffness but inertial matrices M=I and 4I. Step response from the same rest state has identical equilibrium yet time-rescaled trajectories. Independently integrate both ODEs to show that a static constitutive law cannot determine kinetic calibration or speed.

**Acceptance.** ODE trajectories match under factor-two time rescaling, but differ >.2 at same time.

**Interpretation.** Static stiffness alone does not calibrate dynamics or causal speed.
