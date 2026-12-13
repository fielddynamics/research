# Test 69 · All 280 rotating masks at arbitrary depth

[Plan](TASK.md) · [Ten Python tests](test_rotating.py) · [Closure ledger](closure.csv) · [Bounds and maximizing probes](bounds.csv)

## Question and result

Does allowing the masks that break trigram exchange change the [four-mask result](../test-68-four-mask-orbit/)? Yes. Every completed parent can now contribute to the mixed probes. The maximum carbon response over all placements and finite words is **64.492443 keV** for raw inputs and **61.570130 keV** for stored inputs. Neither reaches the 112.829570 keV comparison on the [Test 49](../test-49-reset-symmetry/) scale.

## Exact search

This family consists of all products of the 280 rotation-invariant flat sign masks in address and spectral form. There are no intermediate projections. [Test 67](../test-67-quadratic-mixing/) proves equivalence up to global sign to the 512 quadratic address masks and the Walsh transform $W$. The search never makes an assumption about the maximum word length.

1. Compress a rotation-invariant vector to one entry per orbit (one singleton, 21 triples). The integer matrix $C$ acts on the 22 values by summing $H=8W$ over each orbit. Test 01 verifies the full intertwining relation. Input vectors need not be invariant. Sum their entries within each orbit for the overlap.
2. Start at $8(u,v)$ in the compressed coordinates. Use the [hexagonal norm](../test-67-quadratic-mixing/) of the two overlaps. Relabeling the equal-length roots $a,b,a-b$ by swapping $a,b$ or replacing $b$ with $a-b$ preserves this norm on **every** input. These changes commute with the actions on addresses. Lexicographic comparisons of absolute coordinates reduce redundancy. Ties can leave duplicate representatives and do not exclude any power.
3. For the joint support of the two vectors, find a set of pivot positions whose bits determine every allowed diagonal sign restriction. Include global reversal in this calculation. Explicitly reconstruct all restricted masks and check opposite pairing. Select a representative by making the first nonzero component at every pivot positive.
4. For each newly reached representative, restore all its diagonal images modulo overall sign, score all 40 inputs, apply $C/8$ exactly and reduce the new pairs. Every Walsh step checks divisibility and the magnitude bound before converting to small integers. Norm squares use 64-bit arithmetic. The queue closes when no new reduced pair appears.

Each reduction preserves the measured plane or uses an allowed diagonal operation. Every restored image is reachable as a plane. Conversely any next diagonal step has already been covered and every next Walsh step enters the queue. This proves sufficiency of the search for all word lengths. Rounds count Walsh transitions in this representation, not layers of the original generators.

## Observations

The search processed **13,755 representatives** and **4,152,960 signed pairs** across five rounds, including possible redundancy. These are computational counts, not a claim about the group order. The final round leaves no unseen representative. The CSV stores maximizing ordered probes as 44 integers, scaled by eight, in the two consecutive 22-coordinate blocks. Test 08 expands them back to 64 addresses and checks the maxima. Omission 4 marks completed controls.

| Preparation | Largest carbon fraction | Carbon keV | Largest completed control keV |
|---|---:|---:|---:|
| Raw | 80/141 | 64.492443 | 42.099234 |
| Stored | 13/24 | 61.570130 | 63.329276 |

The rows are independent maxima. A maximizing sequence for carbon need not maximize the control. The nearest carbon result is still 48.337127 keV below the target. The symmetry change allows transfer, while the permitted quadratic signs still restrict its size.

Run **python -B test-69-flat-mask-orbit/test_rotating.py** from the lab root. The verifier requires the saved Test 68 results.
