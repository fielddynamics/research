# Task 21 · How strong must the twelve interior contacts be?

**Completed · Start here · Exact optimization**

[Plan](../TETB_PLAN.md) · [Contact list](../test-20-tetb-chamber/contacts.csv) · [Optimizer](../test-20-tetb-chamber/verify_chamber.py)

**Hypothesis.** The recursive address order remains optimal for a nonzero interval of interior coupling strengths around equal weighting. The alternative is that equal weighting is a special tie.

For a binary configuration $b$, hold the 114 exterior contacts at unit strength. Write $C_{\rm out}$ and $C_{\rm in}$ for the numbers of occupied–empty contacts of each kind. Minimize

$$E_\lambda(b)=C_{\rm out}(b)+\lambda C_{\rm in}(b),\qquad \lambda\ge0,\qquad \sum_i b_i=k.$$

- [x] Extend the Test 20 recursion. For each population, corner mask and interior cut count retain the smallest exterior cut, tie count and witness. Take the lower envelope of the resulting lines using rational breakpoints.
- [x] For each $k=0,\ldots,64$ find the full interval where the first $k$ addresses are optimal, including endpoint ties. Intersect all 65 intervals. Separately record when a complete quartet and a complete 16-cell corner cease to be minimizers.
- [x] Check $\lambda=0,1$ against the archived tables. Check complement symmetry and brute-force small cases. For a control, move the 12 weighted links to a different disjoint matching of existing edges using a published deterministic permutation or seed. Preserve the graph and label any change in weighted degrees.
- [x] Plot the breakpoints and save a counterexample configuration for each lost optimum.

**Early check.** At $k=2$ the prefix 000,001 costs 5. The competing pair 012,021 has four exterior mismatches and two interior ones. Prefix optimality therefore requires $\lambda\ge1/2$. Check whether another count imposes a stronger condition.

**Decision.** Call the all-count result robust to small perturbations only if 1 lies strictly inside the common interval. If it is an endpoint or isolated, identify the responsible occupancies. A favorable interval alone cannot select a physical coupling.

**Deliverables.** Verifier, exact interval and witness table, diagram and lab record. Pass the intervals to Task 22 without choosing a weight from nuclear masses.
