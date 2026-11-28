# Recursive closure

Explorations of hierarchical registration: closing in stages, ownership and pointers. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

```bash
python -m pytest tests/recursive-closure
```

## [`test_nested_registration_is_associative`](test_recursive_closure.py#L18)

**Question.** Does closing in stages give the same record as closing at once?

**What the model shows.** Registering mass and first and second moments through groups of four equals registering everything directly.

**Vortex reading.** Vortices nest: a small eddy enters the larger flow as one element.

**Open.** Shown for additive moments; the nonlinear case is in boundary-response.

**Source.** [`CLOSURE_OF_CLOSURES.md`](../../CLOSURE_OF_CLOSURES.md)

## [`test_reassignment_updates_both_partitions_and_preserves_inventory`](test_recursive_closure.py#L36)

**Question.** When matter snaps to a neighbouring cell, do both records stay correct?

**What the model shows.** Rebuilt independently, both cells' records match direct recomputation and the total is unchanged; a stale record counts the matter twice.

**Open.** The physical crossing, through the stagnation points, is not modelled here.

**Source.** [`CLOSURE_OF_CLOSURES.md`](../../CLOSURE_OF_CLOSURES.md)

## [`test_pointer_moments_and_exterior_field`](test_recursive_closure.py#L57)

**Question.** How much of a closed object's exterior field do its mass, dipole and quadrupole carry?

**What the model shows.** Two distributions with the same mass, first and second moments give different near-field forces; the difference fades with distance.

**Open.** What a pointer's boundary record holds beyond its moments.

**Source.** [`CLOSURE_OF_CLOSURES.md`](../../CLOSURE_OF_CLOSURES.md)
