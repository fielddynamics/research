# Test 85 · Predict the missing binding energy

[PDF](GFD-85.pdf) · [Study design](TASK.md) · [Isotope forecasts](local_forecasts.csv) · [Element errors](elements.csv) · [Scores](local_scores.csv) · [Checks](checks.txt)

**Finding.** Correcting the last energy gain for smooth nuclear forces and shell occupancy improves the old forecast. A larger improvement comes from measuring proton and neutron changes separately. The Walsh transform isolates the mixed difference. Writing the same calculation as ordinary differences gives identical results.

## Which prediction is being tested?

We predict total binding in MeV. The main sample contains 1,957 endpoints with four known predecessors, each step adding two protons and two neutrons. The earlier 516 even-even windows are included. The remaining 1,441 use other parities. The empty reference has zero binding. All other inputs use the [lab's AME2020 atomic mass convention](../data/SOURCES.md). No target binding enters its own forecast.

| Method | All 1,957 | 1,571 through A = 192 | 62 restricted |
|:--|--:|--:|--:|
| Old 1/64 rule | 1.485 | 1.570 | 0.977 |
| Repeat last gain | 0.972 | 0.987 | 0.697 |
| Same four inputs, fitted correction | 0.648 | 0.671 | 0.522 |
| Smaller neighborhood first, with fallbacks | 0.206 | 0.228 | 0.476 |
| Combined neighborhoods with fallbacks | 0.194 | 0.214 | 0.476 |

Entries are mean absolute errors. On the full sample the combined rule improved the element mean over repeat for 101 of 103 target elements. Oxygen and phosphorus were the exceptions. Oxygen has only one eligible target. Its error went from 0.00244 MeV under the old rule to 0.262 MeV under the combined rule. Zinc-64 improved from 0.590 to 0.039 MeV. The worst combined miss was 5.473 MeV on Al-23.

## Same measured inputs

Write $B_0$ through $B_3$ for the four known values and $B_4$ for the target. Let $C_0=B_2-2B_1+B_0$ and $C_1=B_3-2B_2+B_1$. The old relation between consecutive third differences rearranges to

$$\widehat B_4=2B_3-B_2+(133 C_0-2 C_1)/131.$$

That puts almost all of the adjustment on the older curvature. Instead correct $2B_3-B_2$ by the predicted curvature $F_4-2F_3+F_2$ of a prior binding surface $F$. The full sample errors in [scores.csv](scores.csv) show what matters.

| Fixed surface or correction | MAE (MeV) |
|:--|--:|
| Paper XIII envelope via Test 01 | 1.038 |
| Envelope with Test 02 charge and contact | 0.933 |
| Above plus Test 03 shell occupancy | 0.896 |
| Test 03 liquid drop plus shell occupancy | 0.732 |
| Fit two scales for liquid drop with contact and shell | 0.654 |
| Also fit the two previous curvatures | 0.648 |

The envelope inherits a Zn-64 calibration and extrapolation above A = 208. It is a comparator only. The final diagonal model uses the Test 03 liquid-drop and shell terms. The contact term is constant along this diagonal and cancels. The shell correction uses the variance $k(L-k)/L$ of $k$ filled pair positions in a shell of length $L$. Its sign and scale are model assumptions. On the 462 windows near a magic count as defined in TASK.md, repeat scored 2.263 and the corrected model 1.088 MeV. Elsewhere they scored 0.573 and 0.512.

The four coefficients in [fits.csv](fits.csv) multiply the liquid-drop curvature, shell curvature, $(C_0+C_1)/2$ and $(C_0-C_1)/2$. The last two are the two-point Walsh coordinates. Refitting in raw coordinates reproduces every forecast to numerical precision. This is expected for an invertible change of basis under unpenalized absolute loss.

## Different measurements, using the mixed Walsh coefficient

On a two-by-two square of the mass surface define

$$D_h(Z,N)=B(Z,N)-B(Z-h,N)-B(Z,N-h)+B(Z-h,N-h).$$

This is the unnormalized mixed Walsh coefficient. It cancels any $u(Z)+v(N)$, including an additive shell penalty. Other terms, including a curved function of $A$, can survive. To estimate the missing corner, sum the two side neighbors, subtract the opposite corner, and add a forecast of $D_h$.

* At step one, use $D_1(Z,N)\approx D_1(Z-1,N-1)$. The shared center cancels, leaving a standard six-mass Garvey–Kelson relation using five observed bindings.
* At step two, use $D_2(Z,N)\approx [(A-4)/(A-2)]D_2(Z-1,N-1)$. The inverse mass factor uses the mass numbers at the centers of the two squares. This exploratory assumption follows the approximate inverse-mass trend of a smooth symmetry-energy curvature near equal inventories. It uses seven observed bindings. An unscaled control is included.
* Where both estimates exist, use $(1-w)$ times the first plus $w$ times the second. Estimate $w$ on separate element groups by absolute loss. Its observed range is 0.258–0.385. The two estimates together use eleven distinct lighter neighbors.

On the same 1,618 endpoints with both neighborhoods, the smaller step scored 0.170 MeV, the larger step 0.240, and their combination 0.155. This final comparison was added after looking at the first results. For the complete sample, 1,618 use the blend, 143 use step one alone, 21 use step two alone, 39 use the three available step-two neighbors with a liquid-drop plus contact correction, and 136 use the original-input fitted diagonal model. Selection uses availability only. In local_forecasts.csv, both=1 marks blending in the combined column. The route column describes unit_first.

## Limits of validation

For every fitted rule we hold out each band of ten target proton numbers and exclude all training rows using any proton number in the test windows, including input nuclei. Each target can use known lighter neighbors from its own band. This simulates a single missing mass at a time. The windows overlap and the same evaluations were explored in earlier work.

The restricted sample uses the FRDM table's AME2003 availability flags. Training windows require all inputs and targets flagged 1. Tests require a flag 0 target with all four diagonal inputs flagged 1. Every additional neighbor must also be flagged 1. All numerical masses are from the AME2020 evaluation. This is an availability check, not a reconstruction of a past forecast. Of 62 targets only two accepted both neighborhoods and 45 used the diagonal fallback. The restricted result provides very little evidence about the benefit of blending.

**Interpretation.** The local relationships improve retrospective predictions with nearby measurements. The comparison does not establish a physical vortex mechanism, an advantage over all nuclear models, or a derivation from proton and neutron counts alone.

## Reproduce

From this directory use Python 3.10+, NumPy and SciPy. Run the following command with assertions enabled.

~~~sh
OPENBLAS_NUM_THREADS=1 python -B verify.py
~~~

[forecast.py](forecast.py) rebuilds the main comparisons and blocked fits. [transfer.py](transfer.py) adds the second neighborhood and the availability check. [local.py](local.py) benchmarks the smaller step and the mixture. [verify.py](verify.py) also tests the algebra and writes the element comparison. The CSV outputs named forecasts contain total binding in MeV, with the observed value in its own column. In local_forecasts.csv filter sample=overall for the 1,957 unique endpoints. The 62 proxy rows repeat a subset under stricter input restrictions. All inputs and source notes needed for execution are in ../data.
