# Can orientation averaging reveal a common clock?

**At the start of a tick the transfer rate is fixed by the chamber coupling, whatever the field. Later, the first peak can shift.** On the four-leaf relay, all sixteen words slow the average of twelve marked clocks. Every word also speeds up at least one of them. The average and the signed clock disagree by at least 249.7 parts per million.

## An exact constraint at the start of every tick

At any regular time $t$ launch a unit perturbation $v$ into B, with all other perturbation entries zero. Read the matching projection in A at elapsed time $h$. The [resolved cell](MODEL.md) has no contact pair spanning the two chambers. The derivative of the nonlinear contact force in A therefore vanishes on this initial perturbation. The first derivative of the A signal comes entirely from the fixed hopping block $H_{AB}$. The same statement holds for the orthogonal quadrature $iv$. Averaging the two projected powers gives

$$
P_v(t,h)=|v^\dagger H_{AB}v|^2 h^2+O(h^3).
$$

On the 24 signed Yang Hui tiles of the six-line I Ching register use $v=\chi/\sqrt{24}$ and then reverse both signs at one ordered contact $(c,u)$, $c\ne u$. There are twelve such marks. With $y=\sqrt{24}v$ and $M=18H_{AB}$, exact integer products $y^TMy$ give $-864$ for the signed clock and $-576$ for every marked clock. Dividing by $18\cdot24$ and squaring gives coefficients **4 and 16/9**, respectively, the same on every background as in vacuum.

Suppose one differentiable increasing clock $\tau$ alone changes every vacuum transfer curve to $P_v^{\mathrm{vac}}(\tau(t+h)-\tau(t))$. Its initial quadratic coefficient is multiplied by $\tau'(t)^2$. Both coefficients are nonzero, hence $\tau'(t)=1$ at every allowed start. Such a clock can add a constant offset only. This excludes a pure change of time for these entire curves with the original injection and readout. It leaves open a common component accompanied by changes in the transfer law, or a different clock made from collective modes.

## The full set of contact marks

Use the synchronized [four-leaf experiment](RELAY21.md), with all bonds intact. At time 10 start weak probes at site 13 on the 17-cell boundary. The [tangent integrator](observer19.py) continues to evolve the field during a tick. For each probe find the first power maximum $T$, then calculate $10^6(1-T_{\mathrm{vac}}/T)$ in ppm. Positive values indicate a later peak.

Calibrate each probe separately. The signed vacuum time is 0.778074. Marked vacuum times split into three groups near 0.775059, 0.777882 and 0.781273 because the boundary distinguishes orientations. Average the **twelve calibrated deficits** with equal weights. This is an average over the labels at a fixed site. The site and its surroundings are not rotated. The spread below is the population standard deviation across marks.

| Input | Signed | Mark mean | Spread | Fastest deficit | Slowest deficit |
|---|---:|---:|---:|---:|---:|
| 0000 | 127.76 | 532.90 | 328.30 | −130.41 | 1167.50 |
| 0001 | 61.03 | 371.75 | 564.36 | −526.61 | 1150.77 |
| 0011 | 9.86 | 259.58 | 823.90 | −985.54 | 1452.58 |
| 0100 | 134.31 | 548.07 | 325.15 | −113.28 | 1179.85 |
| 0101 | 64.87 | 382.96 | 565.88 | −462.68 | 1199.59 |
| 0110 | 67.41 | 385.68 | 582.87 | −564.29 | 1202.86 |
| 0111 | 13.97 | 269.21 | 834.11 | −989.31 | 1463.19 |
| 1100 | 141.56 | 563.74 | 309.34 | −93.77 | 1191.72 |
| 1101 | 71.95 | 397.35 | 578.30 | −497.07 | 1169.09 |
| 1111 | 18.94 | 279.49 | 841.03 | −960.10 | 1462.02 |

Reflection $(01)$ fixes site 13 and exchanges the bits within each pair simultaneously. It permutes the twelve marks and preserves the signed power. The ten rows above cover all sixteen words exactly. For 0001 even the best single constant deficit misses some probe by at least 838.69 ppm, half the range.

## Which information drives the variation?

For uniformly weighted words, decompose either scalar deficit $d(w)$ in the four-bit Walsh basis. The coefficient for mask $k$ is the mean of $d(w)(-1)^{\mathrm{wt}(k\,\mathrm{AND}\,w)}$. The sum of squared coefficients over all nonzero masks equals the variance across messages. Cells 11 and 12 carry the rightmost two bits and share a neighbor, site 3, with the clock site 13. Masks 1, 2 and 3 span the mean-zero functions of those two bits. Mask 15 is four-bit parity.

| Read | Mean over words (ppm) | Variance fraction from nearby pair | Fraction from parity | Odd minus even (ppm) |
|---|---:|---:|---:|---:|
| Signed | 70.32 | 99.108% | $6.96\times10^{-8}$ | −0.02264 |
| Mark mean | 396.61 | 99.160% | $1.68\times10^{-8}$ | −0.02589 |

The nearby pair alone predicts almost all message-dependent variation at this location and start time. The fractions exclude the mean. They measure statistical dependence in this ensemble, without identifying a propagation path. The tiny parity contrast includes nonlinearities of the peak measurement itself. It does not identify a gravitational source. A decomposition into a shared clock shift plus independent interactions would require an independent law fixing those interactions.

Run **OPENBLAS_NUM_THREADS=1 python -B clock22.py**. The audit checks the integer products, contact map, reflection and Walsh identities. A direct run of reflected word 0010 with a global phase rotation and tighter solver tolerances agrees with the predicted deficits within 0.001 ppm. Switching off the contact term for the tick recovers the vacuum deficit within the same tolerance. The three original probes reproduce the [Study 21 values](CLOCK21.md).
