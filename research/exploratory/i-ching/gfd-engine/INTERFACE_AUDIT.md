# Independent check of the two-cell interface

The [Flower construction, section 4](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/UNIFIED_HADAMARD_FIELD_DYNAMICS.md) fixes the four parent assignments. For a bond in direction $s_i$, the source sends the three TetA laterals $(f=j,c=i)$ for $j\ne i$ and the TetB base $(f=i,c=i)$. The receiver faces back with A and B exchanged. The new child assignment in [UNFOLDING.md](UNFOLDING.md) assumes piecewise similarity and agreement along the three base edges.

## Exact geometry and the routing choice

A grid of 12 equal subdivisions per side contains 144 elementary triangles. Both sections and every child boundary follow this grid, since the child spacing is $1/4$ and inversion sends a barycentric coordinate $x$ to $2/3-x$. Classifying each elementary triangle by its centroid therefore gives the exact overlap through integer counts. The sections share 96 triangles. Divide the counts by 36 per parent or 9 per child to obtain $W$ or $R$.

All four ports give 49 positive child overlaps and three zero rows. The remaining principal minor of $9R$ has determinant 10,201,788, so $R$ has rank 13. Averaging each four-by-four block by summing and dividing by four recovers $W$. The audit also refolds each triangle into its physical location and checks hinge endpoints and midpoints.

**Why the cuts matter.** Each lateral apex unfolds to a distinct corner. One continuous map on the uncut surface cannot send that common physical vertex to all three corners. Along the three retained base edges, the endpoint positions force the child permutation $(i\,j)(k\,l)$, equivalently $u\mapsto u\oplus i\oplus j$. Dropping pointwise agreement permits $(i\,j)$ alone. Both choices respect all 24 simultaneous relabelings and recover the same parent matrix. They have the same multiset of entries, yet 36 labeled weights differ, by up to $2/3$. For port 0 the area weights are

| Sender | Receiver | Shared edge fixed | Endpoints exchanged |
|---|---|---:|---:|
| A · 102 | B · 201 | 2/3 | 0 |
| A · 102 | B · 302 | 0 | 2/3 |

Thus the edge condition makes a testable choice. A physical law selecting this condition remains open.

## A signed input that distinguishes the models

Prepare **Opposite chambers** in cell 0 of a pair, with unit coupling, zero bias, phase and optional terms. The port restriction $w$ of the signed pattern has six entries of magnitude one and zero mean on each parent. Exact counting gives $Rw=-2w/3$. The actual incident amplitude is $w/2$, so the receiving cell's squared norm grows initially as

$$
P_1(t)=\kappa^2\|Rw/2\|^2t^2+O(t^4)=\tfrac23\kappa^2t^2+O(t^4).
$$

The odd powers vanish by time reversal for this real input. At time 1 all four orientations give $P_1=0.4215376167$, or **3.51281%** of total power 12. Under uniform coupling the signed orbit stays confined because every parent mean vanishes. The independent bridge input gives coefficient $17\kappa^2/81$ for resolved coupling.

## Reproduction and numerical limits

Run `python -B interface_audit.py` with Node, Python 3.10+, NumPy and SciPy. The script checks every directed link and the full sparse Hamiltonian. It compares seeded complex trajectories through time 0.625 with SciPy exponential action and DOP853. The accompanying `audit_physics.py` retains the uniform baseline.

In this run the largest linear amplitude discrepancy was below $10^{-15}$. For 17 nonlinear cells it was $8.73\times10^{-13}$. Cellwise flux balance residuals were below $2\times10^{-15}$. A port 2 test initially gave a maximum amplitude discrepancy of $2.61\times10^{-10}$ as a pair approached zero. Capping the nonlinear step at 1/120 reduced this to $4.26\times10^{-12}$ with energy drift $7.94\times10^{-12}$. With output intervals of $1/256$, the final discrepancy fell below $10^{-14}$ and the energy drift below $5\times10^{-14}$. For precision work, repeat with shorter intervals and compare observables.
