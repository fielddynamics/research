# Test 68 · Repeating the four special masks

[Plan](TASK.md) · [Ten Python tests](test_four.py) · [All placements](orbit.csv)

## Hypothesis

Can an arbitrary number of address and spectral sign layers built from the four exchange-symmetric, Walsh-negative [Test 65](../test-65-walsh-keys/) masks beat their one-step response? No internal projections or external sources are included.

## Method

Use each of the four diagonal operators and its Walsh conjugate. They are real orthogonal involutions. Two from opposite bases need not commute. Propagate the ordered pair $8(u,v)$ from [Test 67](../test-67-quadratic-mixing/) backwards, multiplying exactly with integer divisibility checks. Identify pairs differing by a simultaneous sign. Breadth-first search starts from the original probes, admits every new pair and terminates only when the queue is empty. Test 03 verifies independently that every generator permutes the resulting set. This proves coverage at arbitrary finite depth. No assumption of a maximum number of steps enters the search.

## Observations and findings

There are **360 ordered probe pairs modulo overall sign**. All are reachable in at most six primitive steps. This counts pairs, not distinct operators or energies. Every pair remains rotation invariant and exchange odd. The four completed controls and ten of the sixteen carbon placements stay silent for both preparations.

The other six carbon placements reach a maximum fraction $5/47$, or **12.092333 keV**, for both raw and stored loads. The raw response takes three distinct values and the stored response seven. The initial state already attains each maximum. An empty path in the table denotes that identity witness. A and W would denote address and Walsh actions respectively in chronological order. Omission 4 means no quartet was removed.

The sharper result for raw loads is half the general symmetry ceiling of [Test 49](../test-49-reset-symmetry/). Repeating this particular set does not attain that larger ceiling. The common 112.829570 keV comparison uses the same hypothetical calibration as the previous study.

Run **python -B test-68-four-mask-orbit/test_four.py** from the lab root.
