# Test 57 · A silent centre can belong to the brightest face

**Completed · Exact intensity identities, conditional upper bound and numerical checks**

[Task](TASK.md) · [Summary PDF](settlement.pdf) · [Weights](weights.csv) · [Energy bounds](bounds.csv) · [Python](verify_intensity.py)

![Centre and face weights with energy comparisons](settlement.png)

## Hypothesis

[The native scalar energy](../test-55-native-settlement/) cannot separate circulation from standing at a fixed profile. Could a real, collective face response of the form in [Proof 27](https://github.com/fielddynamics/research/blob/970073e/proofs/collective-tetrad-settlement/PROOF.md) explain the [carbon–oxygen residual](../test-44-oxygen-screening/) instead? The target was previously inspected. This exploratory comparison introduces three assumptions.

1. Use the four normalized intensities minus their common mean as the real dimensionless drive, with unit multiplier.
2. Use one collective response for the entire distribution. There is no sum of independent site costs.
3. Use [Paper XI's scale](../../../isobar-contrast/LOADING_SCALE.md) of 2.17174554 MeV per unit as a trial. No mapping from the graph to this unit has been established.

## Method · Count the whole face

Use the notation of [Test 55](../test-55-native-settlement/) with unit $z$ and $x^\dagger Gx=1$. Put $q=Sz$ and $p_i=|q_i|^2/4$. These are the four centre shares conditional on nonzero centre power. For zero centre power $p_i$ still defines an orientation pattern. Let $f_i$ be the fraction of a chamber's intensity in centre $i$ **and** its three outgoing tiles. Since $\sum q_i=0$ and $\sum|q_i|^2=4$,

$$4f_i=|x_3q_i|^2+\sum_{j\ne i}|x_1q_i+x_2q_j|^2
=4|x_2|^2+(1-4|x_2|^2)|q_i|^2.$$

Thus $f_i-1/4=\beta(p_i-1/4)$ with $\beta=1-4|x_2|^2$. At the synchronized profile $X$, **$\beta=-71/154$**. Counting all the tiles reverses which faces are above average.

| State | Centre 0 | Each other centre | Whole face 0 | Each other face |
|---|---:|---:|---:|---:|
| Standing | 75% | 8.333% | 1.948% | 32.684% |
| Winding either way | 0% | 33.333% | 36.526% | 21.158% |
| Original axis pair | 25% | 25% | 25% | 25% |

## Exact bound for arbitrary superpositions in this sector

Write $R(p)=\|p-\mathbf1/4\|_2$. The three columns of pair products $S_{ia}S_{ib}/2$ for $a<b$ are orthonormal. Expanding the squared amplitudes gives

$$R(p)^2=\sum_{a<b}[\mathrm{Re}(\bar z_a z_b)]^2
\le\sum_{a<b}|z_a|^2|z_b|^2\le 1/3.$$

More precisely, $4R(p)^2+\|\mathrm{Im}(\bar z\times z)\|^2=2(1-\sum_a|z_a|^4)$. At equal axis magnitudes the winding maximizes the circulation vector and reduces the contrast radius from $1/\sqrt3$ to $1/(2\sqrt3)$. For the original two-axis control $R=0$ despite nonzero circulation.

The bound extends to states whose orientation and profile do not factor. In one chamber let $B_i$ contain the four rows of the unscaled embedding on face $i$. Let $E=e_2e_2^T$ for the second profile component and $D=G-4E$. Direct multiplication gives

$$B_i^TB_i=S_i^TS_i\otimes D+4I_3\otimes E,\quad
\sum_i B_i^TB_i=4I_3\otimes G,\quad
\frac{\det(D-\lambda G)}{\det G}=(1-\lambda)^2(-1/2-\lambda).$$

In a $G$-orthonormal eigenbasis of $D$ relative to $G$, both $D$ and $E=(G-D)/4$ are diagonal. The normalized contrast is therefore a convex combination of $\lambda_j(p(z_j)-\mathbf1/4)$ with $\lambda_j=1,1,-1/2$, each weight equal to the fraction of the squared coefficient norm in that profile. The triangle inequality gives $R(f)\le1/\sqrt3$. The proof applies separately in each populated chamber, including arbitrary mixtures of exchange parities in the 18-dimensional space of Test 55. It makes no assertion about the other 15 graph dimensions. The upper bound is attained by taking $x_2=0$ and standing orientation. A single-axis orientation gives zero.

## Observations and verdict

Minimizing $R^2/2-Rb-b-\ln(1-b)$ over $0\le b<1$ gives $b=R/(1+R)$ and $W_{\rm eff}(R)=R^2/2-R+\ln(1+R)$. Its derivative $R^2/(1+R)$ is nonnegative. With the three stated assumptions the largest possible difference in this work is bounded by its value at the upper radius.

| Comparison | Trial difference (keV) | Shortfall from 112.829570 keV |
|---|---:|---:|
| Centres, standing versus winding | 83.518 | 29.312 |
| Complete faces, same profiles | 9.850 | 102.980 |
| Maximum across the entire tested sector | 97.865 | 14.965 |

Even optimizing every profile and orientation cannot reach the target with this normalization. A scale of at least 2.50383 MeV per unit would be necessary at unit drive. That value is an inverse constraint, with no independent calibration. The alternative [stationary comparison](../test-56-chamber-phase/) uses a different energy functional. Adding the two estimates would require a combined action and a new stationary calculation.

## Reproduction

From the lab run `python -B test-57-face-intensity/verify_intensity.py --plot`. The operator checks are exact. The numerical checks sum all tiles in both chambers and test 1,024 seeded complex superpositions. The plot reads the [stationary sensitivity table](../test-56-chamber-phase/sensitivity.csv).
