# Discovery tests — final scientific value audit

**28 November 2026 · Quality over quantity**

The previously audited 250-case suite comprised 58 distinct functions. This pass re-read each function and all parameterizations, examined what the assertions actually discriminate, and reduced 77 repetitive cases without dropping a research suite or test-function purpose. The remaining **173 cases / 58 functions** are not 173 independent discoveries. Nine functions were materially replaced or strengthened. Selected regression checks remain because they provide controls for more ambitious experiments, not because they are new physics.

## Acceptance standard

A useful test has an identifiable mathematical model, a nonvacuous acceptance criterion, reproducible inputs, and an explicit boundary on interpretation. Prefer a complete operator basis over repeated random vectors, independent numerical methods over a repeated formula, and competing-model comparisons over merely establishing that a matrix obeys its construction. Keep all four ports, physically distinct scales and eigenstate bases where they matter. Reduce repeated random seeds used for algebraic identities to two deterministic cases. This is not a proof of exhaustive mathematical coverage.

## Nine substantive upgrades

| Suite | Previous test | Improvement |
|---|---|---|
| port-communication | `test_short_time_impulse_selects_full_or_filtered` | Replaced instantaneous matrix multiplication with native time evolution and different leading transfer orders. |
| collective-vortex | `test_dark_eigenmodes_stay_dark` | Replaced repeated single-vector darkness check with whole-eigenspace two-cell recruitment discrimination. |
| three-sweep-dynamics | `test_three_radix_four_sweeps_equal_walsh` | Complete basis replaces five random probes; includes omitted-stage and address-order negative controls. |
| inventory-registration | `test_full_port_read_detects_filtered_dark_mode` | Combined ten-dimensional observability and conditioning replace repeated basis-vector checks. |
| inventory-registration | `test_work_conjugate_vertex_sums_to_total_energy` | Replaced bookkeeping identity with energy-reference ambiguity for candidate gravitational source. |
| gravitational-settlement | `test_invariant_dimension_does_not_select_attenuation` | Same trace and dimension but distinct determinants directly challenge normalization inference. |
| recursive-closure | `test_reassignment_preserves_total_inventory` | Independently rebuilds both partitions and demonstrates stale-owner failure, not cancellation alone. |
| recursive-closure | `test_same_mass_com_not_same_tidal_field` | Stronger counterexample: even equal quadrupole cannot reproduce exact exterior force. |
| field-origin | `test_directional_tangents_add_but_finite_response_need_not` | Measures nonlinear order across refinement rather than an arbitrary nonzero residual. |

## Targeted deliberate-defect challenge

Nine local faults were inserted individually into temporary working test sources, the selected test executed, and the originals restored. These are controlled negative challenges to the test logic, not a measured production-engine mutation score. The initial frozen-gain mutation survived: a linear eigenproblem itself yields nonlinear eigenvector response. The test was corrected using an independent frozen-gain eigensolver and a measured response comparison; all nine final faults were then detected. The complete clean suite was rerun after restoring sources. See [recorded results](discovery-mutation-results.csv).

## Function-by-function disposition

Every old function is mapped to its replacement or retention; original and current case counts are explicit. Detailed test specifications are in each suite README and the [catalogue](discovery-test-catalogue.csv).

