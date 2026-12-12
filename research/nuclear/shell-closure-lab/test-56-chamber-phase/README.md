# Test 56 · Which quarter turn is stationary?

**Completed · Conditional model comparison with a known mass residual**

## Hypothesis

The BBP endpoint coefficient ratio $(1+i)/(1-i)=i$ could describe a relative quarter turn between chambers. [Test 54](../test-54-bbp-core/) does not assign it to the chambers. Here that assignment is an explicit trial. [Test 55](../test-55-native-settlement/) varied phases between axes instead.

## Method and observations

Multiply chamber B of an even unit state by $e^{i\delta}$, keeping its profile equal to A's. Because $GC$ is Hermitian the interchamber matrix element of the identical profiles is real before the phase shift. Therefore $u(\delta)=u(0)\cos\delta$. At quadrature $u=g_t=0$. The two copies follow the same uncoupled $A$ evolution, maintaining quadrature. There is no interchamber current at zero gain.

**Fixed profile.** For the synchronized profile $X=(5,15,-4)/\sqrt{616}$, the instantaneous loss from zero phase to quadrature is

$$F_t(\chi)=2(1+t)\chi[1-t\ln(1+1/t)]=2\chi\int_0^1\frac{(1+t)v}{t+v}\,dv.$$

The integrand decreases from 1 to $v$ as $t$ increases from zero to infinity, for $0<v<1$. Thus $\chi<F_t(\chi)<2\chi$. With the [trial scale](../../../isobar-contrast/LOADING_SCALE.md) $C_{\rm XI}=2.17174554$ MeV per model unit, even the infimum is 416.016 keV. The default $t=1$ gives 510.623 keV. The [equation residual](phases.csv) also shows that $X$ at quadrature is **not stationary**.

**Stationary comparison.** At zero gain, the characteristic polynomial of $A$ is $(\lambda-1)(\lambda^2+11.9\lambda+7.8)$. Its largest eigenvalue 1 has normalized profile $Y=(1,3,0)/\sqrt{24}$. This choice compares the upper eigenvectors at the respective gains. It does not establish a ground-state selection rule. The local centre component vanishes for $Y$. At quadrature it gives $H_Y=1$. For $X$ at synchronization the frequency is 1.1 but the nonlinear energy is $H_X=1.1-2\chi+F_t(\chi)$. Consequently

$$H_Y-H_X=2\chi-0.1-F_t(\chi),\qquad
H_Y-H_X\big|_{t=1}=(4\ln 2-2)\frac{59}{308}-0.1.$$

The [Test 44](../test-44-oxygen-screening/) target is $D=2Q_3-Q_4=112.829570$ keV using neutral atomic masses and $Q_n=n M_{^4\mathrm{He}}-M_{4n}$ in energy units for the self-conjugate nuclei. This combines different nuclei. It is neither an excitation energy nor the 14.43666565 MeV oxygen gain. The target was known in advance.

| $t$ | Stationary difference with trial conversion (keV) |
|---:|---:|
| 0.5 | 52.370 |
| 1 | 104.235 |
| 2 | 142.921 |

At the inherited default the difference falls **8.595 keV (7.62%) short**. Solving backwards gives $t=1.143339$ for equality. That is a fit to one number. The dependence on $t$ and the assumed energy unit prevents interpreting proximity as a nuclear prediction.

## An exact obstruction

Let $J$ exchange the two chambers and fix the origin. On the full graph $[J,H_0]=[J,V]=0$. Even when the gain changes in time, both $\|(I\pm J)\psi/2\|^2$ are constants of motion. For these matched profiles they are $\cos^2(\delta/2),\sin^2(\delta/2)$. The synchronized state is entirely even. The quarter-turn state is **50% even and 50% odd**. This split concerns exchange symmetry, distinct from equal power on the two BBP outputs. The unforced model cannot turn one of these states into the other. In particular, the fixed-profile test is not a relaxation path to $Y$.

## Summary and reproduction

The model admits a stationary quarter turn and a calculable energy difference. Assigning either state to a nucleus, supplying the work to change symmetry weights and calibrating the energy unit all require independent physical input.

Run `python -B test-56-chamber-phase/verify_phase.py` from the lab. The [script](verify_phase.py) checks the full exchange operator, eigenvector, phase law and four orientations. [Phase controls](phases.csv) · [Sensitivity](sensitivity.csv) · [Task](TASK.md)
