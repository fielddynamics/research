# Does registration produce an hourglass vortex?

**The four-leaf launch produces brief, directed TIME loops at the center.** At time 11.45 the word 0011 produces winding $+3$ in chamber B, with current sum $+0.03516684$ and weakest edge magnitude $0.00039696$. Swapping the two branches to 1100 reverses all these currents up to reflection. Both words have even parity. Neither launch imposes a rotating phase.

## A selection rule for the center

Use the [I Ching bit pairing and Chinese Pascal support](UNIFICATION.md) to launch the 24 signed tiles. The permutation $U=(23)$ fixes face zero and reverses the [TIME loop](SWIRL.md) in each chamber. In the two-input experiment it fixes the source positions and the marked digits 0 and 1. It negates the sign of every occupied address, for any relative source phase. The Hamiltonian and contact law commute with this reflection, so uniqueness gives $Uz(t)=-z(t)$ throughout the regular evolution.

At the center every bond current is unchanged by the common minus sign, while the loop reverses. Consequently the oriented sum vanishes exactly. The loop has two fixed vertices, indices 4 and 1 within each chamber, whose amplitudes must vanish. The winding there is undefined. The scalar and $x$ components of the Origin vanish and the other two are equal and opposite.

With four leaves the same reflection exchanges the two pairs of input bits. Writing $R$ for the oriented current sum gives $R(abcd)=-R(cdab)$. The exact cancellation now applies to identical branches. The field retains orientation information beyond the parity answer. A uniform average over all words still cancels. At time 10.15 words 1011 and 1110 also produce opposite windings in A, demonstrating circulation for odd inputs too.

## Measuring a transient

For the twelve ordered edges of each TIME loop, measure

$$
J_{ij}=-2 H_{ij}\operatorname{Im}(\bar z_i z_j),\qquad
W=\frac{1}{2\pi}\sum_{ij}\arg(\bar z_i z_j).
$$

Require every current magnitude above $10^{-10}$ to report a resolved winding. For a directed loop also require all twelve currents of one sign. A nonzero winding alone allows internal counterflow. The following windows give the first and last **sample** of each directed run over $0\le t\le12$ on the two-input grid with spacing 0.01.

| Relative phase | Site | Word | Chamber | Samples | Winding |
|---|---:|---|---|---|---:|
| 0 | 3 | 01 | A | 8.97–8.98 | +3 |
| 0 | 13 | 11 | B | 11.56–11.57 | +2 |
| $\pi/2$ | 3 | 00 | A | 8.98–9.13 | +3 |
| $\pi/2$ | 3 | 01 | A | 10.60–10.64 | +3 |
| $\pi/2$ | 13 | 10 | A | 10.30–10.32 | −3 |

The coarser 0.05 grid misses both in-phase runs. On the four-leaf grid with spacing 0.05 there are 20 directed center samples across both chambers and all 16 words. Neither grid establishes precise durations or completeness between samples. The [stationary carrier](VORTEX17.md) provides a positive control with a different winding.

## Separating circulation from exchange

Use the three polar Origin components $o$ as the [candidate throat](THROAT18.md). With chamber flux $J_A=-2\operatorname{Im}(z_A^\dagger H_{Ao}o)$ and likewise for B,

$$
\frac{d}{dt}\|o\|^2=J_A+J_B,\qquad J_{\mathrm{exchange}}=(J_A-J_B)/2.
$$

Opposite flux signs indicate simultaneous entry and exit. An exchange imbalance alone can also occur during filling. For in-phase 01 at the center the signs oppose on 908 of 1201 samples and the imbalance changes sign 24 times after excluding values below the current floor. All this occurs with zero net TIME circulation. At site 13 at time 10 the two fluxes are $-0.00026406$ and $+0.00022155$, while the [three clocks](CLOCK21.md) disagree. These are internal power currents. Deriving a spatial hourglass velocity field or a universal clock rate would require an additional relation.

Run **OPENBLAS_NUM_THREADS=1 python -B vortex21.py**. The audit checks the symmetry on the lattice, verifies polar continuity against the equations of motion, recovers both signs of the prepared stationary vortex, and repeats the directed samples at two solver tolerances.
