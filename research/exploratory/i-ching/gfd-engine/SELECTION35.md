# Why three neighbors wind

**The interface first supplies an asymmetric real pattern. Its next two propagation orders generate directed core currents at order t⁵.** This happens even with the nonlinear contact term switched off. The three off-axis neighbors must be rotated copies for this launch. Both the center and the axial neighbor must have zero core cycle current.

## Geometry selects the three

Use [Study 34](SECTORS34.md), the five-cell star with corner coupling and equal real amplitude a = 0.75/√3 on A012, A031, A023 of cell zero. These are the three I Ching moves Wind → Fire → Lake → Wind with Chinese Pascal sign −1. Their signs classify addresses and do not prescribe current. The global rotation R acts on nonzero labels by 1 → 3 → 2 → 1, on positive axes by X → Z → Y → X, and likewise on negative axes. It fixes port 0 and cycles ports 1, 3, 2. Both the real coupling matrix and contact pairs respect R. Uniqueness preserves the launch symmetry.

For each cell fixed by R, the positive axial sites share one complex amplitude and the negatives share another. Every triangular face then has an equal-amplitude pair. All remaining edge currents are the same between these two groups, giving a gradient. On the other three cells the symmetry relates different cells, so it does not force equality inside one. Their oriented triangles are carried into one another by a proper rotation, preserving outward winding at each instant.

## Propagation into port 1

Write x for the full launch and H for the real linear operator. At the neighbor on port 1 (cell index 2), Hx is zero in the core. On the surface only local indices 20, 100 and 102 receive nonzero entries, respectively −a/9, −6a/9 and −a/9. Define A and B by restricting H²x and H³x to that neighbor's six core sites. With contact strength g, the initial nonlinear drive is h x, where h = g (a/√2)/(1−a/√2). It is parallel to x because the three occupied tiles have the same load on distinct contact pairs.

    q(t) = −A t²/2 + i (B + h A) t³/6 + O(t⁴)
    Jᵢⱼ(t) = Im(conj(qᵢ) qⱼ) = (Bᵢ Aⱼ − Aᵢ Bⱼ) t⁵/12 + O(t⁶)

The nonlinear force on an empty receiving surface starts at order t² and must cross one more bond to its core. Its effect starts at order t⁴ there. A later source correction requires two bonds to reach that same core. Only h A enters through order three, and it cancels in the antisymmetric current.

Using the engine matrix, the three coefficients in outward order on (+X,+Y,+Z) are −0.000227385, −0.000766441 and −0.000283434. On (+X,−Y,−Z) they are +0.000155976, +0.000038190 and +0.000913596. Thus both winding signs occur locally for sufficiently small positive t. The leading currents are tiny. Direct stepping at t = 0.0001 agrees with all twelve predicted coefficients within 3 × 10⁻¹⁰ after division by t⁵, at both g = 0 and g = 1.

## Finite-window audit

With g = 1, samples every 0.02 through 8, and edge threshold 10⁻⁸, port 1 first registers at t = 0.74. Faces 4 and 5 in [time33.js](time33.js) carry outward signs + and −. This first detected sample is different from the analytic onset. The frame counts are 0, 0, 229, 229, 229 in engine cell order. Coexisting faces can contribute more than once per frame to individual face totals.

Exchanging labels 2 and 3 reflects Y and Z, exchanges ports 2 and 3 and replaces the source by A013, A032, A021, the opposite Pascal orientation. The reflected field agrees after the spatial permutation to below 10⁻¹² on all core amplitudes and samples. Reflection reverses the outward orientation of corresponding triangles. Run `node selection35.js` for moments, signs, coefficient checks, and per-face [negative, positive] sample counts. These are internal currents. They alone do not establish a path around the three cells or a gravitational source.
