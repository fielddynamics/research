# Test 37 · One position filled or one empty?

[Task](TASK.md) · [Python](verify_odd.py) · [Trials](trials.csv) · [Metrics](metrics.csv) · [Tests 35–37 diagram](midpoint.pdf)

## Hypothesis

[The midpoint comparison](../test-36-shell-turn/) identifies two gaps. The shell rule gives He-4 no correction and gives Be-8 and C-12 identical corrections. Here we address the second gap. For $k$ occupied positions among $L$, let $x_i$ be the binary occupation minus $k/L$. The next signed moment after the variance is

$$U=\sum_i x_i^2=\frac{k(L-k)}{L},\qquad W=\sum_i x_i^3=U(1-2k/L).$$

Exchanging filled and empty positions preserves $U$ and reverses $W$. In each species replace $U$ in the [shared penalty](../test-03-shell-occupancy/) by $U+W$ or $U-W$. These are nonnegative. The coefficient and shell boundaries are unchanged. The sign alternatives are exploratory, motivated by the observed oxygen discrepancy.

## Local result

At Be-8 and C-12, $W$ is $+2/9$ and $-2/9$ per species. For $U+W$ the extra binding correction at C-12 compared with Be-8 is $2C/3=1.447830$ MeV. The endpoint-adjusted difference required by the data is 1.395817 MeV. The mismatch is 0.052013 MeV. This closeness is local. The helium correction is still zero and the oxygen midpoint moves too far upward.

| Endpoint | Measured J | Shared | Plus | Minus |
|---|---:|---:|---:|---:|
| O-16 | +7.310 | +7.683 | +8.406 | +6.959 |
| Ge-64 | −5.339 | −4.618 | −6.314 | −2.922 |
| Zn-64 | −3.359 | −1.685 | −2.159 | −0.663 |

## Wider result

| Trial | Mean absolute J error | Mean within-pair error | Correct signs out of 516 |
|---|---:|---:|---:|
| Shared | 1.101 | 0.925 | 430 |
| Plus | 1.174 | 0.967 | 395 |
| Minus | 1.489 | 1.092 | 342 |

All errors are in MeV. The positive variant slightly improves midpoint error for the 87 magic midpoints, from 1.606 to 1.560 MeV, while worsening their within-pair error. The two new rules also lose on midpoint accuracy when sequences containing O-16, Zn-64 or Ge-64 are excluded.

**Finding.** Keep the shared rule as the comparison baseline. A signed occupancy term at this strength cannot account for the full oxygen profile or improve the primary benchmark. The missing helium contribution and the origin of a parity source remain open. Run **python verify_odd.py --plot** after Test 36.
