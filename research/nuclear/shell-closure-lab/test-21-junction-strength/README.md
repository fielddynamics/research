# Test 21 · Equal weighting is a knife-edge condition

**Completed · Exact finite graph result.** [Task](TASK.md) · [Verifier](verify_weights.py) · [Intervals](prefix.csv) · [Optimal configurations](envelope.csv) · [Summary](results.json) · [PDF](intervals.pdf)

## Hypothesis and result

Does the published base-four order minimize the number of occupied–empty links at every count if the twelve junctions have a different weight? Its common interval is the singleton **$\{1\}$**. Two small configurations suffice to prove necessity. Bit zero represents 000. Each number below is a cut cost, with exterior links weighted one.

| Occupied cells | Prefix | Competitor in hex | Competitor cost | Necessary |
|---|---:|---|---:|---|
| 6 | 7 | 005f | $6+\lambda$ | $\lambda\ge1$ |
| 7 | $6+\lambda$ | 00df | 7 | $\lambda\le1$ |

Sufficiency at 1 follows independently from [Test 20](../test-20-tetb-chamber/) and the enumeration here. At either count the exact minimum is $\min(7,6+\lambda)$. The prefix of length four and the complete 16-cell corner both remain optimal throughout $[0,\infty)$. The special counts alone are insensitive to the weight.

![Optimality intervals for each count](intervals.png)

## Method and checks

A recursive join keeps the population, every boundary bit needed by a later join and the count of special links cut. For each key it retains the smallest exterior cost, a witness and the number of ties. Future links only see those boundary bits. Discarding larger exterior costs at equal key is therefore exact. For each final line $a+b\lambda$ intersect all inequalities against the other lines using rational arithmetic. Endpoint ties are included. Sum the ways from all active lines for the degeneracy at a breakpoint. The envelope provides a competing witness everywhere a prefix loses.

The control reassigns the twelve weights to the edges between words abc and acb with all digits distinct. It keeps the same 24 endpoints, weighted degree at every vertex and underlying graph. Its common interval is also just 1. The code verifies complement symmetry, all optimal counts and ties at 1 and the exterior control at zero against Test 20. It exhaustively checks the weighted solver on 65,536 smaller configurations.

## Interpretation

The result constrains the specified prefix order. Other histories or global relaxation can still produce minima. No physical strength is measured here. Pass $\lambda=1$ and the deletion control to [Test 22](../test-22-boundary-response/). Run `python test-21-junction-strength/verify_weights.py --plot` from the lab root.
