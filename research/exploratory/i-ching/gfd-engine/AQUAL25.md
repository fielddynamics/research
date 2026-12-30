# Does the released phase field carry a constant flux?

**The outward flux changes sign between the cuts enclosing layers 0–1 and 0–2.** This occurs at time 4 and in averages over the first four time units. A static point source in a source-free exterior would give the same flux on every enclosing cut. Both unit-source controls pass that test.

## A trial potential

Add the [cropped vortex](THROAT25.md) at site zero of the [real carrier](GRAVITY24.md). Evolve the unforced perturbation $v$ using [field25](field25.py) geometry, with zero perturbation outside the ball. Project onto the local infinitesimal phase direction,

$$
\Phi_i=\frac{z_i^T\operatorname{Im} v_i}{z_i^T z_i},\qquad z_i^T z_i=3.
$$

For a small phase change $v_i\simeq i\theta_i z_i$ this reads $\theta_i$. Bond differences telescope on every loop by construction. Neither that identity nor the carrier's phase susceptibility derives a gravitational potential or a coupling to matter.

Use the four bond differences $d_{ij}=\Phi_j-\Phi_i$ at each site, including zero-valued exterior neighbors. In lattice coordinates the tetrahedral vectors satisfy $\sum_j e_{ij}e_{ij}^T=4I$. Thus $g_i^2=\tfrac14\sum_j d_{ij}^2$ reproduces the squared gradient on affine potentials. For a general field this norm also counts a common offset of the four differences. Set the drive scale to one and use

$$
F_{ij}=d_{ij}\frac{m(g_i)+m(g_j)}{2},\qquad
m(g)=\frac{g}{1+g}\quad\text{or}\quad m(g)=1.
$$

This symmetric discretization follows by taking the negative derivative of $2\sum_i\int_0^{g_i} s m(s)\,ds$ at an interior site. It tests the [AQUAL response](AQUAL23.md) as an assumed static law. It is separate from the engine's [perturbation power current and contact source](LAW25.md).

## Closed cuts

Sum $F_{ij}$ once per bond directed from inside to outside. Verify the same result by summing site divergences. For each control fix the last layer at zero and solve for unit divergence at the origin and zero elsewhere inside. The largest flux error across both laws and both depths is below $10^{-13}$.

At depth four (83 sites), the first three graph cuts coincide with spheres of squared radii 0, 3 and 8. The next complete sphere includes only some sites of layer three. All numbers are signed total flux in model units.

| Enclosed set | Bonds | Linear at 4 | AQUAL at 4 | Mean AQUAL flux | AQUAL flux of mean potential |
|---|---:|---:|---:|---:|---:|
| Site 0 | 4 | +0.0744933 | +1.107e−3 | +7.491e−4 | +6.581e−4 |
| Layers 0–1 | 12 | +0.0800519 | +6.276e−4 | +1.660e−4 | +1.145e−4 |
| Layers 0–2 | 36 | −0.0105494 | −2.077e−5 | −5.599e−6 | −2.953e−6 |
| Squared radius ≤ 11 | 36 | −0.0061590 | −8.619e−6 | −2.092e−6 | −1.071e−6 |
| Layers 0–3 | 60 | −0.0012829 | −1.993e−7 | −1.957e−8 | −5.523e−9 |

### Can changing the drive scale repair the signs?

At time 4 all twelve outward differences at cut 1 exceed 0.004 on both depths. At cut 2 the signs are mixed. Split each bond into two entries $c=d_{ij}/2$, one for each endpoint, and order these 72 entries by decreasing endpoint drive. Every prefix sum $P_k=\sum_{a\le k}c_a$ is negative. The largest is −0.00024495 at depth four and −0.00024799 at depth three. For any positive nondecreasing gain on positive drives, summation by parts gives

$$
\sum_{k=1}^{72} c_k m_k
= P_{72}m_{72}+\sum_{k=1}^{71}P_k(m_k-m_{k+1})<0.
$$

Thus **every positive choice of AQUAL drive scale** retains the opposite signs for this field and stencil at time 4. An overall sign convention would reverse both.

### Limits and reproduction

Means use trapezoidal weights on 65 samples from 0 through 4. Every other sample gives the same sign reversal in mean flux. Increasing depth from three to four changes each of the first three sampled flux histories by less than 0.1% of its own depth-four peak for both laws. The final two rows lack this boundary check.

These transient measurements reject a static identification with all source confined inside cut 1 on the tested snapshot and, at unit scale, for the reported averages. The perturbation is still evolving. Distributed sources, a later steady regime or another field reconstruction require separate tests. No probe acceleration follows from the flux alone.

Run `OPENBLAS_NUM_THREADS=1 python -B aqual25.py`. The JSON lists graph cuts first, then spheres in increasing squared radius. The DOP853 relative tolerance is $2\times10^{-9}$.