| Test | Before | After | Classification |
|---|---:|---:|---|
| [`test_axial_covariance_under_proper_rotation`](collective-vortex/test_collective_vortex.py#L13) | 4 | 2 | Regression / control |
| [`test_axial_is_even_under_spatial_parity_odd_under_conjugation`](collective-vortex/test_collective_vortex.py#L27) | 4 | 2 | Regression / control |
| [`test_phase_controls_circulation_at_fixed_intensity`](collective-vortex/test_collective_vortex.py#L40) | 4 | 4 | Research diagnostic / countermodel |
| [`test_axial_bound_and_global_phase_invariance`](collective-vortex/test_collective_vortex.py#L52) | 4 | 2 | Regression / control |
| [`test_native_evolution_preserves_norm_energy`](collective-vortex/test_collective_vortex.py#L65) | 4 | 4 | Regression / control |
| [`test_native_bond_current_continuity`](collective-vortex/test_collective_vortex.py#L81) | 4 | 2 | Regression / control |
| [`test_dark_subspace_is_invariant_and_filtered_link_cannot_recruit`](collective-vortex/test_collective_vortex.py#L98) | 4 | 2 | Strengthened discriminator |
| [`test_vortex_perturbation_linear_distance_not_attraction`](collective-vortex/test_collective_vortex.py#L121) | 4 | 2 | Research diagnostic / countermodel |
| [`test_quartic_dispersion_expansion_general_direction`](continuum-physics/test_continuum_physics.py#L13) | 4 | 2 | Research diagnostic / countermodel |
| [`test_leading_stiffness_is_direction_independent`](continuum-physics/test_continuum_physics.py#L29) | 4 | 2 | Regression / control |
| [`test_anisotropy_decreases_under_refinement`](continuum-physics/test_continuum_physics.py#L42) | 4 | 4 | Research diagnostic / countermodel |
| [`test_walsh_gradient_has_second_order_error`](continuum-physics/test_continuum_physics.py#L55) | 4 | 2 | Research diagnostic / countermodel |
| [`test_uniform_offset_does_not_source_walsh_gradient`](continuum-physics/test_continuum_physics.py#L71) | 4 | 2 | Regression / control |
| [`test_gapless_schur_complement_requires_counterterm`](continuum-physics/test_continuum_physics.py#L86) | 4 | 4 | Research diagnostic / countermodel |
| [`test_spherical_flux_independent_of_radius`](continuum-physics/test_continuum_physics.py#L103) | 4 | 4 | Regression / control |
| [`test_screened_green_function_not_inverse_square`](continuum-physics/test_continuum_physics.py#L124) | 4 | 4 | Regression / control |
| [`test_arbitrary_complex_port_sum_matches_inherited_reduction`](field-origin/test_field_origin.py#L39) | 5 | 2 | Regression / control |
| [`test_individual_ports_metric_self_adjoint`](field-origin/test_field_origin.py#L54) | 5 | 2 | Regression / control |
| [`test_directional_stationary_tangent_matches_finite_difference`](field-origin/test_field_origin.py#L68) | 5 | 2 | Research diagnostic / countermodel |
| [`test_nonlinear_port_mixing_has_quadratic_leading_residual`](field-origin/test_field_origin.py#L88) | 5 | 2 | Strengthened discriminator |
| [`test_unprojected_port_drive_can_leave_matched_subspace`](field-origin/test_field_origin.py#L117) | 5 | 2 | Research diagnostic / countermodel |
| [`test_core_intensity_is_not_complete_state_observable`](field-origin/test_field_origin.py#L137) | 5 | 2 | Research diagnostic / countermodel |
| [`test_flux_is_energy_gradient`](gravitational-settlement/test_gravitational_settlement.py#L20) | 4 | 4 | Research diagnostic / countermodel |
| [`test_flux_jacobian_eigenvalues`](gravitational-settlement/test_gravitational_settlement.py#L35) | 4 | 4 | Research diagnostic / countermodel |
| [`test_work_minimum_from_independent_optimization`](gravitational-settlement/test_gravitational_settlement.py#L50) | 4 | 4 | Research diagnostic / countermodel |
| [`test_projected_face_local_saturation_breaks_isotropy`](gravitational-settlement/test_gravitational_settlement.py#L69) | 4 | 4 | Research diagnostic / countermodel |
| [`test_alternative_capacity_preserves_symmetry_not_target`](gravitational-settlement/test_gravitational_settlement.py#L86) | 4 | 4 | Research diagnostic / countermodel |
| [`test_determinant_and_trace_are_distinct_response_observables`](gravitational-settlement/test_gravitational_settlement.py#L104) | 4 | 4 | Regression / control |
| [`test_same_trace_and_dimension_do_not_fix_collective_determinant`](gravitational-settlement/test_gravitational_settlement.py#L118) | 4 | 3 | Strengthened discriminator |
| [`test_recursive_depth_changes_determinant_exponent`](gravitational-settlement/test_gravitational_settlement.py#L136) | 4 | 4 | Regression / control |
| [`test_equal_filtered_history_different_energy`](inventory-registration/test_inventory_registration.py#L14) | 5 | 5 | Research diagnostic / countermodel |
| [`test_central_incident_vertex_cannot_detect_dark_energy`](inventory-registration/test_inventory_registration.py#L31) | 5 | 5 | Research diagnostic / countermodel |
| [`test_full_port_read_resolves_entire_filtered_dark_subspace`](inventory-registration/test_inventory_registration.py#L45) | 5 | 1 | Strengthened discriminator |
| [`test_work_read_requires_energy_zero_convention`](inventory-registration/test_inventory_registration.py#L63) | 5 | 3 | Strengthened discriminator |
| [`test_lapse_candidate_vertex_matches_finite_difference`](inventory-registration/test_inventory_registration.py#L81) | 5 | 2 | Research diagnostic / countermodel |
| [`test_dark_superposition_energy_without_filtered_signal`](inventory-registration/test_inventory_registration.py#L107) | 5 | 5 | Research diagnostic / countermodel |
| [`test_current_matches_probability_derivative`](port-communication/test_port_communication.py#L17) | 4 | 4 | Research diagnostic / countermodel |
| [`test_lateral_impulse_distinguishes_transfer_orders`](port-communication/test_port_communication.py#L35) | 4 | 4 | Strengthened discriminator |
| [`test_center_impulse_initial_response_equal`](port-communication/test_port_communication.py#L53) | 4 | 4 | Regression / control |
| [`test_single_link_phase_is_gauge`](port-communication/test_port_communication.py#L66) | 4 | 4 | Regression / control |
| [`test_reciprocity_of_time_reversal`](port-communication/test_port_communication.py#L78) | 4 | 4 | Regression / control |
| [`test_detuned_pair_energy_conserved`](port-communication/test_port_communication.py#L91) | 4 | 4 | Regression / control |
| [`test_loop_flux_not_removable_by_local_phase`](port-communication/test_port_communication.py#L108) | 4 | 4 | Research diagnostic / countermodel |
| [`test_no_immediate_transfer_to_disconnected_cell`](port-communication/test_port_communication.py#L130) | 4 | 4 | Regression / control |
| [`test_nested_registration_is_associative`](recursive-closure/test_recursive_closure.py#L18) | 4 | 2 | Regression / control |
| [`test_incremental_registration_only_updates_ancestor_path`](recursive-closure/test_recursive_closure.py#L31) | 4 | 2 | Research diagnostic / countermodel |
| [`test_reassignment_updates_both_partitions_and_preserves_inventory`](recursive-closure/test_recursive_closure.py#L56) | 4 | 3 | Strengthened discriminator |
| [`test_translation_of_moments_without_reopening_children`](recursive-closure/test_recursive_closure.py#L75) | 4 | 2 | Regression / control |
| [`test_same_mass_and_quadrupole_can_hide_higher_multipoles`](recursive-closure/test_recursive_closure.py#L93) | 4 | 3 | Strengthened discriminator |
| [`test_quadrupole_improves_far_field_for_symmetric_pair`](recursive-closure/test_recursive_closure.py#L112) | 4 | 4 | Research diagnostic / countermodel |
| [`test_update_cost_scales_with_tree_depth_not_leaf_count`](recursive-closure/test_recursive_closure.py#L126) | 4 | 4 | Regression / control |
| [`test_duplicate_registration_is_not_idempotent_without_identity`](recursive-closure/test_recursive_closure.py#L148) | 4 | 2 | Research diagnostic / countermodel |
| [`test_three_radix_four_sweeps_equal_walsh_on_complete_basis`](three-sweep-dynamics/test_three_sweep_dynamics.py#L29) | 5 | 1 | Strengthened discriminator |
| [`test_sweep_order_commutes_not_unique`](three-sweep-dynamics/test_three_sweep_dynamics.py#L49) | 5 | 2 | Regression / control |
| [`test_prefix_projection_innovations_partition_energy`](three-sweep-dynamics/test_three_sweep_dynamics.py#L60) | 5 | 2 | Regression / control |
| [`test_coarse_record_cannot_recover_subchannel_detail`](three-sweep-dynamics/test_three_sweep_dynamics.py#L74) | 5 | 2 | Research diagnostic / countermodel |
| [`test_reversible_reset_requires_retained_record`](three-sweep-dynamics/test_three_sweep_dynamics.py#L88) | 5 | 2 | Research diagnostic / countermodel |
| [`test_complete_address_permutations_equivalent_in_static_snapshot`](three-sweep-dynamics/test_three_sweep_dynamics.py#L111) | 5 | 2 | Research diagnostic / countermodel |

## Remaining limitations and priorities

- Native fixture is a pinned transcription, not a test against a live imported upstream engine. Reconciliation with future source changes remains necessary.
- The stationary Flower model fixes orientation and inserts its nonlinear gain. Its stronger comparison does not derive gain from H36.
- The three-sweep test certifies a finite Walsh operator, not autonomous timing or a unique π schedule.
- Moment-tree tests are explicit bookkeeping and Newtonian benchmarks. The equal-moment counterexample prevents claiming exact compression of all exterior fields.
- No physical attenuation, gravitational source normalization, continuum completion, or autonomous physical closure is claimed from these passing checks.
- Targeted mutation testing covers nine selected changes, not all 58 functions or every possible fault. No exhaustive deduplication across all upstream research files or full-repository test run was performed.

The next new test should target a specific open mechanism with an independently derived prediction or a meaningful countermodel, rather than increasing case totals.
