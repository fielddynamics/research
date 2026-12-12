# Test 17 · Does the same sharing rule transfer between elements?

**Completed. The selected rule fails transfer. A cancellation identity limits the existing rotational prefix model.**

[Protocol](../PROTOCOL_16_18.md) · [Verifier](verify_transfer.py) · [All 403 comparisons](contrasts.csv) · [Training coefficients](fits.csv) · [Band scores](bands.csv) · [Results](results.json)

## Hypothesis and method

A geometry-based choice should reduce error across new element groups. We reuse 357 six-point comparisons from Test 13. Each of five outer folds excludes every training comparison touching the held-out proton range or its two-unit margins. Within the remaining sample the same procedure chooses the lowest pooled absolute error. Fixed controls enter alongside eight empirical shapes. For each empirical shape $x$, the fit minimizes $\sum |y_i-bx_i|$ on training rows via the weighted median of $y_i/x_i$ with weights $|x_i|$. Here $y$ is the six-mass difference after subtracting Test 02. No intercept enters. Ties favor earlier controls. Coefficients and selection use only the training elements.

The harmonic rule is $uv/(u+v)$ with zero at joint closure. Inputs are either parabolic loads $k(L-k)/L$, pair distances $\min(k,L-k)$ to a shell edge or periodic parabolic loads of width four. The product control multiplies the distances. The remaining four shapes use pair-prefix overlap on the three Test 15 projectors, individually and summed. Grades have no fitted relative phase.

## Observations

| Held-out Z | Rows | Selected | Selected MAE | Zero | Constant |
|---|---:|---|---:|---:|---:|
| 1–20 | 20 | Valence distance | 0.8955 | 0.9699 | 0.9276 |
| 21–40 | 60 | Valence distance | 0.3853 | 0.3381 | 0.3546 |
| 41–60 | 95 | Constant | 0.1496 | 0.1640 | 0.1496 |
| 61–80 | 111 | Current | 0.1360 | 0.1391 | 0.1366 |
| 81–120 | 71 | Current | 0.1727 | 0.1769 | 0.1276 |
| **Pooled, MeV** | **357** | | **0.2314** | **0.2332** | **0.2193** |

The selection wins 2 of 5 bands. Choosing valence distance throughout gives 0.21886 MeV, only 0.00039 below constant sharing. This ranking was seen after scoring. It is too small to justify adopting the fitted rule. At the 50 centers with either inventory on a shell endpoint the constant reduces MAE from 0.48641 to 0.40718. In the other 307 it goes from 0.19199 to 0.18864. The aggregate closure benefit depends strongly on heavy nuclei. The 43 excluded local and three wider checks have separate scores.

## Additional finding · Why a full ledger can give very little response

Let $G(p,q)=\sum_{i<p,j<q}K_{ij}$ for proton and neutron pair counts, with periodic $K=Q-E_{64}$ as in Test 03. For the local Test 13 stencil each rectangle leaves just one entry with a minus sign. Therefore

$$\mathcal A[G](p,q)=K_{p,q-1}-K_{p-1,q}=Q_{p,q-1}-Q_{p-1,q}.$$

The uniform term cancels. A $Q$ entry vanishes unless the addresses are in the same simultaneous rotation orbit. The code checks the formula on all 400 local comparisons. The total response is nonzero on only **32 of 357** primary rows. For any multiple of this template above the frozen baseline the other 325 rows already contribute 0.20049 MeV to the mean absolute error. Allowing arbitrary independent linear grade weights increases the union of active rows to **74**. The other 283 impose a floor of 0.16830 MeV. The floors assume perfect predictions everywhere else.

## Summary and reproduction

The limitation is specific to the bilinear pair-prefix rule. A changed occupancy map or nonlinear joint interaction would require a separate test. These are correlated contrasts of previously examined masses. Run `python test-17-element-transfer/verify_transfer.py` after Test 16.
