# Test 26 · Can the two rank-17 rules explain nuclear binding?

[Task](TASK.md) · [Verifier](verify_energies.py) · [Responses](responses.csv) · [Thresholds](thresholds.csv) · [Scores](scores.csv) · [Total binding](binding.csv) · [Six-mass contrasts](contrast.csv) · [Bounds](results.json) · [Figure PDF](penalties.pdf)

**Verdict.** Neither trial conversion passes. A locally neutral quartet rule produces a simple count, yet it cannot supply the change in relative binding between beryllium and oxygen. Selecting a different common scale cannot resolve that conflict for any nonnegative mixture of the four mean penalties.

![Threshold region and pooled binding errors](penalties.png)

## Hypothesis and normalization

Keep [Test 02](../test-02-shared-gates/) unchanged. On the 64-cell chamber use one site per nucleon with amplitudes +1 for a proton, −1 for a neutron and 0 for a vacancy. The [coordinate synthesis](https://github.com/fielddynamics/research/tree/4909ab5/research/exploratory/i-ching/tetb-coordinates) found eight inner rotation orbits. On these, $B$ pairs buried partners and $J$ exchanges trigrams. The verifier constructs both from the digits. Trigram exchange here denotes a permutation of addresses. It carries no assumption of quantum exchange energy.

Let $S_i$ be the signed sum over the three cells of orbit $i$. Use the [Test 23](../test-23-species-packing/) response

$$R_M=\frac13\sum_{\{i,j\}\in M}(S_i-S_j)^2,\qquad M=B,J.$$

Three copies of each orbit mean give this normalization. The squared norm discarded by the orthogonal averaging projector is $R_M/2$. With $(a,b,c,d)$ the sums on orbits 120, 130, 123, 132, the two common pairs cancel exactly and

$$R_B-R_J=\tfrac23(a-d)(b-c).$$

This is a correlation between two signed differences. The number of modes alone cannot fix the energy.

## Counting labels without fitting masses

Use all 2,600 tied minimum-boundary masks of [Test 21](../test-21-junction-strength/), equally weighted within each mass number. Conditional on each mask, the uniform ensemble averages all species assignments. The local ensemble averages all assignments minimizing $\sum_q (Z_q-N_q)^2$ over the 16 terminal quartets at fixed total $Z,N$. The local criterion selects states only. Its cost never enters the binding formula.

The exact recurrence stores the minimum cost, multiplicity, sum and sum of squares of each orbit difference at each proton count. Combining a previous value $x$ with a new contribution $v$ uses $(x+v)^2=x^2+2xv+v^2$. Each local multiplicity is a product of binomial coefficients. Keep all ties at the lowest cost. Average within each mask before averaging masks. The verifier checks every labeling through $A=8$, symmetry under species exchange, and all 2,145 uniform contact means against Test 23.

## A counting law for the equal-inventory chain

At $A=4m,\ Z=N=2m$ every minimum mask consists of $m$ whole quartets. Among their two-digit prefixes, exactly

$$k=\left\lfloor\frac{4m}{5}\right\rfloor$$

have two different digits. This is a finite result, checked on every minimizing mask for $0\le m\le16$. For the base-four prefix witness the inactive quartets are 00, 11, 22, 33 at zero-based indices 0, 5, 10, 15. The mask check extends the count to all ties.

Each active quartet has two inner sites. Local balance gives six equally probable two-proton choices, independent between complete quartets. Any two distinct signs in a quartet have expected product $-1/3$ since their total charge vanishes. Different quartets have zero cross moment. Under $B$ the two inner sites contribute to opposite sides of one difference, giving $(2+2/3)/3=8/9$. Under $J$ the same holds if one prefix digit is zero. Otherwise the sites enter separate differences, giving $2/3$. Exactly half the active prefixes contain a zero on averaging over the symmetric mask family. Hence

$$\overline R_B=\frac89 k,\qquad \overline R_J=\frac79 k.$$

The shapes coincide up to scale on this chain. Measuring more such thresholds cannot separate the two locally balanced means if each conversion factor is free. Examples of equal counts include Ne-20 and Mg-24, and Ca-40 and Ti-44.

## Thresholds and a bound independent of conversion

Use $B_{\rm trial}=B_{02}-\gamma\overline R$ and subtract $m$ isolated helium bindings. Helium has zero response. The table gives **positive penalty magnitudes** multiplying $\gamma$, with binding in MeV. Negative observed relative binding means breakup into alphas is energetically open.

| Nucleus | AME2020 | Test 02 | Uniform B | Uniform J | Local B | Local J |
|---|---:|---:|---:|---:|---:|---:|
| Be-8 | −0.091840 | 6.403661 | 16/21 | 5/7 | 8/9 | 7/9 |
| C-12 | 7.274748 | 14.722474 | 16/11 | 47/33 | 16/9 | 14/9 |
| O-16 | 14.436666 | 23.828835 | 32/15 | 32/15 | 8/3 | 7/3 |

Every column has oxygen to beryllium penalty ratio at least $14/5$. A nonnegative combination retains that inequality. The ratio required by the data is 1.446. Even imposing only the breakup sign forces oxygen below $23.828835-(14/5)6.403661\simeq5.899$ MeV. For local balance alone the ratio is 3 and the ceiling is 4.618 MeV. This extends [Test 24](../test-24-alpha-thresholds/) to both pairings, local balance and mixtures.

For a separate dimensional check, take Paper XI's $C=17m_ec^2/4=2.17174554$ MeV per response unit. This is a trial assumption. Across **all labels** at $A=8,Z=4$ the largest possible $R$ is $4/3$ for either rule. Even the most favorable assignment leaves at least $6.403661-4C/3=3.508000$ MeV of relative binding. Any single-rule scale allowing breakup must exceed 4.802746 MeV per unit. This last statement assumes the same minimum masks and normalization.

## Comparison across the sector

The sample is the same retrospective unmarked AME2020 subset as [Test 25](../test-25-chamber-transfer/). Values below are MAE in MeV. The six-mass statistic uses the same stencil on each parity lattice and shares many masses between rows. No calibration, new zinc offset or additional parity term was applied.

| Quantity | Rows | Test 02 | Uniform B | Uniform J | Local B | Local J |
|---|---:|---:|---:|---:|---:|---:|
| Total binding | 472 | 6.194 | 16.068 | 16.072 | 18.620 | 17.256 |
| Six-mass contrast | 216 | 1.621 | 1.624 | 1.622 | 1.757 | 1.677 |

The baseline already underbinds by 5.775 MeV on average. A positive penalty worsens that mean bias. Even-even contrast MAE alone improves slightly under local exchange, from 1.3832 to 1.3787 MeV, while RMSE increases from 2.2588 to 2.3028 MeV. All four trial rules give negative changes at both mass-62 centers. The required changes are +0.670887 and −0.368757 MeV. Thus the sign conflict also persists under every nonnegative mixture.

These limits are conditional on the specified baseline and placement rules. A physical conversion and a mechanism correlating different quartets remain open. Run **python verify_energies.py --plot** in this folder after the preceding lab tests.
