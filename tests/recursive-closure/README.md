# Recursive closure

**22 executed cases · 8 test functions · final quality edition**

Test additive boundary summaries and exact registration updates in a hierarchical model.

[Source register](../DISCOVERY_SOURCES.md) · [Quality audit](../DISCOVERY_AUDIT.md) · [Case results](../discovery-case-results.csv)

## Run

```bash
python -m pytest -q tests/recursive-closure/
```

## Test catalogue

| Test | Cases | Role |
|---|---:|---|
| [`test_nested_registration_is_associative`](test_recursive_closure.py#L18) | 2 | Regression / control |
| [`test_incremental_registration_only_updates_ancestor_path`](test_recursive_closure.py#L31) | 2 | Research diagnostic / countermodel |
| [`test_reassignment_updates_both_partitions_and_preserves_inventory`](test_recursive_closure.py#L56) | 3 | Strengthened discriminator |
| [`test_translation_of_moments_without_reopening_children`](test_recursive_closure.py#L75) | 2 | Regression / control |
| [`test_same_mass_and_quadrupole_can_hide_higher_multipoles`](test_recursive_closure.py#L93) | 3 | Strengthened discriminator |
| [`test_quadrupole_improves_far_field_for_symmetric_pair`](test_recursive_closure.py#L112) | 4 | Research diagnostic / countermodel |
| [`test_update_cost_scales_with_tree_depth_not_leaf_count`](test_recursive_closure.py#L126) | 4 | Regression / control |
| [`test_duplicate_registration_is_not_idempotent_without_identity`](test_recursive_closure.py#L148) | 2 | Research diagnostic / countermodel |

## Findings

Reassignment must remove the old owner and register the new one. Distinct positive distributions with the same mass, first and second moments produce different exterior forces, so finite moment records cannot give exact arbitrary exterior fields. All cases passed; these are model diagnostics, not independent physical confirmations.

## Next research gate

Extend to nonlinear AQUAL boundary data and moving closure surfaces. Finite multipoles do not determine arbitrary near-field responses, and tree bookkeeping is not a physical causal law.

## Individual test specifications

### `test_nested_registration_is_associative`

**Purpose.** Compare nested versus direct additive moment registration.

**Method.** Aggregate mass, first moments and raw second moments through groups of four.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Hierarchical aggregate equals direct registration. [Implementation](test_recursive_closure.py#L18).

**Scope.** Additive moment model, not full nonlinear gravity.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/CLOSURE_OF_CLOSURES.md).

### `test_incremental_registration_only_updates_ancestor_path`

**Purpose.** Update one leaf using its incremental moment difference.

**Method.** Build the complete four-way tree and change one leaf mass; update only ancestors.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Exactly one node changes at each level, and root matches independent recomputation. [Implementation](test_recursive_closure.py#L31).

**Scope.** Structural update locality in an explicit additive tree, not physical settlement speed.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/CLOSURE_OF_CLOSURES.md).

### `test_reassignment_updates_both_partitions_and_preserves_inventory`

**Purpose.** Move a leaf between disjoint closures and independently rebuild both ledgers.

**Method.** Move a leaf between disjoint closures and independently rebuild both ledgers.

**Inputs.** 'index': [0, 15, 31] (3 pytest cases).

**Acceptance criterion.** Both registered aggregates equal direct recomputation; global total agrees, while stale registration produces an explicit overcount. [Implementation](test_recursive_closure.py#L56).

**Scope.** Additive moment ownership protocol; no physical boundary crossing law.

**Quality decision.** Independently rebuilds both partitions and demonstrates stale-owner failure, not cancellation alone. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/CLOSURE_OF_CLOSURES.md).

### `test_translation_of_moments_without_reopening_children`

**Purpose.** Translate aggregate first and second moments and compare full recalculation.

**Method.** Translate the aggregate using first and raw second moments and compare with translated leaves.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Mass, first and second moments match direct recomputation. [Implementation](test_recursive_closure.py#L75).

**Scope.** Exact moment transformation; limited information content.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/CLOSURE_OF_CLOSURES.md).

### `test_same_mass_and_quadrupole_can_hide_higher_multipoles`

**Purpose.** Compare two collinear positive distributions with identical first two moments.

**Method.** Compare two collinear positive distributions with identical first two moments.

**Inputs.** 'radius': [3.0, 6.0, 12.0] (3 pytest cases).

**Acceptance criterion.** Registered moments agree but direct external force differs; the relative discrepancy shrinks in the far field. [Implementation](test_recursive_closure.py#L93).

**Scope.** Counterexample to exact finite-moment boundary compression, even in Newtonian gravity.

**Quality decision.** Stronger counterexample: even equal quadrupole cannot reproduce exact exterior force. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/CLOSURE_OF_CLOSURES.md).

### `test_quadrupole_improves_far_field_for_symmetric_pair`

**Purpose.** Measure relative multipole truncation error against an exact symmetric pair.

**Method.** Compare exact symmetric-pair axial potential with monopole and quadrupole truncations.

**Inputs.** 'r': [8, 16, 32, 64] (4 pytest cases).

**Acceptance criterion.** Quadrupole error is smaller, with error ratio 1/r². [Implementation](test_recursive_closure.py#L112).

**Scope.** Far-field Newtonian benchmark, not exact arbitrary AQUAL boundary compression.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/CLOSURE_OF_CLOSURES.md).

### `test_update_cost_scales_with_tree_depth_not_leaf_count`

**Purpose.** Count actual visited nodes in a radix-four tree update.

**Method.** Build scalar four-way trees and update one leaf across four depths.

**Inputs.** 'depth': [2, 3, 4, 5] (4 pytest cases).

**Acceptance criterion.** Root increments by one; visits equal depth plus one. [Implementation](test_recursive_closure.py#L126).

**Scope.** Counts update work only; construction still scales with leaf count.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/CLOSURE_OF_CLOSURES.md).

### `test_duplicate_registration_is_not_idempotent_without_identity`

**Purpose.** Show duplicate registration needs an identity-aware ledger.

**Method.** Add duplicate contributions then compare with replacement in an identity-keyed ledger.

**Inputs.** 'seed': [0, 3] (2 pytest cases).

**Acceptance criterion.** Naive addition overcounts; keyed replacement retains original aggregate. [Implementation](test_recursive_closure.py#L148).

**Scope.** Bookkeeping counterexample, not proof of physical object identity.

**Quality decision.** Retain as a scoped regression, benchmark or discriminator; duplicate random-seed repetitions reduced where applicable. [Research basis](https://github.com/fielddynamics/research/blob/c7c1bce01c140bcb9cb86ea0e67ba852b586b5e5/CLOSURE_OF_CLOSURES.md).
