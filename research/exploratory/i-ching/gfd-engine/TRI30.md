# What turns after a single triangle lights up?

**Six local loops carry current around TetA at model time 3.28.** Three have discrete phase winding +2 and three have winding −2. The twelve-edge TIME read is zero to numerical precision in both chambers.

Start the [resolved engine](engine.js) with real amplitude $\sqrt6$ at A000 and zero elsewhere. Use one cell, zero depth term and unit contact strength. No phase differences are imposed. Scan times 0 through 8 in increments of 0.01.

## Measuring a loop

For each of the 34 mesh vertices in each chamber, join the incident triangles in surface order. Orient each polygon outwards, choosing the next center $q_j$ from center $q_i$ so that $p\cdot((q_i-p)\times(q_j-p))>0$ at the vertex $p$. The 68 polygons use every within-chamber surface link once in each direction. This excludes links to the Origin and across chambers.

Sum the engine currents $J_{ij}=-2H_{ij}\operatorname{Im}(\bar z_i z_j)$ around each polygon. A large sum can include backflow. To count a directed loop require all currents to have the same sign and magnitude above $10^{-8}$. Independently sum principal phase differences $\arg(\bar z_i z_j)$ and divide by $2\pi$ to measure discrete winding. Skip winding if any tile power falls below or equals $10^{-9}$ or a phase step comes within $10^{-7}$ radians of the branch cut.

On TetA the loop around $(-1,-1/2,1/2)$ visits zero-based indices 12, 15, 31, 29, 30, 14 and closes at 12. At 3.28 the six currents are 0.017562, 0.020099, 0.024669, 0.134043, 0.075308 and 0.044067. The minimum tile power is 0.003128 and the closest phase step is 0.5044 radians from the cut. The directed winding +2 persists at all 143 sampled instants from 2.90 through 4.32. These are sampled endpoints.

| Launch at power six | Contact | Directed loops at 3.28 | Selected loop sum at 3.28 | Largest absolute TIME sum across both chambers and all samples |
| --- | --- | --- | --- | --- |
| A000 | 1 | 6 | 0.315750 | $7.64\times10^{-16}$ or less |
| A000 | 0 | 12 | 0.312769 | $5.56\times10^{-16}$ or less |
| Scalar Origin | 1 | 0 | below $10^{-14}$ in magnitude | $7.85\times10^{-16}$ or less |

Reflecting $y$ and $z$ fixes A000 and the evolution law while reversing the orientation of every mapped polygon. Reflected loop sums cancel within $4.2\times10^{-15}$ across the native scan. The TIME loop is mapped to itself with orientation reversed. This explains why its sum vanishes. The linear control also develops directed loops. Contact changes their timing and number. The evidence supports transient local circulation with mirror partners. Vortex stability and a preferred global handedness remain unestablished.

Run `node tri30.js` for the engine checks and `../scratch/close29/tri30.json`. Replacing each engine step by two half steps changes the 36 directed currents at 3.28 by less than $10^{-14}$ and preserves the sampled interval. Native power drift stays below $6\times10^{-14}$ and energy drift below $2.5\times10^{-11}$.
