# Do two local probes share a TIME-face rate?

**The engine's contact interaction changes one relative phase rate and leaves another exactly fixed.** This remains true on the two stationary circulating branches from [Study 31](FORCE31.md). The sign of the intercell rate difference changes between the branches even though their +X to +Y core currents have the same sign.

## What the clock reads

At one instant in a resolved field, perturb two selected sites of TIME face A equally, with all other perturbations zero. Let ξ be the infinitesimal change in the evolving complex field. Measure the initial slope of arg(conj(ξₐ) ξᵦ), divided by its empty-field slope of 2. A shared phase change cancels. The two probes use disjoint sites within the same face. They sample the local linear response to a fresh perturbation, so repeating the read later requires initializing a new perturbation.

| Probe | Tile indices (a,b) | Contact |
|---|---|---|
| Reference | 0, 5 | Neither |
| Sensitive | 8, 6 | 6 paired with 54 |

Both pairs have diagonal energies (3,1) and zero direct hopping. On either pair only the two diagonal entries contribute to the initial linear part because the perturbation is zero elsewhere. The nonlinear part at contact site 6 is g r z₆/(1−r), where r² = (|z₆|² + |z₅₄|²)/2. Choose the common initial perturbation i z₆/|z₆| if z₆ is nonzero, or i otherwise. This sets the first variation of r to zero for r > 0. At r = 0 the entire contact force has zero derivative. The linearized contact term therefore shifts only the lower diagonal energy of the sensitive probe by g r/(1−r).

    N_reference = 1
    N_sensitive = 1 − g r / (2(1−r))

These are normalized signed phase slopes. At g = 1 the sensitive rate passes through zero at r = 2/3 and can reverse at higher load. A reversal would only mean a reversal of phase ordering. Neither rate by itself establishes proper time. Whenever g r is positive a single scalar multiplying both vacuum slopes cannot give these two instantaneous measurements. This excludes an exact uniform rescaling of these local responses. It leaves open whether suitably selected long-lived modes have a common effective propagation law.

## Checks against actual field evolution

The real A012 impulse starts at amplitude 0.75 in one cell with empty core. The other tests load the two stored nonlinear, stationary two-cell corner states. All times are in engine units.

| Background | Cell | Reference | Sensitive | Core current +X → +Y |
|---|---:|---:|---:|---:|
| A012 at t = 1, g = 1 | 0 | 1 | 0.869694 | −0.003480 |
| A012 at t = 1, g = 0 | 0 | 1 | 1 | −0.003409 |
| Branch 26 | 0 | 1 | 0.966603 | +0.038494 |
| Branch 26 | 1 | 1 | 0.972933 | +0.037430 |
| Branch 27 | 0 | 1 | 0.969564 | +0.035731 |
| Branch 27 | 1 | 1 | 0.961799 | +0.036868 |

Complex conjugation reverses the stationary currents while preserving both local rates. The analytical rates also stay fixed within 10⁻¹⁰ after evolving the stationary fields for one unit. This follows from their constant contact radii. In the linear g = 0 control the two rates agree despite a nonzero current.

Run `node clocks33.js` from the engine directory. It reconstructs ξ from two copies stepped with opposite small launch offsets, then differences the relative phase at positive and negative times around the measurement. With time increment and offset both 0.00005 the largest discrepancy from the [analytic read](lapse33.js) over ten cases was below 2.1 × 10⁻⁸. Doubling both increments changed the results by less than 5.7 × 10⁻⁸.

## Independent check of the transfer times

The same script verifies [the registration study](REGISTRATION33.md) without importing its event finder. It samples B power every 0.002 units, fits a parabola through its first sampled maximum and two neighbors, and separately interpolates a sign crossing of the core current computed from raw amplitudes and weights. Increasing A012 amplitude from 0.375 to 1.125 advances the first peak from 0.43400 to 0.42308 while delaying the end of the first positive core pulse from 1.72496 to 1.78567. The same signs occur in the lift with no core bonds.
