# Can the three off-axis vortices share a directed circuit?

**Yes, at the level of resolved currents.** We found directed circuits passing through all three off-axis cores in 227 of 400 snapshots. In 219 snapshots we found circuits visiting the neighbors in both cyclic orders. The order refers to which neighbor comes next via the center. The two circuits can share edges. These counts establish existence, without selecting a persistent direction.

## The cell and tile graphs give different answers

Use the five-cell corner model, contact strength 1, and the real equal-phase Wind → Fire → Lake TIME launch from [Study 34](SECTORS34.md). Sample every 0.02 through time 8. Number the center 0, the TIME neighbor 1 and the three others 2, 3, 4. The cell graph is a four-edge star. Its cycle rank is zero. Any divergence-free component of an internal current has zero net outward flux across each leaf cut. The total instantaneous net flux need not vanish because cells accumulate power. The net currents into the three off-axis neighbors agree to within 5 × 10⁻¹⁷.

Each interface actually contains 49 resolved links. A path can cross one link into a cell and a different one out. We keep a directed edge i → j only when the measured current −2Hᵢⱼ Im(conj(zᵢ) zⱼ) exceeds 10⁻⁸. Starting with one edge of a directed triangular core loop in cell 2, breadth-first search continues through cell 0 to the rotated starting point in cell 4 or 3. Append the two rotated segments to close the circuit. Reject any repeated site or missing directed edge. Each successful circuit contains an edge from a wound face in every off-axis core, plus exactly six intercell crossings. Failed searches are inconclusive because the search accepts only this family and tries one shortest continuation per start and order.

At t = 5.90, one such circuit has 21 edges through cells 2 → 0 → 4 → 0 → 3 → 0 → 2. The smallest forward current along it is 0.000106887. Subtracting that same amount around the loop preserves the divergence at every site and leaves all residual edge currents nonnegative in their original directions. Thus it certifies a nonzero divergence-free component supported on the measured links. The bottleneck current does not fix a unique decomposition. This procedure does not follow a packet over time, and the 21 edges of one selected route do not imply a 21-step physical clock.

## Signed core moment

For each core use coordinates relative to its own center, with axial radius one. Sum the oriented triangle areas weighted by currents,

    M = (1/2) Σ_neighbors Σ_i<j (rᵢ × rⱼ) Jᵢⱼ.

The coefficient vectors have zero divergence on the octahedron because the four neighbors of each vertex sum to zero. Thus this measurement removes pure gradient currents. The sum must be parallel to (1,1,1) by threefold symmetry. The largest component transverse residual was below 2 × 10⁻¹⁸. The axial projection changed sign, with 210 positive and 189 negative samples outside ±10⁻¹⁰. Its mean was +0.00009250 and its RMS was 0.00033452. This local moment sum excludes the lever arms of interface currents and is not a measurement of total mechanical angular momentum.

| Case | Samples | Local winding | Resolved circuits | Both orders | Circuits at 10⁻⁶ | Axial RMS |
|---|---:|---:|---:|---:|---:|---:|
| Corner | 400 | 229 | 227 | 219 | 223 | .00033452 |
| Contacts off | 400 | 222 | 220 | 204 | 214 | .00032869 |
| Original 3+1 lift | 400 | 0 | 0 | 0 | 0 | 0 |
| Corner, finer sampling | 800 | 456 | 449 | 431 | 439 | .00033448 |

The lift has no core bonds, so this test cannot detect other surface paths there. The contacts-off case retains collective circuits while the two Study 33 local phase-rate probes both have their vacuum values. Directed closure alone is insufficient to slow those probes.

Run `node closure35.js` for the counts and explicit path witnesses. The JSON field peak contains the largest bottleneck among the retained first witnesses per sample. Divide each site index by 134 and take the quotient and remainder for cell and within-cell coordinates. The phaseTurns entry counts principal phase increments without compensating for hopping signs.
