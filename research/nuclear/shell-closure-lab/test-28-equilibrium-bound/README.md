# Test 28 · Can equilibrium rearrangement recover the three separation energies?

[Task](TASK.md) · [Verifier](verify_equilibrium.py) · [Joint distributions](states.csv) · [Exact integer coefficients](certificate.csv) · [All six weight checks](results.json)

**A conditional inequality.** For either of the two equilibrium rules below, write $F_2,F_3,F_4$ for the reductions to the Test 02 binding of Be-8, C-12 and O-16 relative to isolated alpha particles. For all nonnegative contact and exchange coefficients and every common positive temperature scale,

$$5F_3\ \ge\ 3F_2+2F_4.$$

The reductions required by AME2020 violate this inequality by **1.032210 MeV in the weighted sum**. If beryllium and carbon were both matched, oxygen's predicted relative binding would be at least **14.952771 MeV**, versus **14.436666 MeV** observed. No choice of these three parameters reproduces the three central values exactly.

## Why test equilibrium?

[Test 27](../test-27-quartet-curvature/) allowed arbitrary correlations held fixed across the three systems. Its fitted example also showed that freely choosing the mixture separately for each system can reproduce all three thresholds. Here each mass number gets its own equilibrium distribution from a single common energy rule. The lower the cost, the higher a configuration's weight. This allows reorganization while constraining how it happens.

Keep the same minimum-boundary masks and impose two protons and two neutrons in each occupied terminal quartet. At $A=4m$ with $m=2,3,4$, take the first $m$ quartets in the canonical corner. Use all $6^m$ balanced assignments, with the 24 simultaneous digit relabelings including reflections. As Test 27 checks, these relabelings sample the full set of minimum masks uniformly. The two nonnegative dimensionless responses $R_B,R_J$ are the contact and trigram-exchange penalties from [Test 26](../test-26-orbit-energies/).

- **Pooled.** Each assignment and relabeling is one state. Average Boltzmann factors over the $24\cdot 6^m$ possibilities.
- **Averaged.** First average the two costs across the 24 relabelings of each assignment. Then average Boltzmann factors over the $6^m$ assignments.

In each rule the unweighted reference measure is uniform. Set $\tau>0$ in energy units and $g_B,g_J\ge0$. Define

$$Z_m=\mathbb E_0\,\exp[-(g_B R_B+g_J R_J)/\tau],\qquad F_m=-\tau\log Z_m.$$

This is a normalized free-energy **increment**. It vanishes at zero coupling. There is no added entropy of an unperturbed state count. The isolated quartet has zero cost. The proposed relative binding is the Test 02 value minus $F_m$. The temperature scale here is a model parameter. No thermodynamic temperature for a nucleus has been inferred. The inequality also survives the zero-temperature limit by continuity of the finite soft minimum.

## Proof by a finite polynomial certificate

Let $x=\exp[-g_B/(3\tau)]$ and $y=\exp[-g_J/(3\tau)]$. For each state, the exponents $i=3R_B,\ j=3R_J$ are nonnegative integers. The verifier checks integrality even after averaging 24 relabelings. The rational histogram in [states.csv](states.csv) yields $Z_m=\sum p^{(m)}_{ij}x^i y^j$. For example, in the averaged convention,

$$Z_2=(2x^4y^3+y)/3.$$

We need $P=Z_2^3 Z_4^2-Z_3^5\ge0$. Use $x=1/(1+u),\ y=1/(1+v)$, with $u,v\ge0$. For the actual polynomial degrees $d,e$ and a common positive denominator $D$, form

$$H(u,v)=D(1+u)^d(1+v)^e P\big((1+u)^{-1},(1+v)^{-1}\big).$$

The coefficient of $u^r v^s$ is the integer sum $D\sum_{i,j}P_{ij}\binom{d-i}{r}\binom{e-j}{s}$. This is a two-variable binomial transform. All coefficients are nonnegative in both models.

| Convention | Degrees | Denominator | Positive | Zero | Negative |
|---|---|---:|---:|---:|---:|
| Pooled | 84, 84 | 1,934,917,632 | 7,224 | 1 | 0 |
| Averaged | 50, 45 | 1,889,568 | 2,192 | 154 | 0 |

Therefore $H\ge0$ over the nonnegative quadrant and $P\ge0$ throughout the model domain. Taking logarithms gives the stated inequality. No finite grid of parameter values is used for this conclusion. The code verifies every coefficient by reversing the binomial transform and tests direct evaluation at four rational points. The [coefficient table](certificate.csv) stores the full integer values. Preserve these columns as text when importing into spreadsheet software.

**Selection history.** These comparisons are retrospective. For $Z_2^a Z_4^b-Z_3^{a+b}$ the analysis examined $(a,b)$ of (1,1), (2,1), (3,1), (1,2), (3,2), (4,3) on both distributions. Preliminary one-rule checks also explored powers with $b=1$. The displayed (3,2) inequality gives the strongest threshold error floor among the six joint checks certified in both conventions. A negative transformed coefficient makes this particular proof inconclusive. It does not refute the underlying inequality. The algebraic certificate is exact for the finite models, irrespective of the exploratory selection. The data comparison is not a blind validation.

## MeV comparison

| Quantity | Be-8 | C-12 | O-16 |
|---|---:|---:|---:|
| Test 02 threshold | 6.403661 | 14.722474 | 23.828835 |
| Measured threshold | −0.091840 | 7.274748 | 14.436666 |
| Reduction required | 6.495501 | 7.447727 | 9.392169 |

The weighted excess $3F_2-5F_3+2F_4$ required by the data is positive. At least one relative binding error must be at least $1.032210/(3+5+2)=0.103221$ MeV using the central values. The AME2020 marginal uncertainties give an upper bound of 0.00010575 MeV on the standard deviation of the weighted combination after the common helium term is merged. These uncertainties exclude model error. In particular Test 02 has its own sizeable residuals.

This result constrains a shared equilibrium law on balanced quartets. It does not cover a different baseline, different charge states, signed interactions, additional couplings, a mass-dependent temperature or a quantum ground-state calculation. The next useful comparison would derive an independent energy for the interaction between quartets and test whether the inequality changes. Adjusting only the two strengths or the one temperature cannot change it.

Run **python verify_equilibrium.py** after Tests 26–27.
