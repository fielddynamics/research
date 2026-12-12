# Test 29 · Four helium nuclei, π and the 64-cell comparison

[One-page PDF](packing.pdf) · [Verifier](verify_packing.py) · [Ratios](ratios.csv) · [Four-child comparisons](partitions.csv) · [Increments](increments.csv) · [Neighboring masses](closure.csv) · [Results](results.json)

**Question.** Does the same geometry imply the same binding gain at the next level? The π expression below was constructed after examining oxygen. This is a retrospective test of transfer. All MeV values use the lab's AME2020 neutral atomic mass convention, with positive binding and central values. The reconstruction compares states at fixed total proton and neutron counts. It assumes no particular reaction history.

![A test of fourfold scaling, the two balanced zinc inventories and differences in separation energies.](packing.png)

## 1. Identify the energy being compared

The binding of helium-4 is 28.295662378 MeV, giving 113.182649512 MeV for four isolated helium nuclei. Oxygen-16 binds by 127.619315162 MeV. The difference of **14.436665650 MeV** is 12.755193% of the four inputs or 11.312289% of the final binding. Dividing by six gives 2.406111 MeV per link if all the gain were allocated equally across a tetrahedron's edges. Such a division is accounting. The unbound Be-8 pair already makes a universal positive bond increment implausible.

There are three distinct discrepancies.

| Definition | MeV | As % of one helium binding | As % of four |
|---|---:|---:|---:|
| [Test 28](../test-28-equilibrium-bound/) conditional oxygen lower limit minus observation | +0.516105 | 1.8240 | 0.4560 |
| [Test 27](../test-27-quartet-curvature/) observed third difference minus the baseline | −6.535494 | −23.0972 | −5.7743 |
| Test 02 prediction of the four-alpha threshold minus observation | +9.392169 | 33.1930 | 8.2982 |

The Test 02 **total** oxygen binding is actually low by 2.098887 MeV. The sign reverses in the threshold because helium is low by 2.872764 MeV, counted four times. With $r_i=B_{\rm measured}-B_{02}$ the threshold excess is $4r_{\rm He}-r_{\rm O}$. This is a substantial helium reference effect.

**Why 0.516105 cannot be read directly as a particle or resonance energy.** Write $e_m$ for the reduction needed in the Test 02 prediction relative to $m$ isolated alphas. The Test 28 inequality gives the conditional gap $(3e_2-5e_3+2e_4)/2$ when beryllium and carbon are matched. A weaker certified inequality yields 0.039992 MeV instead. Neither bound is an estimate of an exact fitted optimum. Removing the equal-inventory contact from the baseline as a sensitivity check adds $(m-1)C$ to $e_m$. The same signed bound then changes by $-C/2$ to −0.569768 MeV. A negative lower bound no longer forces an overshoot. The original Test 02 baseline is retained in all reported comparisons.

## 2. What π buys at the first scale

