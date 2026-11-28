# Boundary response

Explorations of what a closed object's boundary carries: flux, energy and response. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

```bash
python -m pytest tests/boundary-response
```

## [`test_boundary_flux_continuous_but_gradient_jumps_across_ownership`](test_boundary_response.py#L20)

**Question.** At a closure surface, is it the flux or the slope that carries across?

**What the model shows.** Joining a Newtonian interior to an AQUAL exterior with equal flux 0.3 leaves the potential continuous and the slope with a jump.

**Open.** This matches the kink at the closure surface in the mountain-scale proof; junction conditions are open there.

**Source.** [`proofs/sst-mountain-scale/README.md`](../../proofs/sst-mountain-scale/README.md)

## [`test_series_nonlinear_boundary_response_matches_independent_minimizer`](test_boundary_response.py#L38)

**Question.** Can a nonlinear child be registered by its boundary energy alone?

**What the model shows.** For a Newtonian segment in series with an AQUAL one, matching flux and minimising the interior energy give the same response.

**Open.** Shown in one dimension.

**Source.** [`proofs/sst-mountain-scale/README.md`](../../proofs/sst-mountain-scale/README.md)

## [`test_linear_boundary_schur_gluing_is_associative`](test_boundary_response.py#L56)

**Question.** Can linear children be glued at their boundaries without opening them?

**What the model shows.** Eliminating a six-edge chain in two stages gives exactly the one-stage result.

**Open.** Nonlinear three-dimensional gluing.

**Source.** [`proofs/sst-mountain-scale/README.md`](../../proofs/sst-mountain-scale/README.md)

## [`test_boundary_response_beyond_inventory`](test_boundary_response.py#L73)

**Question.** Does a child's inventory fix how it responds at its boundary?

**What the model shows.** Two children with the same count and total stiffness respond with 0.75 and 1.

**Open.** What else a pointer's boundary record holds; this suggests a response, not only an inventory.

**Source.** [`proofs/sst-mountain-scale/README.md`](../../proofs/sst-mountain-scale/README.md)

## [`test_anisotropic_response_about_host_field`](test_boundary_response.py#L89)

**Question.** In a host field, does a small change answer the same along the field and across it?

**What the model shows.** About x = (2, 0, 0) an oblique change gives the response (8/9, 2/3, 0), not parallel to the change.

**Vortex reading.** As in a stream, a nudge along the current and one across it are answered differently.

**Open.** This is the anisotropy the mountain-scale proof finds at the Sun (Theorem 9).

**Source.** [`proofs/sst-mountain-scale/README.md`](../../proofs/sst-mountain-scale/README.md)
