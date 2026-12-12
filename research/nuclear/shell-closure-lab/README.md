# Nuclear Shell Closure Lab

**Fifteen completed tests · AME2020 · 2,548 nuclei across 110 elements**

[Tetrahedral rotation](test-09-tetrahedral-phase/) · [Third-turn bound](test-10-third-turn-bound/) · [Tin-132 figure](test-09-tetrahedral-phase/tetrahedral-phase.pdf) · [Data sources](data/SOURCES.md) · [Verification task](TASK.md) · [Completed tasks 11–15](NEXT_TEST.md)

## Latest results · What six masses can tell us

[One-page PDF](shell-lab-11-15.pdf) · [Five-test protocol](PROTOCOL_11_15.md) · [Exact rank calculation](test-13-mixed-asymmetry/verify_asymmetry.py) · [Measured contrasts](test-13-mixed-asymmetry/asymmetry.csv)

**[Test 13](test-13-mixed-asymmetry/) gives a complete diagnostic for the 663 evaluated even-even nuclei.** Subtract two opposite mass rectangles. The center drops out and six measured masses remain. Every contribution expressible as a sum of three arbitrary functions of proton count, neutron count and total mass number cancels. The 400 nearest comparisons miss exactly three independent directions. Adding three wider comparisons captures every deviation from this additive model. That conclusion follows from an exact rank certificate and holds on this grid.

**None of the new binding rules passes all the planned tests.** The three-face model slightly improves on the constant control for 415 changes in neutron gaps (0.28442 versus 0.28467 MeV) but misses the four individual tin contributions (0.83161 versus 0.21999 MeV). The 357 six-mass transfer comparisons favor the constant over the new rules. The calculations reuse AME2020 observations. The three wider contrasts were discovered during analysis and excluded from scoring.

| Model | Neutron gap | Proton gap | Mixed difference | Matched binding |
|---|---:|---:|---:|---:|
| Target | <0.45 | <0.55 | <0.10 | <0.60% |
| Test 03 without sharing | 0.582 | 0.875 | 0.160 | 1.082% |
| Constant three-quarter | 0.610 | 0.869 | 0.156 | 1.003% |
| Test 11, three faces | 0.587 | 0.859 | 0.161 | 1.113% |
| Test 12, dynamic gate | 0.591 | 0.893 | 0.162 | 1.068% |
| Test 14, current | 0.583 | 0.869 | 0.160 | 1.080% |

The first three columns are mean absolute errors in MeV over 551 neutron gaps, 502 proton gaps and 526 quarter-scaled mixed differences. The six-mass diagnostic is a separate quantity. The binding column uses mean absolute percentage error over 2,081 matched masses. FRDM2012 and HFB14 score 0.082% and 0.097% respectively on that same binding sample. See [matched gap comparisons](test-11-three-faces/results.json) for the smaller common sets.

## Earlier results · Geometry, phase and the tin mass contrasts

**The angle between tetrahedral axes is 109.471°. The circular phase acquired under a rotation cycling three vertices is ±120°.** These numbers answer different questions. In [Test 09](test-09-tetrahedral-phase/) one third turn per successive shell clears the earlier necessary overlap check, yet fails both comparisons fixed in advance. Its mean absolute error on the four tin contributions is 0.214 MeV against 0.201 for the earlier directional rule. On 415 changes outside the development region it scores 0.2870 MeV against 0.2847 for a constant weight. The mapping of rotations to shells was a trial assumption.

![Tetrahedral order and individual tin observations](test-09-tetrahedral-phase/tetrahedral-phase.png)

Even allowing arbitrary phases, a common bounded quadratic response invariant under all tetrahedral port rotations cannot reproduce the four central values with the assumed product inputs and scale. The N = 80 comparison avoids the main source of uncertainty, Cd-132. It requires a normalized cadmium-side weight of 0.954 where the tellurium-side value permits at most 0.893.

[**Test 10**](test-10-third-turn-bound/) relaxes the readout symmetry to proton–neutron exchange and limits the input phases to the three rotation characters. An integer certificate covers all 27 relative assignments. The central-value excess over the bound is 0.0195, smaller than the estimated mass uncertainty of 0.137. These data alone cannot exclude the wider class.

## Earlier results · Look inside the two totals

The directional occupancy rule in [Test 07](test-07-particle-hole/) reproduces the difference between the two extra tin heights to 0.00244 MeV. On the tellurium side, errors of +0.321 and −0.360 MeV almost cancel. The rule also misses its transfer criterion outside the nine development masses. Across 415 gap changes, its error is 0.28819 MeV, compared with 0.28467 for a constant three-quarter weight. The tin agreement does not justify adopting the new rule.

![Four contributions to the two tin totals](test-07-particle-hole/direction.png)

[**Test 08**](test-08-exchange-bound/) explains a deeper limitation. Exchange the roles of protons and neutrons in one of the two opposite mass comparisons. The resulting occupation inputs are very close. For any bounded exchange-symmetric quadratic response with one fixed phase per side of closure, the normalized outputs can differ by at most **0.06555**. The central masses and frozen baseline require **0.36843**. The result limits this representation. It does not establish a physical phase angle.

## Earlier result · Which side of closure matters?

**Shell occupancy improves gap predictions. The same occupancy measure loses information about which side of a closure a nucleus occupies.** The distinction is visible at tin-132, where cadmium has one fewer proton pair and tellurium has one more.

![Measured residuals and shared-response calculation](test-06-tin-asymmetry/tin-132.png)

At 82 neutrons, the gap at tin exceeds the gap at cadmium by 1.996 MeV and the gap at tellurium by 1.073 MeV. After removing the Test 02 baseline, the additional heights required are **1.962 and 1.106 MeV**. The shared response gives **2.014 and 2.045 MeV**. Looking only at cadmium would hide the error on the tellurium side.

