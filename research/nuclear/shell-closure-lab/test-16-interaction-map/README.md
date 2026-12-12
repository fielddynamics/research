# Test 16 · Mapping the nonadditive component

**Completed. The map is invariant under a change of complete contrast basis. Constant sharing gives the lowest projected RMS among the six fixed models.**

[Protocol](../PROTOCOL_16_18.md) · [Verifier](verify_map.py) · [Site values](map.csv) · [Scores](results.json) · [Figure PDF](interaction-map.pdf)

## Hypothesis and method

The 403 comparisons from [Test 13](../test-13-mixed-asymmetry/) span the deviations from $u(Z)+v(N)+w(A)$ on 663 measured even-even nuclei. Different bases can give different raw RMS values. Does the constant sharing improvement survive a comparison weighting every nucleus equally?

Let $D$ hold the 403 rows and $U$ the indicator columns for each Z, N and A. With $y=$ AME2020 binding minus Test 02, define

$$P=D^T(DD^T)^{-1}D=I-UU^+,\qquad r=Py.$$

The superscript $+$ denotes the Moore–Penrose inverse. The equality follows from $DU=0$ and the complementary ranks 403 and 260. Replacing $D$ by $TD$ for invertible $T$ leaves $P$ unchanged. Every solution of $Dx=Dy$ equals $r$ plus a vector orthogonal to it, so $r$ is the unique solution of minimum Euclidean norm. The verifier uses QR, independently projects out $U$, changes the contrast basis and solves the minimum-norm system.

![Observed and predicted projected components on a common color scale](interaction-map.png)

## Observations

| Model above Test 02 | Projected RMS, MeV | Projected MAE, MeV |
|---|---:|---:|
| Zero sharing | 0.49783 | 0.35158 |
| Constant three-quarter | **0.45905** | **0.32003** |
| Directional | 0.48024 | 0.34299 |
| Three faces | 0.49856 | 0.34936 |
| Dynamic throat | 0.51323 | 0.35912 |
| Initial gate current | 0.47817 | 0.33435 |

The denominator is 663 throughout. Of these, 653 participate in local comparisons. The three wider rows bring coverage to 655 and add 1.024% of the squared residual norm after orthogonalizing against the 400 local rows. The independent-mass noise estimate is 0.04366 MeV RMS. The site table records both the Euclidean norm and absolute sum of each row of $P$ multiplied by the marginal mass errors, allowing arbitrary correlations in the second case. No model uncertainty is included.

The measured and constant-sharing projections are +0.549 and +0.297 MeV at oxygen-16, +1.584 and +1.011 at tin-132 and +1.267 and +0.949 at lead-208. A positive projected value can occur even where the original sharing term vanishes because the projection subtracts a function determined across the grid. Helium-4 and seven heavy nuclei have zero columns in $D$. Their zeros convey no information about binding.

## Summary and reproduction

Constant sharing reduces projected RMS by 7.8%. The residual includes every departure from the assumed additive class, including misspecified charge effects and measurement noise. It cannot establish a specific interaction mechanism or unique physical partition of energy. Run `python test-16-interaction-map/verify_map.py --plot` after Tests 01–15.
