# Does averaging TIME probes reveal a shared acceleration?

## Matched interventions

Apply the [Study 34](FORCE34.md) equal-phase launch at the center of the five-cell resolved corner cluster. The three occupied amplitudes at A012, A031 and A023 are each 0.75/√3. Place a weak probe in the cell across port 0. Compare two systems, one with all links active and one with the 36 off-diagonal bonds inside the three off-axis octahedra removed in both directions. The six axial sites in each neighbor keep their diagonal energies and surface coupling. The intervention alters the local spectrum as well as circulation. Each system gets its own vacuum subtraction.

For each probe tile A001, A012 and A013, evolve the complete nonlinear field with perturbations ±ε at phases 0 and π/2. Divide the difference of each pair by 2ε, square its complex modulus and average the two resulting power distributions. This equals uniform phase averaging for the limiting real-linear tangent response. The empty-field derivative of the contact force vanishes, so one linear vacuum launch is sufficient per geometry and tile.

The projected coordinates for inward motion from port 0 are (1, 0, 4/3, 4/3, 4/3) in bond lengths. Sum the power times that coordinate and divide by total probe power. For groups, pool powers and moments over the selected tiles before normalizing. This describes an incoherent equal-input mixture. Since power can change, it differs from averaging the separately normalized centroids.

In each geometry take the second derivative of the centroid difference from vacuum. Use centered five-point differences of spacing 0.005 and repeat at 0.01. Report the full result minus the cut result in bond lengths per model time squared. Positive values mean that restoring internal hopping increases the inward acceleration relative to the respective vacuum trajectories. Negative values can occur without outward motion. An extended wave centroid may respond to deformation as well as transport.

## Results

The table gives the difference between full and cut vacuum-subtracted accelerations, **multiplied by one million**. A012 and A013 are opposite-sign members of the [Chinese Pascal shell](WALK32.md). A001 is outside that shell.

| Time | A001 | A012 | A013 | Signed pair pooled | All three pooled |
|---:|---:|---:|---:|---:|---:|
| 2 | −1.947 | +2.125 | −1.066 | +0.529 | −0.298 |
| 4 | +10.566 | +2.966 | +25.705 | +14.335 | +13.057 |
| 6 | +7.268 | +32.301 | +15.228 | +23.764 | +18.090 |
| 8 | +58.713 | −18.572 | −13.885 | −16.219 | +9.649 |

At time 2 the two signed probes have matching vacuum centroids and opposite responses to the three-core intervention. At times 4 and 6 every selected probe gives a positive change, yet their magnitudes differ. At times 2 and 8 including A001 reverses the sign of the aggregate. For example, at time 8, the signed mixture changes from 0.00201124 with the links cut to 0.00199502 with them restored. Both are positive relative to vacuum. Their difference is negative.

Averaging over input phases and pooling across these addresses does not give an acceleration independent of the choice of probe ensemble. The calculation tests a finite selection of modes over four times. A common component could coexist with channel-dependent transport, and this test alone does not determine the large-distance limit.

## Audit

Run `node probes35.js` for the measurements and assertions. The JSON rows contain the pooled input tile indices and samples. Each sample has the full and cut vacuum-subtracted accelerations (on and off), their difference (acc), and the comparison at doubled time spacing (coarse), in unscaled model units. Halving ε from 10⁻⁵ and doubling the stencil spacing separately preserve all reported signs. The A012 and A013 vacuum centroids agree within 10⁻¹² at the four tested times for both geometries. Source runs check total energy and power at both amplitudes. This is a check on the model's wave response, without a physical unit calibration.
