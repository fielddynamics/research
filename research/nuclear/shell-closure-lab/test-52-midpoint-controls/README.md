# Test 52 · Does the midpoint count keep rising?

**Completed · Independent calculation of π and descriptive controls**

[Task](TASK.md) · [Verifier](verify_midpoints.py) · [93 periods](continuation.csv) · [Counts by value](distribution.csv) · [Grouped comparisons](summary.csv)

## Hypothesis

The [first three coverages](../test-48-mode-routing/) sample 3, 4 and 5 of the responsive mode's 12 addresses by the 32nd discovery. Keep this support fixed. Continue the same walk through another 90 complete periods and test whether the arithmetic progression persists.

## Method

The code uses Machin's formula $\pi=16\arctan(1/5)-4\arctan(1/239)$ and alternating series in fixed-point integers. It encloses the rounding error by one unit per term plus one for the truncated tail. The enclosing endpoints agree on all 36,000 fractional octal digits used as the available stream. The initial digit 3 and first 885 fractional digits also match the independent BBP construction in [Test 47](../test-47-closure-curves/).

A seeded PCG64 control supplies independent uniform octal digits for 150,000 complete periods. It uses the same modulo-eight cumulative positions, overlapping pairs, resets and retained terminal vertex. Within a period count each pair only once. An additional uniform-subset reference uses the hypergeometric distribution with population 64, support size 12 and sample size 32. This latter model discards the overlap between consecutive pairs.

## Observations

The first twelve counts are **3, 4, 5, 6, 5, 8, 8, 7, 7, 6, 8, 6**. The fourth period reaches six at transition 921. The fifth returns to five at 1207. The unit progression stops there.

| Sample | Mean count | Disjoint triples | Exactly 3,4,5 | Any rise by one twice | Strictly increasing |
|---|---:|---:|---:|---:|---:|
| π periods 4–93 | 6.278 | 30 | 0 | 0 | 1 |
| Random octal digits | 6.059 | 50,000 | 59 | 1,020 | 4,970 |

The uniform-subset mean is six. The matched random walk gives the exact initial triple in 0.118% of its disjoint groups and some unit progression in 2.04%. The initial pattern was selected after the data were seen. These frequencies do not correct for the many possible modes, cutoffs and patterns that could have been noticed. Adjacent periods also share a vertex. No significance level or physical mechanism is inferred.

## Summary and reproduction

The fourth count extends the pattern by one term. Subsequent periods supply direct counterexamples to a continuing ladder. These counts measure distinct addresses with equal mode weights. They do not measure successive nuclear energies. Run **python test-52-midpoint-controls/verify_midpoints.py** from the lab root to regenerate the three tables.
