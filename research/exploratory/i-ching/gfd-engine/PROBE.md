# Source–probe experiment

**Result.** The linear field passes the no-interaction test. The optional local vacancy response changes how a weak perturbation propagates. Its centroid acceleration can reverse sign when the launch phase changes. This experiment provides no evidence of a universal gravitational attraction.

## Existing GFD inputs and new observable

- [Study 11](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/origin-read/origin.py) distinguishes the scalar and three polar components of the Field Origin. Use a scalar launch at each site so that no polar direction is imposed.
- [Study 19](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer/refine.py) supplies the refined cell. The [resolved interface](UNFOLDING.md) uses its edge-preserving unfolding assumption. The cluster is open with 17 cells, 2,244 complex amplitudes, unit coupling and no depth term.
- The optional term uses [Study 22](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/aperture-source/source.py)'s vacancy law at full contrast sensitivity. Its placement on pairs in each refined chamber is a model choice described in [MODEL.md](MODEL.md). The experiment contains no prescribed source potential, attraction, loss or trap.

The new observable is a normalized centroid of the **change in complex amplitude** caused by a weak probe. Each cell's power is assigned to its origin, with all 132 local coordinates included. The units are cell-coordinate distance and model time.

## Protocol

Put the probe at cell 0. Launch the unit source on cell 1 at $(1,1,1)$ or cell 5 at $(0,2,2)$. Their initial distances are $\sqrt 3$ and $\sqrt 8$. Both source and probe evolve freely. Let $S$ be the source, $P$ the unit scalar probe, $F_t$ the full evolution and $p=e^{i\phi}P$ with $\phi=0$ or $\pi/2$. At $\epsilon=10^{-5}$ compute

$$
D_S(t)=\frac{F_t(S+\epsilon p)-F_t(S-\epsilon p)}{2\epsilon},
\qquad D_0(t)=F_t(\epsilon p)/\epsilon.
$$

The second formula uses global sign symmetry. For a linear Hamiltonian both fields are exactly equal by superposition. Subtracting powers alone leaves a cross term. The linear control displays half the difference of the two whole-field centroids alongside the isolated probe shift to show the size of that interference.

Project cell positions onto the unit vector toward the initial source to get $l_i$, repeated for all coordinates in each cell. For either response $z$ define

$$
n=\sum_i|z_i|^2,\qquad m=\sum_i l_i|z_i|^2,\qquad C=m/n.
$$

The measured shift is $C(D_S)-C(D_0)$. Positive values point toward the initial source. Its second time derivative is the reported axial acceleration. The response norm may vary even while each complete evolution conserves its own norm. The implementation differentiates both numerator and denominator,

$$
C'=(m'-Cn')/n,\qquad C''=(m''-Cn''-2C'n')/n.
$$

Velocities and accelerations of both underlying trajectories come from the instantaneous evolution equation. With $V=g r/(1-r)$, differentiate $Vz$ as $V\dot z+g\dot r z/(1-r)^2$. The derivative of the full pair force is zero at an empty pair. This avoids differencing noisy plotted samples.

## Measurements

The 41 samples span time 0 to 1. In the linear quadrature control, the mixed centroid changes by up to $1.25\times10^{-6}$ while the isolated shift remains below $2.2\times10^{-12}$ in the release run. At $g=1$ the following finite-probe measurements use raw units at time 1.

| Initial distance | Probe phase | Axial shift | Axial acceleration |
|---|---:|---:|---:|
| √3 | 0° | −6.14246 × 10⁻⁵ | −2.76540 × 10⁻³ |
| √3 | 90° | −6.96159 × 10⁻⁵ | +1.04725 × 10⁻³ |
| √8 | 0° | +2.71115 × 10⁻⁷ | −1.44971 × 10⁻⁵ |
| √8 | 90° | +1.70376 × 10⁻⁷ | −1.19578 × 10⁻⁵ |

The in-phase near acceleration times $3/8$ would predict $-1.03703\times10^{-3}$ at the outer site under simple instantaneous inverse-square rescaling. The outer response has much smaller magnitude. The near and outer sources also differ in graph distance, orientation and coordination. The first has four neighbors, the second only one. Removing the outer shell changes the near time-1 shift from approximately −6.14246 × 10⁻⁵ to −5.90678 × 10⁻⁵. Two such radii cannot determine a distance exponent. This is a test of a transient response and does not exclude other static or continuum models.

## Reproduction and validation

Run from the engine folder with Node, Python, SciPy and NumPy.

    node probe_test.js
    python -B probe_audit.py
    node -e "console.log(JSON.stringify(require('./probe').trace({source:5,quadrature:true})))"

- The Node tests check the linear null, a sign-sensitive mixed signal, zero response change at zero hopping, tetrahedral relabeling, sensitivity to the boundary and the sign reversal. Halving probe amplitude changed the in-phase shift by at most $1.32\times10^{-10}$ across the two distances. Halving the propagation interval changed it by at most $4.23\times10^{-12}$.
- The Python check reconstructs the cell from the GFD64 reference, finds links by displacement and counts port intersections using the independent integer-grid audit. SciPy DOP853 evolves the source and both infinitesimal directional derivatives together without a finite probe. The no-source centroid vanishes by tetrahedral symmetry. A five-point stencil on the independently computed centroid at spacing 0.00125 checks acceleration. Across the 40 positive times, both phases and both shells, maximum discrepancies against the finite-probe calculation were $1.91\times10^{-10}$ or less for shift and $1.8\times10^{-8}$ or less for acceleration. The outer response is more sensitive to probe strength.

A stronger follow-up would compare matched source sites in successively larger lattices, vary launch phase and source duration independently, and examine many radii before boundary returns. A physical comparison would also require an independently defined probe observable and calibration.