Use the [earlier tetrahedral drive](https://github.com/fielddynamics/research/blob/main/research/isobar-contrast/TETRAHEDRAL_DRIVE.md) value $\epsilon=(\sqrt5-2)/2$ and $w=\epsilon B_\alpha=3.339849895$ MeV. A one-turn comparison $w/(2\pi)=0.531554$ MeV lies 0.015449 MeV above the Test 28 limit. The limit is 97.094% of that comparison. No dynamics here derives a division by the angular period.

There is a closer numerical relation to the **observed gain**. The remaining energy above four individual terms is $14.436666-4w=1.077266$ MeV. In units of $w$ this is 0.322549, near $1/\pi=0.318310$. Therefore test one common term on top of four individual contributions,

$$Q_{\rm trial}=\left(4+\frac1\pi\right)w
=\epsilon\left(1+\frac1{4\pi}\right)\sum_{i=1}^4 B_i.$$

For oxygen this gives **14.422507 MeV**, 14.159 keV low (0.0981% of the gain). The right side is how the trial is extended to arbitrary children. Its form was suggested by the observed number. The formula has no independent derivation from the π address walk, which orders hexagrams without assigning MeV.

| Comparison | Extra binding, measured | π trial | Signed error as % of gain |
|---|---:|---:|---:|
| Four He-4 to O-16 | 14.4367 | 14.4225 | −0.10% |
| Four Be-8 to S-32 | 45.7822 | 28.7982 | −37.10% |
| Four C-12 to Cr-48 | 42.8213 | 46.9755 | +9.70% |
| Four O-16 to Ge-64 | 35.3675 | 65.0485 | +83.92% |

Be-8 denotes the resonance mass. Only the first and last rows compare adjacent complete recursive levels. Both have six links between four subgroups. The fractional gain falls from 12.7552% to 6.9283%, a factor of 0.54318. A scale-independent fractional gain fails. The figures include Coulomb energy, antisymmetrization and shell effects present in physical masses. No assumption has isolated a net geometric force.

## 3. A concrete packing hypothesis for zinc

At depth three a [TetB chamber](../test-20-tetb-chamber/) has 64 addresses in four 16-cell corners. Each exterior face touches 27 cells. Each quartet has six internal contacts. A corner has $4\times6+6=30$ contacts. The full chamber has $4\times30+6=126$. These are geometric counts under the proposed contact model. The hypothesis assigns one nucleon to each occupied cell.

With equal inventories, four helium-sized quartets make the inventory of O-16. Four O-16 inventories have 32 protons and 32 neutrons, hence **Ge-64**. Zinc-64 has 30 and 34. Within this bookkeeping it can fill the chamber while retaining a nonzero species imbalance. The lab's original Paper XIII reference of 8.756 MeV per nucleon differs from the AME2020 zinc value of 8.735906. The latter is used for every measured comparison.

**Local rule.** In each full quartet let $q=N-Z$ and minimize $\sum q^2$ subject to the zinc inventory. For even integer $q$, $q^2\ge2q$ with equality at 0 or 2. The total imbalance is four, so the minimum cost is eight. Exactly 14 quartets have $(Z,N)=(2,2)$ and two have $(1,3)$. This is a way of assigning labels, without asserting that either type of quartet exists as a separate bound object inside zinc.

The two changed quartets can be chosen in 120 ways. A second constraint at the 16-cell scale distinguishes two patterns.

| Changes | Corner inventories | Choices | $\sum Q_i^2$ at corner level | Binding of separated references | Zn excess |
|---|---|---:|---:|---:|---:|
| Same corner | 3 O-16 and 1 C-16 | 24 | 16 | 493.610819 | 65.487144 |
| Separate corners | 2 O-16 and 2 N-16 | 96 | 8 | 491.200136 | 67.897828 |

The last column depends on the reference decomposition. These two values describe **the same zinc ground-state binding**, 559.097964 MeV. The counts alone supply no probabilities. The separated references favor the same-corner allocation by 2.410683 MeV. N-16 has odd proton and neutron numbers, so conventional nuclear pairing is a relevant competing explanation.

**Candidate energy competition.** For each allocation write the trial binding as the sum of reference bindings plus a common contribution minus $\lambda\sum Q_i^2$, where $Q_i=N_i-Z_i$ in each corner. Then the same-corner advantage is $2.410683-8\lambda$ MeV. Separate corners win above **0.301335 MeV** per squared imbalance unit. Below it, a paired arrangement wins. The crossing assumes that all other intercorner contributions are equal. It can shift if the configurations differ in Coulomb, exchange or resonant coupling. The zinc mass alone cannot determine $\lambda$ or the internal arrangement. A meaningful next test would compute the difference of intercorner energies independently, including the effect of pairing.

## 4. A closure check without assigning any internal clusters

At fixed neutron excess define $G_\alpha=2B(Z,N)-B(Z-2,N-2)-B(Z+2,N+2)$. This is the decline in the alpha separation energy across a nucleus. The helium reference cancels. A positive value means that removing an alpha from the center costs more energy than removing one from the next heavier neighbor.

| Center | AME2020 $G_\alpha$ in MeV | Test 02 in MeV |
|---|---:|---:|
| O-16 | 2.4321 | −0.3801 |
| Ni-64 | 2.7777 | 4.0499 |
| Zn-64 | 0.5560 | 3.8891 |
| Ge-64 | 0.2671 | 3.8221 |

The neighboring A = 68 baseline values use the existing sector continuation. The measured comparison uses only the atomic masses. At exactly the same address count the strength changes substantially. Ni-64 is stronger than either Zn-64 or Ge-64 by this measure. Its proton count of 28 is a conventional shell closure. Total capacity alone cannot explain the pattern.

**Reproduce.** Run **python verify_packing.py --plot** in this folder after Tests 01–28. The [ratios](ratios.csv), [partitions](partitions.csv), [increments](increments.csv) and [neighbor check](closure.csv) retain all calculated comparisons. Outcomes are exploratory. The small oxygen residual is a numerical coincidence until a common energy law can predict further cases.
