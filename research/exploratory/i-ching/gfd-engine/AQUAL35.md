# Study 35 · Do the three neighbors produce a static exterior field?

**The clock signal propagates, but the two enclosing surfaces disagree on the inferred source.** Over model times 0–8, the outer surface carries 17.3% of the inner surface's mean AQUAL flux. Disabling the three neighboring cores' internal hopping changes each mean by less than 2%. A calibrated static source gives equal flux on both surfaces.

## Measurement

The center has the equal-phase TIME orbit of Study 34 with total amplitude 0.75. The 83-cell diamond uses the full 134 coordinates per cell. In the comparison run only the internal off-diagonal axial hoppings in cells 2, 3 and 4 are removed. The rest of those cells can still respond.

Use the Study 33 sensitive clock relative to the unit reference at each of three cyclically related pairs of local coordinates (6,54), (13,45), (11,27). For each pair take
\[
r=\sqrt{(|z_i|^2+|z_j|^2)/2},\quad N=1-\frac{gr}{2(1-r)},\quad
\phi=\frac13\sum_{k=1}^3\log N_k .
\]
This is a trial dimensionless potential. The rates stay positive. With contact coupling \(g=0\), the diagnostic vanishes identically by construction.

Use the [Study 23](AQUAL23.md) oscillator gain in the [Study 25](AQUAL25.md) graph stencil. For an outward edge, set
\[
d_{ij}=\phi_j-\phi_i,\quad s_i=\tfrac12\sqrt{\sum_{j\sim i}d_{ij}^2},\quad
F_{ij}=\tfrac12[\mu(s_i)+\mu(s_j)]d_{ij},\quad \mu(s)=s/(1+s).
\]
This constitutive assumption enters only the readout. Cut 1 encloses the center and four neighbors. Cut 2 adds the next layer. Both exclude edges touching the outermost layer. The code checks each signed flux sum against the enclosed graph divergence. A static vacuum between these cuts requires equal sums. A separate pinned-boundary solve with charge 1/3 on each of the three neighbors gives fluxes 0, 1, 1, 1 across all four cuts to within \(10^{-10}\).

| Time or control | Cut 1, 12 edges | Cut 2, 36 edges |
|---|---:|---:|
| 2 | 0.000201964 | 0.000014129 |
| 4 | 0.000980575 | 0.000150060 |
| 6 | 0.000483274 | 0.000193206 |
| 8 | 0.000413794 | 0.000386252 |
| Mean flux over 0–8 | 0.000801643 | 0.000138986 |
| Neighbor hopping disabled, mean | 0.000814829 | 0.000139867 |
| First clock alone, mean | 0.000879163 | 0.000172615 |
| Flux of mean potential | 0.000905245 | 0.000101497 |
| Mean flux of active minus disabled log potential | −4.3963e−7 | 4.0231e−8 |

The last row applies the nonlinear law to the difference field. Subtracting the two mean fluxes is a different operation. The small change in total flux cannot be attributed uniquely to circulation because the hopping intervention also changes transport.

At times 2 and 4, a stronger test survives changes to the gain. Expand the cut 1 minus cut 2 sum as a weighted sum of endpoint gains and sort by decreasing drive. The smallest cumulative coefficients are 0.001037 and 0.004118. Summation by parts therefore gives strictly positive flux difference for **any positive nondecreasing common gain** at these samples. At 6 and 8 the prefix signs mix and this argument is inconclusive.

## Checks and scope

Run `python aqual35.py` with SciPy, NumPy and Node. Use `--native` for the JavaScript integrator and `--depth 5` for 147 cells. DOP853 uses the engine's sparse matrix, initial state and contact list. At depth 4 its two active mean fluxes agree with the native evolution within \(10^{-12}\) absolute. Trapezoidal sampling at 1/16 and 1/8 changes each active mean by less than 0.2%. The deeper run gives 0.000801636, 0.000138809 and 0.000019342 across three interior cuts. The near agreement of the first two cuts at time 8 does not extend to the third.

These results disfavor a localized static AQUAL source for this clock choice and interval. They leave open a moving or distributed source, a later stationary regime, and other clock observables. Demonstrating gravity would also require an independently measured universal response to the potential.