This discrepancy constrains a whole class of models. With the current shell widths, the occupancy measure assigns a slightly larger load to tellurium. An interaction that vanishes when either shell closes and rises monotonically with proton load must then predict at least as much extra height on that side. The observed residuals reverse that ordering. [Test 06](test-06-tin-asymmetry/) derives a **0.428 MeV lower bound** on mean absolute error for those two contrasts with this baseline. The bound leaves open other choices of baseline, shell response and particle–hole dependence.

## Lab notebook

| Record | Question | Observation |
|---|---|---|
| [01 · Independent pairs](test-01-independent-pairs/) | Can two separate inventories explain binding? | A uniform shift does slightly better. The trial triples the neutron-gap error. |
| [02 · Shared gates](test-02-shared-gates/) | Does direct overlap recover the missing interaction? | It changes 8 of 526 mixed differences. A smooth charge correction and an equal-count bonus provide a stronger baseline. |
| [03 · Open-shell occupancy](test-03-shell-occupancy/) | Does distinguishing empty, partial and full shells help? | Mean gap errors fall in all four parity samples. The liquid-drop control also benefits. |
| [04 · Shell order](test-04-shell-order/) | How much does the order of shell widths matter? | The inherited sequence ranks first among 24 orders in each sample. Known magic numbers enter as inputs. |
| [05 · Zinc reference](test-05-zinc-reference/) | Does improved spacing imply better absolute masses? | The unshifted shell term worsens binding error. Preserving the earlier zinc prediction changes the result. |
| [06 · Tin asymmetry](test-06-tin-asymmetry/) | Can one increasing response explain both neighbors? | The model predicts the wrong ordering of the two sides. |
| [07 · Directional occupation](test-07-particle-hole/) | Can a signed filling rule recover both sides? | It improves both tin totals but misses the transfer criterion. |
| [08 · Exchange bound](test-08-exchange-bound/) | Can a symmetric readout recover the underlying contributions? | The required difference exceeds the conditional bound for fixed phases. |
| [09 · Tetrahedral phases](test-09-tetrahedral-phase/) | Does the third-turn geometry predict the mass contrasts? | Both criteria fail. A bound for any phases applies under full tetrahedral symmetry. |
| [10 · Exchange and third turns](test-10-third-turn-bound/) | Can reassignment of the three phases restore agreement? | No exact central-value match in 27 assignments. The mass uncertainty exceeds the discrepancy. |
| [11 · Three faces](test-11-three-faces/) | Does one gate resolve the asymmetry? | The doublet is exact in the projection. Every occupation assignment misses tin. |
| [12 · Dynamic throat](test-12-dynamic-throat/) | Do the remaining modes matter? | They reverse the coupling at the fixed drive. The primary assignment misses one lead sign. |
| [13 · Mixed asymmetry](test-13-mixed-asymmetry/) | What survives bulk subtraction? | 403 independent contrasts span the nonadditive information on this grid. |
| [14 · Circulation](test-14-circulation/) | Does opposite vacancy rotation change binding? | Third turns preserve real energies. Net gate current averages to zero. |
| [15 · Spectral counts](test-15-spectral-counts/) | Are 13, 17 and 21 energy levels? | They are signed traces. The full spectra fail the energy checks. |

## Gap errors and binding errors measure different things

A two-neutron gap compares the binding of a nucleus with its neighbors two neutrons above and below. The analogous proton gap varies the proton count. On 551 even-even neutron gaps, the Test 03 shell penalty lowers mean absolute error from **0.749 to 0.582 MeV**. On 502 proton gaps it lowers error from **1.030 to 0.875 MeV**. Adding the same penalty to the liquid-drop comparison with the equal-count bonus yields 0.563 and 0.861 MeV. The effect therefore extends beyond GFD.

Absolute binding retains a constant energy shift that cancels in every gap. Across all 2,548 nuclei the previous hybrid has 2.700% mean absolute percentage error. The shell term alone gives 3.117%. Preserving the previous prediction at zinc-64 gives 2.534%. The zinc choice is an assumption. The [reference study](test-05-zinc-reference/) reports the offset alone as a control.

These studies reuse evaluated masses. They are exploratory checks of specified formulas, with overlapping observations and no blind holdout. The 379 nuclei outside the original mass range are model extrapolations. Matched comparisons require complete coverage by the stated reference models. No result here establishes a microscopic phase mechanism.

## Reproduce the lab

From the repository root run the following command with NumPy, SymPy and Matplotlib installed.

~~~sh
python research/nuclear/shell-closure-lab/run_lab.py --plot
~~~

The [runner](run_lab.py) starts from the input tables in a temporary directory, runs the fifteen tests in order and compares 50 numerical files byte for byte. It also checks the sixteen regenerated figure formats, the [summary PDF](make_summary.py) format and local links. The original files stay intact. Omit **--plot** to skip rendering. The recorded environment used Python 3.12.14, NumPy 2.3.5, SymPy 1.14.0 and Matplotlib 3.10.8. Different numerical libraries can change last-digit rounding.

Each folder has a lab record, executable calculation and numerical evidence. Tests 01–03 include the underlying research notes and figures. Tests 04–06 verify selected findings from Test 03 through separate calculations on its mass and gap rows. Tests 07–08 decompose the same residuals and propagate nine published mass uncertainties. Tests 09–10 compare geometric phase hypotheses and derive conditional bounds. Tests 11–15 distinguish geometry, current, spectral counts and mass predictions. These are checks of the same evaluation. Optional re-extraction of the operators also requires SciPy. The [template](TEMPLATE.md) records how to document a new test.
