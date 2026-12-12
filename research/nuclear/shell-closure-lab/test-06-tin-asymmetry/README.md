# Test 06 · The two sides of tin-132

**Completed · Conditional inequality checked against nine AME2020 masses**

[Figure PDF](tin-132.pdf) · [Two comparisons](tin-132.csv) · [Independent verifier](verify_tin.py)

## Hypothesis

If both sides of a closed shell interact through the same increasing function of open-shell occupancy, that function should explain the height of the neutron gap at tin-132 relative to each of its two neighboring even elements.

## Method

Keep 82 neutrons fixed. Cadmium-130 has one proton pair missing from the shell that ends at tin. Tellurium-134 has one pair in the next shell. Calculate each element's gap from its masses at $N=80,82,84$,

$$D(Z)=2B(Z,82)-B(Z,80)-B(Z,84).$$

For each neighbor, subtract its gap from the gap at tin, then remove the same contrast calculated with the [Test 02 baseline](../test-02-shared-gates/). This leaves the extra gap an interaction would need to supply. The three tin masses enter both comparisons. No fitting or mass-uncertainty propagation was performed.

## Observations

![Two comparisons at fixed neutron number](tin-132.png)

| Difference in MeV | Tin above Cd-130 | Tin above Te-134 |
|---|---:|---:|
| From AME2020 masses | 1.995612 | 1.073104 |
| From the fixed baseline | 0.033833 | −0.032431 |
| Additional height required | **1.961779** | **1.105535** |
| Additional height from the shared model | 2.013578 | 2.045183 |
| Model excess over requirement | 0.051800 | 0.939648 |

The two approaches ask the same question about the current configuration. No assumption about how the nucleus formed enters the calculation.

## Findings

In [Test 03](../test-03-shell-occupancy/), the occupancy measure $U=k(L-k)/L$ gives proton loads $u_L=10/11$ for cadmium and $u_R=15/16$ for tellurium. The two adjacent neutron loads at either element are $v_-=15/16$ and $v_+=21/22$. Tin has zero proton load.

Consider any extra binding $J(u,v)$ that vanishes when either load is zero and is nondecreasing in the proton load at fixed neutron load. The extra tin height above a neighbor is

$$F(u)=J(u,v_-)+J(u,v_+).$$

Thus $u_L<u_R$ requires $F(u_L)\le F(u_R)$. The observed residuals have the opposite order. Every separable addition $g(Z)+h(N)$ cancels in this comparison. For residual targets $l>r$ and predictions $a\le b$,

$$\frac{|l-a|+|r-b|}{2}\ \ge\ \frac{(l-a)+(b-r)}{2}\ \ge\ \frac{l-r}{2}=0.428122\ \mathrm{MeV}\quad\text{(rounded)}.$$

This lower bound applies to the two specified residuals at the frozen baseline. Changing the baseline, adding a dependence on shell identity or relaxing the monotonicity assumption changes the question.

## Summary

**One side agrees to 52 keV, while the other misses by 940 keV.** The discrepancy concerns which side is larger, so changing a positive multiplier cannot fix it. These observations rule out the defined class at the stated central values. They do not establish a particular phase, a microscopic particle–hole mechanism or a general bound on nuclear models.

## Reproduction

From the lab root run **python test-06-tin-asymmetry/verify_tin.py --plot**. The script reads the [nine relevant mass rows](../test-03-shell-occupancy/fill-masses.csv), calculates both gap contrasts, evaluates the shared term from the shell widths and checks the [archived result](../test-03-shell-occupancy/shell-fill.json).
