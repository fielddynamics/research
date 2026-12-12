# Test 47 · The three π-driven I Ching closure curves

**Completed · Exact octal prefix and first-visit calculation**

[Task](TASK.md) · [Step ledger](curves.csv) · [Period boundaries](periods.csv) · [All six orders](assignments.csv) · [Step weights](weights.csv) · [Figure](../test-48-mode-routing/closure-curves.pdf)

## Hypothesis

The [vortex notes](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/notes/closure_vortex_synthesis-1.md) give three successive coverages of the 64 hexagrams. The [three-sweep proposal](https://github.com/fielddynamics/research/blob/main/research/3%20sweep%20understanding/research_notes/FACE_CHANNEL_SUBCHANNEL.md) asks whether one field snapshot can be read at three successive resolutions. Can first visits alone determine the three proposed reset times?

## Method

Reconstruct the octal expansion of π with its integer digit 3 at index zero. The [verifier](verify_curves.py) bounds the positive Bailey–Borwein–Plouffe tail after $m$ terms by $64/[15(8m+1)16^m]$. Both rational endpoints give the same first 900 fractional digits.

Initialize $v_0=3$. At transition $t$ use $v_t=(v_{t-1}+d_t)\bmod 8$. The consecutive pair $(v_{t-1},v_t)$ is the hexagram. Encode its paired bits as in [Test 45](../test-45-hexagram-return/). Track the number $h$ of distinct pairs since the last reset. The tested clock is

$$\mu=h/64,\qquad s=2\mu-1,\qquad f=17+4s=13+h/8.$$

A repeat consumes a step without changing $f$. Upon reaching 64, clear the coverage counters and keep the current position. The next transition starts a fresh set. The figure inserts the reset value 13 at the boundary with zero duration. This convention counts **333 digits but 332 transitions** in the first period. A reset here clears a counter only. Energy and information retention require separate rules.

## Observations

All entries except the period length and last wait are cumulative transition indices.

| Curve | Length | All 4 faces | All 16 channels | $f=17$ | $f=21$ | Wait from 63 to 64 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 332 | 8 | 85 | 54 | 332 | 21 |
| 2 | 303 | 355 | 384 | 374 | 635 | 89 |
| 3 | 250 | 646 | 690 | 681 | 885 | 1 |

The first face coverage precedes the proposed first reset by 324 transitions. The second channel coverage precedes the second reset by 251. All six permutations give precisely one coincidence, forced by the 64-cell stopping condition. This rules out the simple first-prefix-visit trigger. A face average might require every descendant, so a full-coverage sweep at each resolution remains possible. The 21-step last wait occurs only on the first curve.

## Timing and energy

[Step weights](weights.csv) average the value **after** each transition. Under a uniform step duration, the mean $\mu$ values are 77.64%, 80.83% and 75.75%. Averages of $\mu^2$ are 66.20%, 71.48% and 63.84%. [Test 48](../test-48-mode-routing/) derives where these two different functions occur.

If every discovery counts once and revisits have no cost, all three curves instead give exactly the same averages.

$$\langle\mu\rangle=\frac{65}{128},\qquad
\langle\mu^2\rangle=\frac{65\cdot129}{6\cdot64^2}.$$

Any rule that depends only on the sequence of distinct counts traverses the same 64 values every time. Differences in integrated energy would require a clock, a dependence on which cells were visited, or an additional state variable. The number of transitions alone gives no energy in MeV.

## Reproduction

Run **python test-47-closure-curves/verify_curves.py** from the lab root. Expect 885 transition records and the three endpoints above. The walk uses the address convention from Test 45. Its modulo-eight update is distinct from that test's XOR rotation and Walsh projections.
