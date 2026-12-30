# Must chamber transfer pass through the coupled TIME faces?

**The two TIME faces exchange power through the shared Origin. That route is sufficient for transfer and can be bypassed.** The unmodified cell also carries substantial direct chamber current, with opposite net flows on different groups of bonds. The evidence concerns the resolved [engine](engine.js) with a specific launch.

## Which links exist?

Following [MODEL](MODEL.md), TIME means face zero on each tetrahedron. Call the two sets of 16 tiles $A_T,B_T$ and the four Origin components $O$. Inspecting the sparse Hamiltonian with `Engine.weight` gives 96 direct A–B bonds. Each pair of unequal face labels has eight bonds of weight −2. Each pair of equal labels, including the two TIME faces, has **zero**. Address pairing by inversion does not add a hopping bond.

There is a two-step path. Each base child on face $f$ has Origin row $-(1,-S_f)/2$ in A and $-(1,S_f)/2$ in B, with $S_f$ a tetrahedral tip. The product through O is $(1-S_f\cdot S_h)/4$, hence −1/2 for equal labels and +1/2 otherwise. All four faces obey the same rule. The optional contact force is diagonal and does not move power between contact endpoints.

Launch only A000 with real amplitude $\sqrt6$ in one resolved cell at unit contact strength and zero depth penalty. B has zero first amplitude derivative at release. In its second derivative, separate the two-hop paths through other tiles and through O. For a unit input the two vectors of path weights have squared norms 48 and 4 with cross term +12. The launch touches no contact, so the leading B power is $6(48+4+12)t^4/4=96t^4$. The interference term already prevents adding the two isolated-route powers.

## Cut the paths and evolve again

Each test starts from the same field for its launch row. Delete both directions of each selected off-diagonal bond, retain the diagonal and contact law, and evolve afresh with `Engine.step`. Isolating a face removes its hopping connections to everything else. The two-face test retains only the two TIME faces and O as an accessible component. A111 is the symmetry-related central tile on face one, so both TIME faces can be isolated without stranding the launch.

| Launch and accessible routes | B power at 1 | B TIME power at 1 | B power at 4 |
|---|---:|---:|---:|
| A000 native | 2.240141 | 0.203313 | 2.848193 |
| A000 cut both TIME links to O | 2.062205 | 0.003284 | 1.388472 |
| A000 direct bonds only across chambers | 2.133988 | 0.001896 | 1.676903 |
| A000 through O only, all faces | 0.904396 | 0.170257 | 1.360778 |
| A000 two TIME faces and O only | 0.201623 | 0.201623 | 1.752729 |
| A000 isolate B TIME and O | 2.136000 | 0 | 1.326447 |
| A000 seal both routes | 0 | 0 | 0 |
| A111 native | 2.240141 | 0.678942 | 2.848193 |
| A111 isolate both TIME faces and O | 1.768142 | 0 | 2.279467 |

The paired route alone delivers nearly the native B TIME power at time 1. The other B faces account for most of the native B occupation then. Interventions change the subsequent motion, so individual cut values do not partition the native result.

## What actually flowed in the unmodified cell?

Integrate the live signed bond currents from 0 to 4. For the A000 launch, net A to O is 2.537934, including 2.435771 from A TIME. Net O to B is 2.499584, including 1.006385 to B TIME. O retains 0.038350. Net direct A to B is 0.348610, made up of +1.454514 from A TIME, +0.304482 into B TIME, and −1.410387 between the remaining faces. Summing direct and Origin inflow recovers the measured 2.848193 in B. A shared Origin mixes contributions, so these boundary currents do not identify a unique source for each outgoing component.

Both sampled TIME loop sums stay below $5\times10^{-16}$ in magnitude on the native A000 run. This launch transfers power without a resolved net circulation on those two loops. The result does not test whether a different circulating stationary state requires those faces, or establish a gravitational coupling.

Run `node throat30.js` to write `../scratch/close29/throat30.json`. The script checks the graph, powers and Simpson integrals of signed currents across chamber, Origin and B TIME boundaries. With step 1/480 the maximum continuity error is below $3\times10^{-10}$, the sampled power and energy drifts are below $3\times10^{-13}$ and the maximum sampled contact radius is below 0.479. Halving the interval from 1/240 changes the five saved B powers by less than $4\times10^{-14}$ across all nine runs. These dimensionless measurements use diagnostic matrix cuts in separate engine instances. The engine source is unchanged.
