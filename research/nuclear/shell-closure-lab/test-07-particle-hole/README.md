# Test 07 · Can the direction of filling explain tin-132?

**Completed · Tin diagnostics passed, transfer criterion failed**

[Plan recorded before scoring](PROTOCOL.md) · [Figure PDF](direction.pdf) · [Results](results.json) · [Closure contrasts](closure-rectangles.csv) · [All comparisons](comparisons.csv) · [Verifier](verify_direction.py)

## Hypothesis

The [tin asymmetry](../test-06-tin-asymmetry/) might reflect whether a pair is entering a nearly empty shell or leaving a nearly full one. The previous squared contrast is identical at complementary filling fractions. Retaining the sign of $2f-1$ distinguishes the two. Tin motivated the direction of the trial, so matching it is a diagnostic.

## Method

Use the [Test 03](../test-03-shell-occupancy/) penalty on the fixed Test 02 baseline. For an occupied fraction $f=k/L$ write $u=Lf(1-f)$, and similarly $g,v$ for neutrons. The trial adds $C H(u,v)w(f,g)$ with $H=uv/(u+v)$, zero at zero denominator, and $C=2.17174554$ MeV. At any closed shell the contribution vanishes. Only even-even nuclei enter this test.

Represent the two possible outcomes of sampling a slot by amplitudes $(\sqrt{1-f},e^{i\phi}\sqrt f)$. Assume independent sampling and allow the joint response whenever at least one slot is occupied. The squared weight of the three accepted states is

$$w=(1-f)g+f(1-g)+fg=1-(1-f)(1-g).$$

The phase drops out. The choice to exclude the double vacancy and the energy scale are hypotheses. This calculation supplies no microscopic phase law. There are no fitted coefficients. Controls use $w=0,1,3/4$ or the reversed selection $1-fg$.

### Why a two-valued relative phase fails

Consider instead constant nonnegative weights $a$ for matching occupancy signs and $b$ for opposite signs. This includes any nonnegative gain determined solely by relative phase when each sign maps to the same two phases for both species and the gain is even in phase difference. At tin the proton loads are $10/11,15/16$ and the neutron loads are $15/16,21/22$. Substituting into $H$ gives the predicted left minus right residual height

$$C\left(-\frac{11}{962}a-\frac{45}{14432}b\right)\le 0.$$

The required difference is positive. No choice of those two weights can match the ordering. The proposed occupation rule distinguishes the two matching-sign combinations instead.

## Observations

![Tin gap residuals resolved by neutron side](direction.png)

The required additional heights above cadmium and tellurium are 1.961779 and 1.105535 MeV. The new model gives 1.920131 and 1.066327 MeV. Their difference is **0.853804 MeV against 0.856243 MeV**. The two-height mean absolute error (MAE) falls from 0.496 to **0.0404 MeV**, below the Test 06 bound because the rule depends directly on filling fraction as well as load.

For each corner $i,j=\pm2$, apply the four-mass difference to the binding residual $B-B_h$ relative to the Test 02 hybrid,

$$R_{ij}=r(50+i,82+j)-r(50+i,82)-r(50,82+j)+r(50,82).$$

These oriented differences have no factor of one quarter. The two corners in each row sum to the corresponding height. The shared term vanishes along the central row and column, leaving one predicted contribution per corner. In the CSV, neutron step zero denotes a row sum.

| Proton neighbor | Neutrons | Required (MeV) | Predicted (MeV) | Error (MeV) |
|---|---:|---:|---:|---:|
| Cd | 80 | 0.9562 | 0.9966 | +0.0405 |
| Cd | 84 | 1.0056 | 0.9235 | −0.0821 |
| Te | 80 | 0.6373 | 0.9584 | +0.3211 |
| Te | 84 | 0.4683 | 0.1080 | −0.3603 |

The four-corner MAE is 0.2010 MeV, versus 0.2479 for full sharing and 0.2200 for a constant three-quarter weight. Both tin checks pass, although the two tellurium errors cancel almost completely.

### Transfer to other nuclei

Exclude the six-mass comparisons containing any of the nine tin-region masses or any $N=Z$ nucleus. This leaves 415 of 474 changes in the neutron gap when adding a proton pair. The matched subset requires every mass in range and in both reference tables. Values are MAEs in MeV.

| Rule | 415 changes | 346 matched changes | All 551 neutron gaps |
|---|---:|---:|---:|
| No sharing | 0.28759 | 0.28264 | 0.58194 |
| Full sharing | 0.28974 | 0.27367 | 0.65626 |
| Constant three-quarter weight | 0.28467 | 0.27082 | 0.60975 |
| Reversed direction | 0.28898 | 0.27461 | 0.63010 |
| Directional rule | 0.28819 | 0.27415 | 0.60519 |
| Liquid drop with equal-count bonus | 0.20855 | 0.20258 | 0.75489 |
| FRDM2012 | — | 0.32353 | — |
| HFB-14 | — | 0.37577 | — |

Across the other complete nine-mass neighborhoods the predicted sign is wrong for oxygen-16, calcium-40 and calcium-48. At lead-208 the sign agrees but the predicted difference is 0.922 MeV versus 0.229 MeV. The upper lead neighbor is outside the paper's mass range. For 526 mixed differences the directional MAE is 0.1590 MeV against 0.1563 for full sharing. All samples reuse AME2020 and comparisons overlap.

### Shared-mass uncertainty

The [nine source uncertainties](../data/ame2020-tin-uncertainties.csv) come from the same [AME2020 mass table](../data/SOURCES.md). For coefficients $c_i$ after combining repeated masses, independent errors give $\sqrt{\sum c_i^2\sigma_i^2}$, and arbitrary correlations give an upper bound $\sum |c_i|\sigma_i$ on the standard deviation. The three tin masses cancel exactly in the left minus right difference. The respective estimates in MeV are 0.07535 and 0.12020 for the left, 0.00876 and 0.02025 for the right, and **0.07547 and 0.12247** for their difference. The 0.00244 MeV mismatch in the difference is much smaller than the independent-error estimate. No full covariance matrix or baseline uncertainty was used.

## Findings

The new rule passes both local criteria and fails the prespecified transfer criterion. The sign reversal control is competitive outside tin. Neither this score nor the two totals establishes that the rule captures the individual proton and neutron contributions.

## Summary

**Retain the four corner differences as the diagnostic.** The two totals alone conceal large compensating errors. Keep the previous models as controls. A stronger test is whether a common exchange-symmetric response can accommodate the two opposite corners at all.

## Reproduction

From the lab root run **python test-07-particle-hole/verify_direction.py --plot**. It checks 663 even-even masses and 1,551 comparisons against Test 03. The optional [extraction script](extract_uncertainties.py) takes the original AME2020 mass-list path as its argument and verifies its digest.
