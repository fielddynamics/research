# Boundary response and recursive gluing

**Research question.** What must a closure preserve for exterior response when its interior is eliminated?

**Sources:** [primary](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/closure-surface/README.md) · [companion](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/proofs/sst-mountain-scale/README.md). See [source and scope register](../CRITICAL_SOURCES.md).

All quantities are dimensionless unless explicitly indicated. Tests are independently named and unparameterized; loops test a single analytical property, not extra case counts. A counterexample passing means the stated alternative fails, not that GFD is physically validated.

Run: `python -m pytest tests/boundary-response/ -v` from the repository root.

## Individual experiments

### C31 · Boundary flux continuous but gradient jumps across ownership

[Python implementation](test_boundary_response.py#L20) · `test_boundary_flux_continuous_but_gradient_jumps_across_ownership`

**Type:** Conditional interface model.

**Purpose and method.** Join a linear interior to an AQUAL exterior with equal constant normal flux .3. Independently solve exterior root and check unequal gradients; continuous potential does not require continuous derivative.

**Acceptance.** Equal flux .3; derivative jump >.3; potential continuous.

**Interpretation.** A constitutive interface may carry a gradient jump without a sheet source.

### C32 · Weak interface residual detects wrong matching

[Python implementation](test_boundary_response.py#L44) · `test_weak_interface_residual_detects_wrong_matching`

**Type:** Weak-balance countermodel.

**Purpose and method.** Finite-volume balance at a two-material face requires matching flux, not gradient. Compare exact flux matching to naive equal-gradient matching; latter leaves a spurious sheet source.

**Acceptance.** Equal gradient generates flux mismatch −.8/1.8; correct flux matching gives zero.

**Interpretation.** Use flux, not raw gradient, in registration boundary conditions.

### C33 · Series nonlinear boundary response matches independent minimizer

[Python implementation](test_boundary_response.py#L68) · `test_series_nonlinear_boundary_response_matches_independent_minimizer`

**Type:** Independent variational solution.

**Purpose and method.** Two unit segments, Newtonian and AQUAL, endpoint difference 1.2. Solve equal-flux scalar equation and compare to direct interior energy stationarity. This is a 1D conditional boundary model.

**Acceptance.** Minimization and scalar root agree within 2e-8; response differs from linear by >.1.

**Interpretation.** A nonlinear child may be represented by its minimized boundary energy.

### C34 · Nonlinear parallel and series reductions are not interchangeable

[Python implementation](test_boundary_response.py#L93) · `test_nonlinear_parallel_and_series_reductions_are_not_interchangeable`

**Type:** Topology discriminator.

**Purpose and method.** Compare series effective conductance to parallel branches for one linear and one AQUAL edge, normalized to unit total length/area. Nonlinear mixing depends on interface topology, not just material fractions.

**Acceptance.** Series flux (7−√17)/4; parallel flux .75; difference >.025.

**Interpretation.** Equal constituent fractions do not fix effective response.

### C35 · Discrete aqual radial flux conserves enclosed source

[Python implementation](test_boundary_response.py#L116) · `test_discrete_aqual_radial_flux_conserves_enclosed_source`

**Type:** Analytic/numerical radial benchmark.

**Purpose and method.** Solve the spherical radial flux condition at 25 radii with independent bracketing, then integrate flux over each sphere. Constant enclosed source must survive nonlinear conversion to gradient; linear gradient integration would not.

**Acceptance.** All 25 radii conserve r²J=1; bracketed roots match analytic gradient.

**Interpretation.** AQUAL integrates flux rather than raw gradient; not a global ownership solution.

### C36 · Aqual superposition residual exposes invalid linear composition

[Python implementation](test_boundary_response.py#L139) · `test_aqual_superposition_residual_exposes_invalid_linear_composition`

**Type:** Constitutive counterexample.

**Purpose and method.** Two constant drives in orthogonal directions. Their constitutive fluxes cannot be added to obtain the combined flux; quantify the discrepancy without assuming a point-source solution.

**Acceptance.** Orthogonal unit drives give nonadditive flux residual norm >.1.

**Interpretation.** Nonlinear parent response cannot generally be summed from independent children.

### C37 · Linear boundary schur gluing is associative

[Python implementation](test_boundary_response.py#L163) · `test_linear_boundary_schur_gluing_is_associative`

**Type:** Independent operator composition.

**Purpose and method.** Eliminate the internal coordinates of a heterogeneous six-edge chain in two stages and compare one-shot elimination and independent series resistance. Exact boundary response can be composed without opening children in this linear model.

**Acceptance.** Nested Schur complement equals direct reduction and series resistance to 1e-12.

**Interpretation.** Linear boundary operator gluing is exact on this example.

### C38 · Boundary response retains more than inventory count

[Python implementation](test_boundary_response.py#L188) · `test_boundary_response_retains_more_than_inventory_count`

**Type:** Registration counterexample.

**Purpose and method.** Two children with the same number and sum of bond stiffnesses have different effective series stiffness. A count or sum cannot substitute for a boundary-response operator.

**Acceptance.** Two equal-count, equal-sum stiffness records give .75 and 1.

**Interpretation.** A scalar inventory summary cannot replace a boundary operator.

### C39 · Nonlinear boundary tangent matches perturbation

[Python implementation](test_boundary_response.py#L210) · `test_nonlinear_boundary_tangent_matches_perturbation`

**Type:** Independent differential response.

**Purpose and method.** Differentiate series AQUAL/Newton response around v=.8. Compare finite difference of independent root solves with inverse sum of local differential resistances. The registered tangent depends on background drive.

**Acceptance.** Root finite difference matches series differential resistance to 1e-8 relative.

**Interpretation.** Boundary response must include the background state.

### C40 · Anisotropic flux is not parallel to gradient

[Python implementation](test_boundary_response.py#L237) · `test_anisotropic_flux_is_not_parallel_to_gradient`

**Type:** Anisotropic tangent discriminator.

**Purpose and method.** Linearize AQUAL about x=(2,0,0). An oblique perturbation has distinct longitudinal/transverse gains; compare independent finite difference to response tensor and detect scalar approximation error.

**Acceptance.** Oblique tangent is (8/9,2/3,0); not parallel to input.

**Interpretation.** A scalar tangent misses anisotropic host response.
