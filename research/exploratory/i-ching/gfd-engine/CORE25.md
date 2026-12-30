# Can an hourglass core generate gravity?

**We found a localized vortex with a steady current through the Origin. When released onto a real background it produces a substantial local phase response. The experiments do not establish a sustained isolated source or universal acceleration.** Probes can respond in opposite directions even when they have identical motion without the core.

Open **GFD-Hourglass.html** to compare the source, boundary flow, acceleration and AQUAL tests. In the full Field Lab choose **Experiments → Hourglass core** to run a release directly in the browser and export eight comparisons. All quantities are in model units.

## What we tested

The [hourglass lemma](https://github.com/fielddynamics/research/blob/main/research/vortex-hourglass/LEMMA.md) motivates separating swirl, passage through a throat and angular rates. We use the twelve-edge TIME loop for swirl and the four Field Origin coordinates for the throat. Direct A–B bonds and paths through other cells remain active. This is a proposed mapping to the discrete model. The simulation does not derive a continuum hourglass shape.

Each chamber retains 16 subchannels on four faces. Pair corresponding lines of two trigrams to obtain the four-valued digits $c,u,k$ and set $f=c\oplus u\oplus k$. The [reflected Yang Hui test](UNIFICATION.md) selects 24 distinct-digit addresses at multiplicity 105. The alternating sign $\chi=\varepsilon_{cukf}$ supplies the probe pattern. The two chambers plus four Origin components give 132 complex amplitudes per cell.

The six calculations share these addresses, contacts and resolved diamond interfaces.

| Test | Finding |
|---|---|
| [Release a single site](THROAT25.md) | Cropping and rescaling a periodic vortex loses its original directed loop by 0.01 in vacuum. The outlet reverses near 0.014975. |
| [Solve for the neighboring tail](BOUND25.md) | A localized stationary vacuum solution exists with winding −5. It circulates through the Origin while its net outward power flux vanishes. |
| [Account for the boundary](LAW25.md) | For bounded local perturbation power, a persistent mean phase source requires compensating mean perturbation flux. A clamped test realizes this balance. |
| [Test the AQUAL geometry](AQUAL25.md) | The proposed phase potential gives opposite flux signs on successive cuts, even when the scale in the gain function is changed. |
| [Release on a carrier](PROBE25.md) | The same background produces opposite acceleration changes for reflected probes whose carrier-only trajectories agree. |
| [Keep the vacuum core stationary](FALL25.md) | Differences persist after averaging over launch phase. Over time 0–2 the two averaged velocity changes are both inward and differ by 0.00950. |

## Three preparations distinguish circulation from a source

1. **Rescaled site.** The [periodic TIME vortex](VORTEX17.md) has frequency 10. Take its central site, fix the phase at the first anchor, and rescale to the [Study 24 oscillator](STATE24.md) power 0.5268176211. Equal-power controls use conjugation, a quarter turn, the resolved Study 24 rotor and the signed Pascal shell. The last two preparations also produce a transient phase response.
2. **Stationary vacuum vortex.** Solve the complete, unforced equations on an open diamond. At frequency 10 the power is 4.93838471. About 99.95% is at the center. Through-flow is $2.7930\times10^{-5}$. Across the central boundary, chamber A carries $-3.5575\times10^{-4}$ outward and chamber B carries the opposite amount. For the separately checked frequency 30 case the accompanying fixed-point argument extends to the infinite lattice. The frequency 10 results are numerical. Neither existence result establishes dynamical stability or spontaneous preparation.
3. **Full profile on the carrier.** Use the complete frequency 10 vacuum solution as a perturbation of the real periodic field from [Study 24](GRAVITY24.md). This changes the contact forces, so we integrate the combined state freely. The stationary solution is no longer imposed. Both power and shape differ from the rescaled site. The comparison cannot assign a change solely to the neighboring tail.

## A local source must have a budget

Let $z$ be the real periodic background with power 6 per primitive pair and frequency $\mu=-9.56692812$. Set the exterior perturbation to zero. This holds the surrounding carrier fixed at the computational boundary. The interior evolves by

$$
i\dot v=(H-\mu)v+N(z+v)-N(z).
$$

For the region through graph layer $R$, write $Q_R=\sum_R |v|^2$ for perturbation power, $S_R$ for the nonlinear phase projection and $J_R$ for net outward perturbation current. The code evaluates contacts and crossing bonds separately. For a time interval $[t_1,t_2]$ the exact local identity is

$$
Q_R(t_2)-Q_R(t_1)+\int_{t_1}^{t_2}J_R\,dt+2\int_{t_1}^{t_2}S_R\,dt=0.
$$

The sign of $S_R$ is fixed by the phase convention. It has no established conversion to mass or attraction. A region can lose power through transport with negligible source, or maintain a nonzero source by drawing on an exterior. With neighbors actively held at $v=(0.1+0.2i)z$, the center sustains $S=+0.00549585$ with $J=-0.01099170$. The control checks sensitivity to a real steady balance. It depends on the imposed neighboring amplitudes.

### Successive time windows

The entries give the **mean source in the central cell** for disjoint windows. Integration covers all contacts of every cell and every graph cut, including shells with loops.

| Initial perturbation | Cells | 0–12 | 12–24 | 24–36 |
|---|---:|---:|---:|---:|
| Rescaled site | 363 | −0.00044226 | −0.00004795 | +0.00002044 |
| Full profile | 41 | −0.071797 | −0.018323 | −0.025446 |
| Full profile | 147 | −0.071791 | −0.021567 | −0.000060 |
| Full profile | 239 | −0.071791 | −0.021570 | +0.002103 |

On 147 cells through time 12 the core perturbation power rises by 0.62624 while 1.09673 flows outward. The measured integrated phase source is −0.86149. A current meter alone would miss the change in storage. On 41 cells the full-profile mean changes sign over 36–48 and again over 60–72. On 239 cells the mean in 24–36 has reversed sign. The late values depend on the boundary. Across all reported regional runs the largest absolute balance error was below $2.5\times10^{-7}$. These runs distinguish a large transient from evidence for a steady, boundary-independent source. They cannot settle the infinite-time limit.

## What the probes actually measure

For each tangent packet $w$ measure the projection of its normalized power centroid along the initial outward axis. Use

$$
X=\frac{\sum_i x_i |w_i|^2}{\sum_i|w_i|^2},
\qquad
\Delta a=\ddot X_{\mathrm{with\ core}}-\ddot X_{\mathrm{control}} .
$$

A positive sign is an outward **change** in acceleration. The packet may still be moving inward. These are field excitations. No test-particle law is supplied. Reflection exchanges the two chosen channels 3 and 2. Without the core the carrier trajectories agree within $1.6\times10^{-14}$ on the sampled grid. A common acceleration model should give equal shifts for these matched preparations.

### Full profile and carrier together

The same launch used in the source budget is tested with [full25.py](full25.py) on 41 and 83 cells. The initial velocity along the axis on 83 cells is −0.23570247 for both original probes and −0.23570205 after a quarter turn. Each differs from its carrier reference by about $2.1\times10^{-7}$ because the vortex tail already reaches the packet. The reflected partners agree at each phase.

| Time | Flip 3 | Flip 2 | Flip 3 at 90° | Flip 2 at 90° |
|---|---:|---:|---:|---:|
| 0.4 | −2.26968 | −2.19741 | −2.03969 | −2.09091 |
| 0.7 | −0.50090 | +0.22681 | +0.53177 | −0.51514 |
| 0.8 | +2.41351 | +3.02310 | +2.92711 | +1.87290 |
| Integrated 0–1 | −0.43071 | −0.47348 | −0.36017 | −0.34987 |

All four changes are inward at each sampled tenth through time 0.6. At 0.7 the changes split by sign and at 0.8 all are outward. The final row is the change in excess velocity between the endpoints. All four integrals are inward and the values differ. This is a measurable common tendency over one interval. A probe-independent acceleration law would need to explain the reversals, spread and sensitivity to phase.

The stationary vacuum comparison removes time variation of the background density. Averaging both power and first moment over all probe launch phases still gives different accelerations. The opposite signs near 1.697 in the [vacuum study](FALL25.md) were located by scanning and then checked on the larger graph. The integrated difference uses the full interval, independently of this selected crossing.

## What would count as gravity?

The [oscillator and AQUAL derivation](AQUAL23.md) identifies the same scalar response at a matched conjugate drive. Using this in a spatial equation still requires an identified potential and source coupling. We tested the [phase projection](AQUAL25.md) of the rescaled release. Its potential differences telescope by construction, improving on the previous chamber-contrast read. At time 4 the outward AQUAL flux through the five-cell boundary is $+6.2763\times10^{-4}$ and through the seventeen-cell boundary is $-2.0768\times10^{-5}$. The sign reversal is independent of the positive drive scale for this discrete gain rule. A calibrated unit source recovers one on both cuts. The dynamic field need not solve a static equation at this time.

A stronger gravity claim would require a stationary or averaged field with the same enclosed source outside the core over a growing range of radii, and a common acceleration for probes after controlling for dispersion and phase. Test the far field with progressively broader packets in the same low-frequency band, increasing the boundary radius independently of the observation time. A universal component mixed with contact interactions remains possible. The current results do not determine $G$, $a_0$ or a universal redshift.

## Reproduce and audit

Run from the engine source directory with NumPy, SciPy, SymPy and Node installed. The larger solves can take several minutes.

    export OPENBLAS_NUM_THREADS=1
    python -B core25_data.py
    python -B team25_data.py
    python -B bound25.py
    node core25_test.js
    python -B bundle.py
    node experiments.js --check

The two data programs recompute the curves by default. Append --write to replace the saved results. The release includes the individual run files in evidence. Passing --from-runs evidence checks assembly against these stored trials without repeating all integrations. The integer certificate requires assertions enabled. Use python -B core25_browser_test.py and python -B research_browser_test.py with Playwright and Chromium for the browser checks.

The solver compares production force differences with the independently evaluated local balance. The full-profile acceleration estimates use analytic derivatives checked against a five-point velocity stencil, depth variation and opposite finite launches of strength $10^{-5}$. Their respective maximum differences on the tested grids were $2.9\times10^{-6}$, $1.88\times10^{-4}$ and $1.71\times10^{-6}$. The last check uses 17 cells at times 0.4 and 0.7. See each chapter for the corresponding control conditions. All field and probe results describe the specified GFD model.
