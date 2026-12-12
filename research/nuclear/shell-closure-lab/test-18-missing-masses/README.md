# Test 18 · Recovering a missing mass

**Completed. The planned selector wins on global RMSE alone. Valence distance warrants a separate test.**

[Protocol](../PROTOCOL_16_18.md) · [Verifier](verify_recovery.py) · [Individual predictions](predictions.csv) · [Scores](results.json)

## Hypothesis

Can choosing the sharing rule on separate element groups improve recovery of a single hidden mass? Use the same held-out element groups and training exclusions as Test 17. Only the sharing shape and coefficient are selected across bands. Interpolation uses other observed nuclei, including neighbors in the same band.

## Method and identity

Let $b$ denote the binding vector and $g$ the chosen binding model before fitting the additive remainder. For the projector $P$ in [Test 16](../test-16-interaction-map/) consider changing only entry $i$ to minimize $\|P(b-g)\|^2$. Differentiation and $P^2=P$ give

$$\widehat b_i=b_i-\frac{[P(b-g)]_i}{P_{ii}}=g_i-\sum_{j\ne i}\frac{P_{ij}}{P_{ii}}(b_j-g_j).$$

This minimizes the remaining sum of squares after fitting all row, column and mass-number effects. The optimum is unique precisely when $P_{ii}>0$. Otherwise the single-site direction is itself in the additive span. The verifier explicitly zeros the diagonal of the prediction weights, checks additive functions are reproduced, and confirms 19 explicit least-squares refits including both additional sites. It also perturbs all excluded contrasts and checks that selection and coefficients are unchanged.

For the local method replace $P$ by $D_{400}^TD_{400}$. The denominator counts available local rectangles, and the result averages the five-neighbor predictions obtained by solving each of the relevant six-point equations separately. Both methods use fixed weights across candidates. The purely additive reference uses $g=0$. Zero sharing uses Test 02. The prediction and error uncertainty columns propagate marginal mass errors by the Euclidean norm and absolute sum under fixed weights and coefficients. Training variability and model errors are excluded.

## Observations

| Model | Global MAE, 655 | Global RMSE | Local MAE, 653 | Local median absolute error |
|---|---:|---:|---:|---:|
| Additive | 0.71172 | 1.49264 | 0.43714 | 0.08416 |
| Zero | 0.61714 | 1.00235 | 0.36850 | 0.09284 |
| Constant | 0.56597 | 0.93986 | 0.36129 | 0.08809 |
| Selected | 0.58015 | 0.93292 | 0.36338 | 0.08717 |
| Valence distance, exploratory | 0.52604 | 0.89762 | 0.35825 | 0.08338 |

All errors are MeV. The wider contrasts allow estimates for barium-114 and barium-150. Eight nuclei remain unidentified. On the same 653 sites the global constant error is 0.56485 MeV. Omitting tin development targets and equal-count targets gives global constant, selected and valence errors of 0.51799, 0.53688 and 0.48308 on 624 sites.

The local constant prediction misses tin-132 by −0.0246 MeV and oxygen-16 by −2.5957 MeV. Its worst absolute error is 10.1660 MeV. The median alone would hide the large misses.

## Summary and reproduction

The selector fails both MAE criteria. The last row is a diagnostic added after Test 17, with coefficients learned on the other element groups. The evaluation uses prior measured neighbors and cannot be compared directly to stand-alone mass models. Run `python test-18-missing-masses/verify_recovery.py` after Test 17.
