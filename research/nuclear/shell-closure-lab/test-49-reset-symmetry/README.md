# Test 49 · How much can any symmetry-preserving reset transfer?

**Completed · Exact bound**
[Task](TASK.md) · [Verifier](verify_symmetry.py) · [All 20 placements](bounds.csv) · [Comparison diagram](../test-51-address-memory/resets.pdf)

## Hypothesis

A reset that retains the full signal may recover enough hidden power to explain the [112.829570 keV difference](../test-44-oxygen-screening/) between twice carbon's gain and oxygen's gain. Test the entire class of passive linear operations that preserve the threefold read and trigram exchange.

## Fixed comparison

Use the extended P register from [Test 45](../test-45-hexagram-return/) and the [Test 46](../test-46-quartet-modes/) conversion. A scalar load $y$ fills three or four complete quartets in one 16-cell parent. $K$ projects onto the stored P contrast and $M$ onto the two mixed lines. For final signal $x$ assign

$$D_{\rm trial}=\frac{Q_3}{64}\frac{\|Mx\|^2}{\|Ky\|^2},\qquad Q_3=7.27474761\ {\rm MeV}.$$

This fixes the original contrast denominator throughout. It avoids a fraction rising simply because another component was discarded. For full-record evolution it allows energy from outside that denominator. The table also reports a bound relative to the entire input norm. The conversion of norm into energy is hypothetical. Its factor $1/64$ applies once, after the preparation stage.

## Exact result

Let $R$ cycle the bit pairs, $J$ exchange the trigrams, and $T=(I+R+R^2)/3$. Because $JRJ=R^{-1}$, the projector $B=T(I-J)/2$ selects the seven-dimensional rotation-invariant, exchange-odd sector. Exact multiplication gives $MB=BM=M$ and $KB=BK$.

Let $U$ be any product of linear contractions that commute with $B$. Commuting with $R,J$ suffices. The product is again a contraction commuting with $B$. For either initial state $x_0$,

$$\|MUx_0\|=\|MUBx_0\|\leq\|Bx_0\|.$$

The result includes arbitrarily many resets, changes of duration, and coherent mixing within the sector. It also bounds any nonnegative normalized average of the squared outputs. It does not cover external power injection, reusing an unaccounted auxiliary signal, or mixing the two symmetry sectors.

## Observations

For six carbon placements $\|Ky\|^2=47/15$, $\|BKy\|^2=1/3$ and $\|By\|^2=2/3$. All other carbon placements and all four complete parents have $By=0$.

| Initial state | Maximum fraction of original contrast | Conditional contribution |
|---|---:|---:|
| Stored contrast $Ky$ | 5/47 | 12.092333 keV |
| Full record $y$ | 10/47 | 24.184666 keV |
| Required | 0.99262447 | 112.829570 keV |

The full-record bound relative to the raw norm is only $1/18$. The abstract symmetry bound is sharp because a rotation in the seven-dimensional sector can align any one nonzero sector component with a mixed line. The actual reflection cycle in [Test 50](../test-50-orientation-cycle/) has less freedom.

## Summary and reproduction

No scheduling of this class reaches the target. An exchange-breaking intervention is one possibility explored in [Test 51](../test-51-address-memory/). Run **python test-49-reset-symmetry/verify_symmetry.py** from the lab root. It imports Test 45 and checks every placement against the Test 44 mass scale.
