# Can a local exchange clock measure a lapse?

A weak signed transfer peaks later near an unforced [localized field](PERSISTENT.md) than in a separate vacuum run. This is a measurable delay. Its size depends on the launch phase relative to the source, even with only one source and a fixed measurement site.

## Define the clock before looking at the result

Use the stationary real profile $z$ of frequency 48 on an open diamond ball with unit resolved links, unit contact strength and zero depth penalty. Put $s=\chi/\sqrt{24}$, where the alternating Yang Hui words in the six-line register give the two opposite entries on each active contact. At site $j$ prepare the infinitesimal perturbation $w_j=e^{i\theta}s_{B,j}$, with zero amplitude elsewhere. In the frame rotating with the source, split the perturbation into real quadratures $a,b$ and evolve

$$
\dot a=Bb,\qquad \dot b=-Aa .
$$

Here $B=H+F-48I$, $F$ contains the native contact shifts, and $A=B+D$ includes the radial derivative of the contact force at the stationary profile. The receiver measures

$$
P_j(t)=|s_{A,j}^T(a+ib)|^2,\qquad
N_j^{\mathrm{peak}}=\frac{T_j^{\mathrm{vacuum}}}{T_j^{\mathrm{loaded}}}.
$$

$T_j$ is the first positive time when $\dot P_j$ changes from positive to negative. The vacuum comparison uses the identical finite graph, site, read and injection, with both linearized operators equal to $H$ in the lab frame. A change of rotating frame leaves $P_j$ invariant. Peak power is measured in units of initial perturbation power. Coupling to neighbors prevents interpreting a partial peak as a completed registration. The rate ratio asks what lapse one would infer **if** the clock changed by pure time rescaling.

## Near and far measurements

The source is at site zero. Site 1 has position $(1,1,1)$, and site 5 has position $(0,2,2)$. The same sites and orientation enter the [motion test](MOTION18.md).

| 17-cell graph | Vacuum peak time | Loaded peak time | Rate ratio | Loaded peak power |
|---|---:|---:|---:|---:|
| Site 1, phase 0 | 0.756350535 | 0.756568155 | 0.999712360 | 0.915592 |
| Site 1, phase $\pi/2$ | 0.756350535 | 0.756578926 | 0.999698127 | 0.915610 |
| Site 5, phase 0 | 0.778073508 | 0.778073525 | 0.999999978 | 0.978052 |
| Site 5, phase $\pi/2$ | 0.778073508 | 0.778073525 | 0.999999978 | 0.978052 |

The rate deficit at site 1 varies from about 281 to 309 parts per million among 13 sampled phases. The two quadrature solutions suffice for the sweep because the tangent evolution is real linear. Changing the launch phase leaves the vacuum power curve unchanged. The nonzero difference $A-B$ permits the loaded curve to depend on phase. A sign reversal of the probe gives the same peak because $P_j$ is quadratic.

Moving the boundary from 17 to 41 and 83 cells changes site 5's **vacuum** peak from about 0.77807 to 0.75635. That is why each comparison needs its own vacuum calibration. The site 1 phase-zero deficit remains within 0.01 parts per million of its original value. The tiny site 5 deficit changes from 0.022 to about 0.019 parts per million. Two radii do not determine a radial law.

## Controls

The local perturbation can overlap the small stationary tail. An additional control launches $(s_{B,1}-s_{B,2})e^{i\theta}/\sqrt2$ on two symmetry-related sites and reads the first. Its complex overlap with $z$ vanishes. Both the power variation $2\operatorname{Re}(z^\dagger w)$ and first-order energy variation $2\mu\operatorname{Re}(z^\dagger w)$ therefore vanish. The ratios are 0.999356756 and 0.999357725 at phases zero and $\pi/2$. The phase sensitivity survives.

Run **OPENBLAS_NUM_THREADS=1 python -B lapse18.py**. The code brackets the first peak at 0.002 intervals and solves the derivative root on the interpolated trajectory. It checks a tenfold tighter tolerance, larger graphs and a nonlinear JavaScript comparison. That independent check evolves $z\pm10^{-5}s_{B,1}$, differences the complex fields, then fits a quadratic to three receiver powers spaced by 0.0001 around the predicted peak. The measured time agrees within $5\times10^{-7}$.

The phase-dependent correction rules out attributing the entire observed delay to a common local lapse acting on an otherwise unaltered receiver. This test cannot isolate a smaller common effect from ordinary interactions or establish physical proper time.

## Remove the phase choice altogether

There is a stronger local comparison. At site 1 reverse both signs on just one ordered contact of the 24-word launch. Match the receiver to the same altered pattern in A. Repeat for all 12 contacts. This preserves the initial tile powers, opposite-pair structure and vacuum linear energy. For each clock use its own vacuum peak. If $c(t)$ and $d(t)$ are the readings for real and imaginary launches, the exact phase-averaged power is

$$
\overline P(t)=\frac{1}{2\pi}\int_0^{2\pi}|c(t)\cos\theta+d(t)\sin\theta|^2\,d\theta
=\frac{|c(t)|^2+|d(t)|^2}{2}.
$$

Time the first peak of this average. Averaging individual peak times would define a different experiment. For the following table a positive rate deficit means slower than vacuum.

| Pair reversed | Count | Vacuum time | Loaded time | Loaded peak | Deficit (ppm) |
|---|---:|---:|---:|---:|---:|
| None | 1 | 0.756350535 | 0.756573543 | 0.915601 | 294.761 |
| $(0,j)$ | 3 | 0.755411499 | 0.755334137 | 0.401068 | −102.422 |
| $(i,0)$ | 3 | 0.755411513 | 0.755932007 | 0.400997 | 688.546 |
| $(i,j)$ both nonzero | 6 | 0.755411509 | 0.755647309 | 0.401040 | 312.051 |

All ordered pairs have distinct indices. The bond to the near site uses port 0. Permutations of labels 1, 2, 3 preserve the bond and split the twelve pairs into orbits of sizes 3, 3 and 6. Under the generating reflections the stationary signed field changes sign. Its two tangent operators remain invariant. Transforming the launch and the read by the same reflection preserves the projected power, so clocks within one orbit agree. Interchanging which slot carries zero changes the orbit.

**The direction of the rate shift can reverse after phase averaging.** The 12 vacuum times span less than $2\times10^{-8}$ model units. On 41 cells the three representative vacuum times agree to $10^{-11}$ and the loaded deficits remain within 0.01 ppm of the 17-cell values. This large change at almost identical vacuum timing points to sensitivity to the internal orientation of a probe. An earlier partial peak need not carry information faster.

Run **OPENBLAS_NUM_THREADS=1 python -B orientation18.py**. The audit checks both symmetry generators, sweeps all 12 contacts and repeats one representative per orbit and the unmarked clock with tighter tolerances and a larger graph. The nonlinear engine checks the phase-averaged peaks using opposite weak launches in each quadrature. The viewer uses orientation18.js generated by the same script with the --write flag.
