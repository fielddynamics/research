# Test 70 · Sharp bounds for two unrestricted layers

[Plan](TASK.md) · [Ten Python tests](test_layers.py) · [All 40 maxima with explicit gain masks](maxima.csv)

## Question

How much can the two mixed probes respond if we drop the symmetry constraints but permit only one change of basis? Use all 16 raw carbon loads and four raw completed controls with the [Test 49](../test-49-reset-symmetry/) scale. AW means apply the address signs first, then the Walsh gains. WA reverses the order.

## Exact method

The power is a squared norm of a linear function of each individual gain with all others fixed. Convexity in that one variable allows an endpoint choice without reducing a maximum. Repeating this argument reduces the entire real box $[-1,1]^{128}$ to its binary vertices for maximization.

Write $H=8W$, $P$ for the two rows $u,v$ of [Test 67](../test-67-quadratic-mixing/), $g$ for the first signs and $f$ for the second signs. In either order the measured power is the hexagonal norm of $P'\operatorname{diag}(f)t$ divided by $9\cdot64^2$.

| Order | $t$ | $P'$ | First signs that matter for carbon / completed |
|---|---|---|---:|
| AW | $H\operatorname{diag}(g)y$ | $PH$ | 12 / 16 |
| WA | $H\operatorname{diag}(g)Hy$ | $P$ | 16 / 4 |

Enumerate the first signs on this support up to overall reversal, at most 32,768 cases per input. For a fixed first layer, write $p_i$ for the columns of $P'$. The full convex hull of second-layer outputs is a sum of planar segments with endpoints $\pm |t_i|p_i$. A convex maximum is attained at a vertex. A generic support direction $n$ selects that vertex by choosing the signs of $n\cdot p_i$, absorbing the sign of $t_i$. These choices change only when $n$ crosses a perpendicular to a column. The verifier uses determinants and tie-breaking dot products on both sides of each perpendicular. Antipodal choices give the same power. Zero columns have no effect. This independently covers every possible optimum without iterating over $2^{128}$ words.

## Observations

| Order | Largest raw carbon response | Carbon placements whose ceiling reaches 112.829570 keV | Largest completed control |
|---|---:|---:|---:|
| AW | 226.731246 keV | 15 of 16 | 219.047576 keV |
| WA | 172.315747 keV | 12 of 16 | 94.723276 keV |

Both orders fail for parent 0 with quartet 0 omitted. The ceilings are 65.780053 and 49.992840 keV there. The verifier tests direct replay of every maximizing mask on the original projector, norm conservation, the single-layer benchmarks and brute-force small instances.

## Findings

For a placement whose maximum exceeds the comparison, scaling all last gains by the square root of the target-to-maximum ratio reaches it exactly in the continuous model. This uses the answer as an input. It provides no evidence of a parameter-free binding law. With strictly binary signs, the [finite-word arithmetic obstruction](../test-67-quadratic-mixing/) still applies to equality at the central decimals.

The CSV compares completed controls with the same numerical threshold for scale only. Omission 4 indicates a completed parent. Ratios can exceed one because the denominator measures only the stored contrast while the input includes the full raw load. The masks preserve the full norm. These maxima are individual, and they permit a different pair of masks for every input. The next question is whether a single operator can work on every placement.

Run **python -B test-70-two-layer-bounds/test_layers.py** from the lab root.
