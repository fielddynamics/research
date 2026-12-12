# Can the recursive pair response predict binding and neutron gaps?

[Two-page PDF](isotope-benchmark.pdf) · [Isotopes](isotopes.csv) · [Elements](elements.csv) · [Gaps](gaps.csv) · [Metrics](metrics.json) · [Python](verify_isotope_benchmark.py)

**Result.** The trial lowers Paper XIII's mean absolute binding error by 13.7% across the full sample. Subtracting the same mean energy from every nucleus does slightly better. The trial triples the mean absolute error of the two-neutron gap. The gap calculation below rules out repairing this particular penalty by changing its positive scale on this sample.

![Mean absolute errors for total binding per nucleon and two-neutron gaps](isotope-benchmark.png)

## Which nuclei were tested?

The [source tables](../data/SOURCES.md) contain 2,550 evaluated [AME2020](https://doi.org/10.1088/1674-1137/abddaf) mass excesses without extrapolation flags. Hydrogen-1 and the neutron set the reference. For the remaining 2,548 nuclei of 110 elements, binding in the atomic mass convention is $B=Z\Delta_H+N\Delta_n-\Delta(Z,N)$. Of these, 2,169 have $4\le A\le208$. The three lighter and 376 heavier evaluations are model extrapolations. Each nuclide has equal weight. The binding score is the mean of $1000|B_{\rm model}-B|/A$ in keV per nucleon. Percentage error averages $100|B_{\rm model}-B|/B$.

| Sample | Nuclei | Paper XIII | Trial | Same mean subtraction |
|---|---:|---:|---:|---:|
| Full AME2020 selection | 2,548 | 263.66 | 227.63 | 226.07 |
| Shared coverage within the paper's range | 2,081 | 163.40 | 145.46 | 143.38 |
| Paper XIII list evaluated against AME2020 | 81 | 122.00 | 196.08 | 190.53 |

The original 81 archived values reproduce **94.23** keV per nucleon for Paper XIII. Changing only the reference values raises that to **122.00**. For instance, the archive gives lead-208 a binding of 8.12 MeV per nucleon, while the mass evaluation gives 7.86745. The two scores answer different questions.

Across the full sample, the trial improves 1,887 nuclei, worsens 621 and leaves 40 unchanged. Mean error falls for 99 of 110 elements. The mean absolute percentage error falls from 4.54% to 3.79%, while the count within 1% drops from 883 to 879.

## What was assumed?

1. **Freeze the bulk curve.** Use [Paper XIII](https://github.com/fielddynamics/research/tree/main/papers/13-nuclear-binding-bidirectional-sst) with $u_i=1-2/(1+\sqrt{1+4i^2})$ and $W_m=\mathrm{mean}_{i\le m}(u_i)/\mathrm{mean}_{i\le64}(u_i)$. With $d=W_{128}-1$, omit terms with nonpositive indices in

$$B_0(A)=8.756\,A\min\{W_A,2-W_A,2-1.5d-W_{A-64},2-2.25d-W_{A-128}\}\ {\rm MeV}.$$

2. **Count pairs separately.** Use one cell per like-nucleon pair. Apply the [delta polynomial and projection](../../../isobar-contrast/DELTA_POLYNOMIAL.md) independently to proton and neutron inventories. At each new address with final digit $i$ and preceding distinct digit $j$ (default zero), add $i-\mathbf1_{j<i}$ cycles. Counts alone do not fix mode weights. For the unsigned incidence matrix $D$ and the tetrahedral edge drive $v$ of that graph, use

$$R_p=\frac23\left\|\left[I-D^\top(DD^\top)^{-1}D\right]v\right\|^2,\qquad L(p)=p-R_p.$$

For $p<4$ the kernel is empty and $R_p=0$. On a complete quartet boundary $R_p=p$. The [pair table](pair-response.csv) covers 0 through 80 pairs, extending the recursion past 64 where necessary. All 63 prior cycle increments and 61 archived response weights are checked. Interpolate odd counts with $\ell(k)=[L(\lfloor k/2\rfloor)+L(\lceil k/2\rceil)]/2$. Restricting to 561 even-even cases in range eliminates interpolation and uses at most 64 cells per species. The mean binding error there falls from 229.05 to 203.35 keV per nucleon.

3. **Test an energy conversion.** Set $U=\ell(Z)+\ell(N)$ and $B_c=B_0-cU$. Use one [Paper XI](https://github.com/fielddynamics/research/tree/main/papers/11-nuclear-shells-tetrahedral-packing) increment $c=17m_ec_{\rm light}^2/4=2.17174554$ MeV per missing response unit. The choice of sign, scale, pair assignment and interpolation are hypotheses. No new coefficient was fitted. The [earlier load analysis](../../../isobar-contrast/LOADING_SCALE.md) explains the normalization issue.

## Controls and reference models

The full-sample penalty averages 5.85180 MeV. Subtracting that amount uniformly uses the predicted responses alone. Removing the mean residual separately for each mass number tests whether the correction discriminates among isobars. The centered mean absolute error rises from 136.00 to 137.89 keV per nucleon. See also the [isobar bound](https://github.com/fielddynamics/research/tree/main/proofs/isobar-error-floor).

Other full-sample binding errors in keV per nucleon are 230.66 for a missing-cycle penalty $\max(0,p-1-C_p)$, 227.04 for $p\bmod4$ alone, 223.37 for a fixed subtraction of $3c$, and 257.57 when multiplying the response by $(\sqrt5-2)/2$. The trial moves zinc-64 from 8.756 to 8.64839 MeV per nucleon against an evaluated 8.73591. Restoring the zinc anchor with a constant energy addition gives 274.14. Optimizing $c$ on the same data by weighted median gives 220.61 at 3.83967 MeV. That last value is an in-sample diagnostic.

All five models below cover the same 2,081 nuclei of 83 elements and the same 456 even-even triplets in range. The [FRDM2012](https://doi.org/10.1016/j.adt.2015.10.002) and [HFB-14](https://doi.org/10.1103/PhysRevC.75.064312) predictions come from published calibrated tables. This comparison is descriptive. It does not measure performance on a blind holdout.

| Model | Binding MAE (keV per nucleon) | Mean absolute percentage error | Gap MAE (MeV) |
|---|---:|---:|---:|
| Paper XIII | 163.40 | 2.055% | 1.399 |
| Trial | 145.46 | 1.819% | 4.496 |
| Liquid drop | 55.64 | 0.680% | 0.747 |
| FRDM2012 | 6.69 | 0.082% | 0.419 |
| HFB-14 | 7.91 | 0.097% | 0.412 |

The fixed liquid-drop comparison uses $15.56A-17.23A^{2/3}-0.697Z(Z-1)A^{-1/3}-23.29(N-Z)^2/A+12[1-(Z\bmod2)-(N\bmod2)]/\sqrt A$ in MeV.

## Why changing the scale cannot fix the 551 gaps

Define $Df=2f(Z,N)-f(Z,N-2)-f(Z,N+2)$ here as the two-neutron difference operator. For each available even-even center set $e_i=D(B_0-B)_i$ and $q_i=DU_i$. The gap MAE is convex in $c$,

$$E(c)=\frac1m\sum_i |e_i-cq_i|,\qquad E(c)\ge E(0)+cE'_+(0).$$

No baseline residual vanishes. The smallest absolute residual is 0.02042 MeV. Hence $E'_+(0)=-\mathrm{mean}[\mathrm{sign}(e_i)q_i]=+0.002683$ for the full 551 gaps. Every $c>0$ increases this sample's MAE. The corresponding slope is also positive for all 471 triplets in range (+0.021957) and the 456 matched triplets (+0.014582). This is a numerical sign check on fixed central values followed by a convexity argument. The sign can change on other subsets and no uncertainty propagation was performed.

The full error goes from 1.457 to 4.595 MeV. For oxygen-16, the prediction improves from −0.130 to 8.557 MeV against 16.699. For lead-208 it goes from 1.174 to −4.288 MeV against 4.983. Its upper neighbor, lead-210, lies outside the paper's range.

**What the next model must explain.** For any additive correction $g(Z)+h(N)$, the proton term cancels in $D$ and the remaining shift is identical at each fixed $N$. Even granting an arbitrary shift per $N$, the minimum absolute error is obtained by subtracting the median residual in each group. This gives a lower bound of 0.45867 MeV on the full 551 gaps. To explain the remaining variation across proton counts at fixed neutron count, the correction must couple the inventories or change the bulk curve. A useful next test is to predict those differences before examining further mass data.

## Reproduction

Run **python verify_isotope_benchmark.py --plot** in this directory with NumPy and Matplotlib. Omit **--plot** to use NumPy alone. The script checks four table digests and recomputes all 551 baseline and AME2020 gaps against [the previous calculation](../../../isobar-contrast/loading-gaps.csv). Both that CSV and [the delta table](../../../isobar-contrast/delta-polynomial.csv) live in the sibling isobar-contrast research folder. Empty model cells indicate missing coverage. Element-level model scores require coverage of the whole sampled element.
