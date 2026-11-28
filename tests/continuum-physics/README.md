# Continuum limit

Explorations of the cube lattice at long wavelengths and of the Walsh gradient read. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

```bash
python -m pytest tests/continuum-physics
```

## [`test_anisotropy_decreases_under_refinement`](test_continuum_physics.py#L13)

**Question.** Does the cube lattice look isotropic at long wavelengths?

**What the model shows.** The difference between axis and body-diagonal dispersion falls by about four each time the spacing halves.

**Open.** No physical lattice spacing is inferred.

**Source.** [`research/distributed-vortex-recruitment/latest/README.md`](../../research/distributed-vortex-recruitment/latest/README.md)

## [`test_walsh_gradient_has_second_order_error`](test_continuum_physics.py#L29)

**Question.** Can the Walsh read of a cube's eight corners give the field's gradient?

**What the model shows.** For a smooth field the corner read gives the gradient with an error that falls by four as the cube halves.

**Open.** A static reconstruction; propagation is separate.

**Source.** [`research/read-settle-register-bridge/READ_SETTLE_REGISTER_BRIDGE.md`](../../research/read-settle-register-bridge/READ_SETTLE_REGISTER_BRIDGE.md)
