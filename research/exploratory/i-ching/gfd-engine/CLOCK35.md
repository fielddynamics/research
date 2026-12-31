# Do three synchronized neighbors set one parent clock?

**The three neighbors pulse together. Their common pulse does not set a shared rate for the center's two timers.** Enabling their internal core bonds moves the second central B peak earlier and the second central core peak later. Cutting those bonds eliminates the neighbor core currents while preserving synchrony of their core powers.

## Three distinct event records

Launch the [Study 34](SECTORS34.md) equal-phase TIME orbit A012, A031, A023 at total power 0.5625. Use five corner cells, with the center as the parent and cells 2, 3, 4 as the off-axis neighbors. The joint order-three rotation cycles these neighbors and their internal labels. It fixes the entire launch. Uniqueness therefore keeps the three core powers equal. Their largest sampled pairwise mismatch was below 10⁻¹⁷. The three copies give one symmetry-related signal.

Measure peaks of total power on the parent's chamber B, on its six core sites, and on the eighteen sites of the three neighbor cores combined. At each peak, the sum of currents into the selected sites switches from positive to negative. The sum includes every crossing of the set boundary. Internal flows cancel. These phase-independent events are possible registration marks. They do not establish a completed snapshot.

| Core and contact setting | Neighbor loop frames each | First joint peak | Second joint peak | Second parent B peak | Second parent core peak |
|---|---:|---:|---:|---:|---:|
| Full | 229/400 | 1.125809 | 1.887276 | 1.155243 | 1.246335 |
| Neighbor internal bonds cut | 0/400 | 1.098691 | 1.831378 | 1.155460 | 1.246026 |
| Contacts disabled | 222/400 | 0.649249 | 1.133201 | 1.152289 | 1.246717 |

The cut sets both directions of all twelve octahedral bonds in each off-axis cell to zero, preserving diagonal energies, corner couplings and intercell links. All else is identical. It changes the core spectrum as well as the currents. It is not an isolated change of handedness. From cut to full, the second peak moves by −0.000217 for B, +0.000309 for the parent core and +0.055899 for the three neighbor cores. A single constant rescaling of the cut times cannot reproduce this.

Through t = 8 the full run has 13 B peaks, 10 parent core peaks and 11 joint peaks. The standard deviations of successive intervals divided by their means are 36.7%, 27.0% and 34.8% respectively. At the .02 samples the mean [contact-sensitive phase rate](CLOCKS33.md) in the parent is 0.952512 with hopping and 0.952502 without. These are sampled means. The independent reference stays at 1. Turning off nonlinear contacts restores both rates to 1 despite the neighbor loops.

## Return check

Let u be the normalized initial state and P the projection onto the whole center cell. A return of the parent to its launch ray requires (P − uu†)z = 0, even if it loses some of its power. The minimum sampled norm of this residual divided by the initial norm was 0.62624 on [0.5, 8]. The maximum absolute normalized overlap of the full cluster with its launch was 0.45624.

For symmetric H, a speed bound in units of the launch norm is the maximum absolute row sum plus g r*/(1−r*), where r* = 0.75/√2 bounds every contact radius by conserved power. Both residual and overlap change by at most this bound times the distance to a sample. The .02 grid therefore costs at most 0.18320. This leaves a parent residual above 0.44 throughout that interval and excludes a full return within the numerical accuracy of the trajectories. The bound covers sampling gaps, without a rigorous integrator enclosure. It does not exclude a partial observable returning, or a later recurrence.

Run `node clock35.js`. The test bisects bracketed events on copies of the field and checks each power peak on both sides. Halving the sample spacing preserves all three peak counts in full and cut runs, changing second peak times by less than 10⁻⁷. Very short events may escape both grids. Sampled energy and power drift stayed below 10⁻⁹.
