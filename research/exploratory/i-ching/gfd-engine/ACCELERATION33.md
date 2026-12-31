# Does a neighboring probe accelerate toward the slower TIME face?

**Two weak probes give opposite signs at the same time.** At t = 1 the candidate sensitive clock is slower in the center. A001 shows a positive change in inward acceleration and A012 shows a negative change. At t = 1.5 the signs reverse, even though the center is still slower. This rules out a common positive proportionality between these wave responses and this instantaneous clock gradient in the tested regime.

## A freely evolving perturbation

Launch A012 with real amplitude 0.75 in the central cell of a five-cell corner cluster at unit contact and link strengths. The four peripheral cells are initially empty in the background. At t = 0 add a weak seed on the TIME face of chamber A in cell 1, the neighbor on port 0. Each simulation evolves all 670 complex coordinates. No external force or prescribed time multiplier enters the solver.

[Study 32](WALK32.md) associates A012 with Wind → Fire in the signed Chinese Pascal shell. A001 (Earth → Wind) lies outside the shell. A013 (Wind → Lake) reverses the Pascal sign of A012. These conventions choose the launch coordinates. The reads here use simultaneous snapshots throughout.

For unit tile vector u and phase θ, the tagged field is the difference of the two full engine solutions launched from z₀ ± ε exp(iθ) u, divided by 2ε. Average its squared amplitudes over phases 0 and π/2 before normalizing. This equals the continuous uniform phase average in the linear response limit because the tangent map is real-linear. The tagged power can vary even while total field power is conserved.

Project the centroid of that tagged power onto the axis pointing from cell 1 to cell 0. In units of a bond length, the projected positions of cells 0–4 are (1, 0, 4/3, 4/3, 4/3). Subtract the corresponding centroid of the same probe in vacuum. The derivative of the nonlinear force at the empty field vanishes, so vacuum propagation in this tangent limit uses the exact g = 0 solver. Compute the second derivative of this difference by central differences at offsets h = 0.01 and 2h. Report (4D₂(h) − D₂(2h))/3.

## What the gradients predict

The inward sign prediction in bond units is ln(N₁/N₀) up to a positive speed-squared scale. The sensitive rate N is defined in [the local rate diagnostic](lapse33.js). The independent reference rate gives zero throughout. The [spatial scan](spatial33.js) confirms the sensitive gradient to within 10⁻¹².

| Model time | Sensitive log ratio | A001 excess acceleration | A012 excess acceleration |
|---:|---:|---:|---:|
| 0.5 | +0.168777 | −0.00008562 | −0.00001039 |
| 1.0 | +0.136275 | +0.00047627 | −0.00037420 |
| 1.5 | +0.119396 | −0.00288282 | +0.00100107 |
| 2.0 | +0.065770 | +0.00083267 | +0.00302531 |

The extra A013 control has the same vacuum centroid as A012 to within 10⁻¹² at these four times. In the presence of the fixed A012 source, its excess acceleration at t = 1 is −0.0001779. The source breaks the symmetry relating the two probes.

Run `node acceleration33.js` to reproduce the tests and JSON. For A001 and A012, halving ε from 10⁻⁵ changed the acceleration by less than 9 × 10⁻⁸, rotating the quadrature basis by π/4 changed it by less than 5 × 10⁻⁹, and removing all nonlinear contact effects left residuals below 2 × 10⁻⁹. Changing the time stencil from 0.02 to 0.01 changed the second differences by less than 10⁻⁵. Both stencil widths and both weak amplitudes give the reported sign reversals.

These are accelerations of an extended wave response relative to its vacuum propagation, in bond lengths per model time squared. Negative excess can mean less inward curvature even when motion remains inward. The source evolves, cells have boundaries and the probe can spread or distort. This experiment does not extract a point-particle trajectory, isolate a force due solely to circulation, or exclude a different long-wavelength effective description.
