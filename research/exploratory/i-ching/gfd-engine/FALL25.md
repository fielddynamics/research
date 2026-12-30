# Do matched packets fall together around a stationary vacuum vortex?

At time 0.8 the [localized vortex](BOUND25.md) changes two matched packet accelerations in opposite directions. A quarter turn of both launches reverses both signs. Averaging packet power over launch phase reduces the difference, yet even the averaged centroids can have opposite excess accelerations near a zero crossing.

## Measurement

Solve for the stationary vortex $x$ at $\mu=10$ on each open diamond ball. In its rotating frame propagate the [reflected probes](PROBE25.md) flip 3 and flip 2 and their quarter turns using

$$
i\dot w=(H-\mu)w+DN(x)w.
$$

At a contact let $a$ be the two complex amplitudes of the vortex and $r=\|a\|/\sqrt 2$. The real derivative acting on the packet pair $b$ is

$$
DN(a)b=\frac{r b}{1-r}
+\frac{a\,\mathrm{Re}(a^\dagger b)}{2r(1-r)^2}
$$

for $r>0$, and zero at $r=0$. Apply the sparse real matrix exponential to the four launches. Apply its generator once and twice for the time derivatives. Form the [normalized centroid and its derivatives](PROBE25.md) along the outward axis $(0,2,2)/\sqrt8$. Subtract the corresponding acceleration in empty vacuum on the same finite ball. The two reflected packets agree in initial position and velocity at each phase. The vortex tail changes initial velocity by about $5\times10^{-7}$ between each launch and its vacuum reference.

The phase mixture averages power at each coordinate before forming the centroid. Real linearity gives $w_\theta=w_0\cos\theta+w_{90}\sin\theta$, so $(|w_0|^2+|w_{90}|^2)/2$ is the exact uniform average. Combine both mass and first moment and their derivatives before dividing. This weights each phase by its instantaneous tangent power.

## Excess acceleration on 83 cells

| Time | Launch | Flip 3 | Flip 2 |
|---|---|---:|---:|
| 0.8 | Original | −0.131974 | +0.637332 |
| 0.8 | Quarter turn | +0.581353 | −0.241075 |
| 0.8 | Mixture | +0.224957 | +0.201596 |
| 1.697 | Mixture | +0.051379 | −0.031241 |

Positive means outward. The last time was selected near the sign change seen around 1.7 on 41 cells. A scan in steps of 0.001 from 1.695 through 1.700 resolves the crossing.

Both depths give opposite mixed excess signs at 1.696, 1.697 and 1.698. At 1.697 both raw accelerations are outward, +0.243864 and +0.161245, bracketing the shared vacuum value +0.192485. At 0.8 even the raw original accelerations have different signs, −0.099131 and +0.670175.

Over the whole interval from 0 to 2, subtract the initial excess velocity from the final excess velocity to integrate the excess acceleration.

| Launch | Flip 3 | Flip 2 |
|---|---:|---:|
| Original | −0.234212 | −0.271352 |
| Quarter turn | −0.280479 | −0.224493 |
| Mixture | −0.257348 | −0.247847 |

All six changes are inward. The mixed difference is −0.009501 on 83 cells and −0.009499 on 41. These short, deformable packets acquire different centroid responses from identical vacuum trajectories. This rules out an identical response for these launches. A common far-field law for a restricted band or a long-time average remains open.

## Checks

Run `OPENBLAS_NUM_THREADS=1 python -B fall25.py`. The largest stationary residual is below $3\times10^{-14}$. The vacuum runs agree in position, velocity, power and acceleration within $2\times10^{-14}$. A centered difference of the full native force at launch with step $10^{-7}$ checks the generator within $2\times10^{-9}$. A five-point derivative of excess velocity at 1.697 checks the analytic acceleration within $4\times10^{-9}$. Across all samples and probes the largest absolute change in excess acceleration falls from 0.165 or less between 17 and 41 cells to below 0.000569 between 41 and 83.
