# Does the same sequence of proton additions recur after tin and lead?

**An empirical comparison in AME2020.** Starting from Sn-132 and Pb-208, adding four proton pairs at fixed neutron number reduces the two-neutron gap by 2.477 and 2.518 MeV respectively. The individual steps also resemble one another. The agreement deteriorates when removing a pair, and the same accuracy does not extend to the lighter closures. This study separates a measurable change in the interaction from its possible interpretation in the Sierpiński walk.

![Gap loss at fixed neutron number and four element holdouts](walk-transfer.png)

[Counting rule](SIERPINSKI_COUNTS.md) · [Sample and earlier tests](ALPHA_ISOBARS.md) · [Python calculation](verify_walk_transfer.py) · [All results](walk-transfer.json)

## Which part of the walk repeats?

[Paper XI](../../papers/11-nuclear-shells-tetrahedral-packing/letter.tex) and [Paper XIII](../../papers/13-nuclear-binding-bidirectional-sst/letter.tex) use the gated tetrahedral counts $M(n)=2[\binom{n+2}3-\mathbf1_{n\ge4}\binom n2]$. Consider successive pairs $(Z_0,N_0)=(M(n),M(n+1))$. For $(50,82)$ and $(82,126)$, set $j=(Z-Z_0)/2$ and keep $N=N_0$. The matched elements differ by 32 protons and 44 neutrons. The proton shift is $f(6,-1)+1=32$, two 16-address faces, also the period of the original three landmark counts. These are the two heaviest consecutive pairs of closures with measured neighborhoods in the sample.

