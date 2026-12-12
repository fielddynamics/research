# Test 46 · Does a carbon or oxygen load select the returning modes?

**Completed · Exhaustive discrete tests and continuous phase bounds**

[Task](TASK.md) · [One-page PDF](oxygen-modes.pdf) · [Python](verify_modes.py) · [All placements](placements.csv) · [Summary by source](aggregate.csv) · [Phase bounds](phases.csv) · [Alternative energy conventions](conventions.csv)

![Comparison of the measured shortfall with the fraction of power accessible to three quartet loads](oxygen-modes.png)

## Hypothesis

Use the [measured carbon gain](../test-44-oxygen-screening/) as a single energy budget. Hypothesize that the additional gain from adding a fourth helium is reduced by the part of that budget returning through the mixed modes of [Test 45](../test-45-hexagram-return/). This specifies both a sign and a conversion from dimensionless power to energy. Neither follows from the projection algebra. The data were seen before this test.

$$Q_4=2Q_3-\frac{w}{64}Q_3,\qquad
w_{\rm required}=\frac{64(2Q_3-Q_4)}{Q_3}=\frac{722109248}{727474761}\simeq 0.99262447.$$

Thus a nominally small $1/64$ correction actually demands that **99.26% of the initial contrast power** occupy the selected modes. Here "power" means squared signal norm.

## Method and observations

Within each of four 16-cell parents, select three or four complete quartet slots. The scalar source loads all occupied cells equally. The signed source gives each quartet two positive and two negative labels in all six possible orders. It models a species contrast. A separate zero-sum control puts $+1$ in each occupied quartet and $-3$ in the vacancy. This last signal is a difference from the parent mean.

The table gives the largest $w=\|Ms\|^2/\|Ks\|^2$ for each read. Repeating the calculation with the common line included or with the entire source norm in the denominator can only lower these fractions. The [aggregate table](aggregate.csv) reports all three denominators.

| Active groups | Source | Configurations per read | Q maximum | P maximum |
|---|---|---:|---:|---:|
| 3 | Equal | 16 | 7/15 | 5/47 |
| 3 | Signed | 3,456 | 5/6 | 2/3 |
| 3 | Vacancy contrast | 16 | 155/183 | 10/19 |
| 4 | Equal | 4 | 5/13 | 0 |
| 4 | Signed | 5,184 | 5/6 | 8/15 |

All denominators were nonzero. None reaches the required fraction. Even the most favorable signed carbon configuration in Q leaves the trial high by **18.106 keV**, versus 59.785 keV for three equal scalar quartets. These extrema already allow the most favorable placement after looking at the target.

## Free relative phases at fixed quartet power

Let the three occupied scalar amplitudes have unit modulus. Restrict the two Gram matrices from Test 45 to their three active columns and rows. For every phase vector,

$$w\le\frac{\operatorname{tr} N+2\sum_{j<k}|N_{jk}|}
{\operatorname{tr} D-2\sum_{j<k}|D_{jk}|}$$

when the denominator is positive. For parent zero use the unrestricted eigenvalue bound. For Q at a nonzero parent with digit zero absent, three negative cross terms cannot all be maximized at once. With $j,k$ the other two nonzero digits and $s=|z_j+z_k|$, use $2\Re(\bar z_jz_k)=s^2-2$ to get

$$z^\dagger N z\le 10/9+(2/9)(s+2-s^2)\le29/18.$$

Across all placements the resulting upper bounds are **5/6 for Q** and **10/19 for P**. These hold for continuous relative phases, including all threefold rotation phases. Unequal magnitudes, arbitrary phases inside each quartet and superpositions across parents are outside this bound.

## Would lost power work instead?

Let $b$ count carbon-sized budgets. Writing $D=2Q_3-Q_4$, the return hypothesis requires $w=64D/(bQ_3)$ and a loss hypothesis requires $w=64D/(63bQ_3)$. For $b=1$ the latter requires only 1.5756%. None of the discrete loads gives this exactly. The [comparison table](conventions.csv) includes both budgets and both interpretations, with signed errors in eV.

A continuous phase can absorb the discrepancy. Take parent 1 in P with amplitudes $(0,1,1,e^{i\theta})$. The Gram matrices give

$$w(\theta)=\frac{10(1-\cos\theta)}{48+10\cos\theta},\qquad
\cos\theta=\frac{10-48w}{10+10w}.$$

The loss model reproduces the measured shortfall at **24.4901°** for one carbon budget and **17.3185°** for two. Either phase sign works. This is an inverse fit. A projection discarding a component of an observed signal does not imply physical dissipation. A lossless full field could carry that component elsewhere.

## Summary and next discriminating measurement

The exact P selection rule makes a specific prediction inside the proposed register. Equal loading of the two exchanged slots gives zero mixed power. A relative phase or amplitude difference turns it on. A dynamical theory would have to select those amplitudes and a conversion to binding energy independently, and account for the sign of the Be-8 threshold. A useful next test is to constrain the response using a separate observable such as the alpha–alpha scattering phase shift as a function of energy, then freeze the law before testing the carbon and oxygen thresholds. The ground-state mass comparison alone does not establish a physical field impedance or localized helium substructure.

## Reproduction

From the lab root run **python test-46-quartet-modes/verify_modes.py --plot**. The script reads [Test 44 results](../test-44-oxygen-screening/results.json) and rebuilds the [exact projectors](../test-45-hexagram-return/verify_return.py). SymPy supplies the forms, integer arithmetic evaluates the discrete quadratic forms and Matplotlib draws the report.