This motivates matching the two walks by proton-pair position. There is a competing explanation. A conventional account of nuclear [shell evolution](https://doi.org/10.1103/RevModPhys.92.015002) also makes positions relative to shell boundaries relevant. The observed similarity does not choose between microscopic explanations. In particular, the original landmarks are identical at $Z=50$ and $52$, despite their different gaps. A count of completed landmarks alone loses information.

Define $D(Z,N)=2B(Z,N)-B(Z,N-2)-B(Z,N+2)$ from evaluated total binding. This empirical two-neutron gap includes collective and pairing effects. It is not a direct measurement of a single-particle level spacing.

| $j$ | $N=82$ | $D$ (MeV) | $N=126$ | $D$ (MeV) | Difference (MeV) |
|---:|---|---:|---|---:|---:|
| −1 | Cd-130 | 4.531520 | Hg-206 | 3.935900 | 0.595620 |
| 0 | Sn-132 | 6.527132 | Pb-208 | 4.983103 | 1.544029 |
| 1 | Te-134 | 5.454028 | Po-210 | 4.067505 | 1.386523 |
| 2 | Xe-136 | 4.760262 | Rn-212 | 3.394010 | 1.366252 |
| 3 | Ba-138 | 4.368628 | Ra-214 | 2.907223 | 1.461405 |
| 4 | Ce-140 | 4.049691 | Th-216 | 2.464605 | 1.585086 |

The distinction between Te-134 and Te-132 matters. Te-134 stays on the $N=82$ line. Te-132 moves down one neutron pair to keep the mass number equal to Sn-132.

## What the differences tell us about the interaction

Use the standard mixed mass difference for even-even nuclei,

$$
\delta V_{pn}(Z,N)=\frac{B(Z,N)-B(Z-2,N)-B(Z,N-2)+B(Z-2,N-2)}4 .
$$

Subtraction gives an exact identity,

$$
D(Z-2,N)-D(Z,N)=4[\delta V_{pn}(Z,N+2)-\delta V_{pn}(Z,N)].
$$

The right side compares the contribution of the same added proton pair immediately above and below the neutron boundary. The script checks the algebra symbolically and on all 474 available neighboring pairs. The table gives the difference inside the brackets, in MeV.

| Proton pair added | Tin region | Lead region |
|---:|---:|---:|
| 1 | 0.268276 | 0.228900 |
| 2 | 0.173442 | 0.168374 |
| 3 | 0.097908 | 0.121697 |
| 4 | 0.079734 | 0.110655 |

In both regions the change is largest for the first proton pair, then falls. The mixed difference is a diagnostic of the binding surface, with no assumption about literal alpha clusters.

A stronger constraint follows by defining the same-mass contrast
$U(Z,N)=D(Z,N)-D(Z+2,N-2)$. For every separable law $B(Z,N)=g(Z+N)+p(Z)+q(N)$, the $p$ term drops out of each $D$, the $g$ term cancels in $U$, and $U$ depends only on $N$. Therefore $U(Z+2,N)-U(Z,N)=0$ for *any* choice of these three functions. At the first proton addition this change is −1.126946 MeV after Sn and −1.013832 MeV after Pb. The second changes are −0.712592 and −0.711680 MeV. Thus independent contributions from total mass, proton count and neutron count cannot account for the pattern. Coulomb and asymmetry energies already produce joint dependence, so this test alone cannot identify an additional force.

## Withholding complete element chains

For each region define rows $X_{rj}=D(Z_0+2j,N_0-2r)$, $r=0,1$, with $j=0,\ldots,4$. Use the corresponding lead-region rows $Y$ to estimate the tin-region rows $X$. For each comparison $j=0,\ldots,3$ remove **all isotopes** of the two target elements from the mass table before recomputing the input gaps. The three remaining positions $T$ supply two empirical offsets,

$$
\widehat X_{rk}=Y_{rk}+\frac{1}{3}\sum_{i\in T}(X_{ri}-Y_{ri}),\qquad
\widehat U_j=\widehat X_{0j}-\widehat X_{1,j+1}.
$$

The row shape comes from the heavier nuclei. The two offsets are estimated from data, with no fitted slope. For Sn and Te the only lighter-region inputs are Xe, Ba and Ce. The heavier region supplies Pb, Po, Rn, Ra and Th. The inferred shifts are +1.470914 and −0.397584 MeV.

| Withheld elements | $A$ | Estimated $U$ | AME2020 $U$ | Error (MeV) |
|---|---:|---:|---:|---:|
| Sn and Te | 132 | 6.054915 | 6.037450 | +0.017465 |
| Te and Xe | 134 | 5.101953 | 4.910504 | +0.191450 |
| Xe and Ba | 136 | 4.344062 | 4.197912 | +0.146151 |
| Ba and Ce | 138 | 3.658141 | 3.819671 | −0.161530 |

For the first comparison the individual estimated gaps are 6.454017 and 0.399102 MeV. Their errors of −0.073115 and −0.090580 MeV partially cancel. The first result is therefore more accurate than either component. Reversing the two regions negates every transfer error algebraically and adds no independent validation.

### Controls on exactly the same withheld positions

| Method | Mean absolute error for the four tin-region contrasts (MeV) |
|---|---:|
| Copy the lead-region gaps directly | 1.814491 |
| Mean of remaining positions in each row | 1.148100 |
| Straight line in pair count | 0.690383 |
| Quadratic in pair count | 0.310994 |
| Offset and slope in $\mu_b(j^2)$ | 0.236666 |
| Offset and slope in cumulative vacancy | 0.201251 |
| Offset and slope in $\log(1+j)$ | 0.142973 |
| Lead-region shape plus two offsets | 0.129149 |

Each fitted curve uses the three remaining positions separately per row. A logarithmic curve is competitive. Removing the [repository liquid-drop terms](../matter/gfd_bethe_weizsacker_energy_binding/gfd_bethe_weizsacker.py) before transfer and restoring them afterward gives 0.120977 MeV. Only terms varying within a mass number matter to this comparison.

The [43-row theory extract](walk-theory-controls.csv) gives direct [FRDM(2012)](https://arxiv.org/pdf/1508.06294) and [HFB-14](https://www-nds.iaea.org/RIPL-3/masses/mass-hfb14.dat) controls of 1.099049 and 1.001384 MeV respectively on these four contrasts. Those are global model outputs. Our local estimate uses measured nearby masses and a pattern chosen after inspecting both chains. The inputs and scope are different. These four overlapping retrospective comparisons cannot establish superior general prediction or statistical significance.

### Test of a specific Sierpiński mechanism

Suppose each successive proton pair restarts the walk index at the closed shell, then advances it by one. From $x(1-\mu_b)^2=\mu_b$ the vacancy at step $i$ is $v_i=2/(1+\sqrt{1+4i^2})$. Try charging one Paper XI scale $C=17m_ec^2/4$ times this vacancy for each step. The choice of a pair as a step and the energy assignment are new hypotheses. Neither follows from the count.

The predicted gap losses $C\sum_{i=1}^j v_i$ are 1.342, 2.190, 2.803 and 3.283 MeV. The last exceeds both measured losses by more than 0.76 MeV. Applying that fixed shape and scale to both rows with fitted intercepts gives a four-contrast MAE of 1.088669 MeV. The decline is qualitatively correct. Its normalization and the assumption of equal responses above and below the boundary fail this test.

### Where the resemblance ends

* The unpermuted order gives the smallest contrast error of the 120 common permutations of the five donor positions. The next error is 0.210473 MeV. These permutations disrupt smoothness too, so this is a diagnostic of ordering.
* Of all 14 complete five-position alignments available at these two neutron boundaries, the starts $Z=50,82$ give the smallest error. Starting one pair earlier at $48,80$ preserves the 32 shift but increases the MAE to 0.478710 MeV.
* Comparing just the closed neutron row, with one element omitted per comparison, gives 0.095899 MeV MAE at $82,126$. Among 15 comparisons of consecutive-closure regions with at least three common positions in $j=0,\ldots,4$, the next best is $50,82$ at 1.116245 MeV. Coverage and shell size vary. This scan uses a different target from the four contrasts above.
* Extending the same offset from the particle side to one pair below Pb estimates 3.062861 MeV at Hg-206. The measured gap is 3.935900 MeV. A rule using the absolute distance from a closure would lose this asymmetry.

## A test beyond the matched window

**Follow-up with odd elements.** The [Ac-217 comparison](PAIR_RESPONSE.md#what-would-distinguish-the-extrapolations) shows that the estimate below requires a negative odd-proton offset. If the positive sign seen at all five available odd centers on the $N=126$ row persists, the U-218 gap would instead be below 2.091923 MeV.

At $j=5$, Nd-142 supplies a measured gap of 3.894836 MeV. Adding the mean lead-minus-tin offset over all five preceding positions yields **2.426177 MeV for the empirical two-neutron gap centered at U-218**. U-220 is absent from the non-extrapolated input sample. This estimate is conditional on continuation across the next pair, with no claim about the current availability of other evaluations. Using one offset at a time gives 2.310 to 2.529 MeV. That range is a sensitivity check, not a confidence interval.

Holding the last value gives 2.465 MeV, straight-line extrapolation gives 1.704 MeV, FRDM gives 2.870 MeV and HFB-14 gives 4.620 MeV. The near agreement with holding the last value limits how decisively one additional measurement could distinguish the empirical rules.

## Reproduction

From the repository root with NumPy, SciPy, SymPy and Matplotlib, run

~~~sh
cd research/isobar-contrast
OPENBLAS_NUM_THREADS=1 python verify_walk_transfer.py --json walk-transfer.json --figure walk-transfer.png
~~~

The script uses the [previously checked AME2020 inputs](ALPHA_ISOBARS.md#reproduction-and-data). The theory control rows are the union of $Z=Z_0+2j$ for $0\le j\le4$ and $N=N_0-4,N_0-2,N_0,N_0+2$ in both regions, plus the three uranium positions. They contain model atomic mass excesses in MeV from the normalized tables identified by [Proof 28 source hashes](../../proofs/isobar-error-floor/data/SOURCES.md). The verifier differences negative mass excesses for these controls because the free-nucleon reference terms are affine. All reported errors use unrounded values before display.
