# Test 03 · Occupation of an open shell

**Completed · Algebraic identity and exploratory mass differences**

[Full analysis and related controls](ANALYSIS.md) · [Figure PDF](shell-fill.pdf) · [Results](shell-fill.json) · [Python](verify_shell_fill.py)

## Hypothesis

After a quartet closes, the first new pair changes the occupancy of a shell even when its projected edge field is unchanged. Retaining that occupancy should reduce the errors of neutron and proton gaps.

## Method

For $k$ occupied pair positions out of $L$, removing the mean from the binary occupancy vector gives squared length $U=k(L-k)/L$. Subtract $C(U_p+U_n)$ from the [Test 02 hybrid](../test-02-shared-gates/) with $C=2.17174554$ MeV. Both the sign and scale are assumptions. Use the inherited shell endpoints. Compare with a shared term $C U_pU_n/(U_p+U_n)$, defined as zero when both vanish. A liquid-drop control receives the same shell penalty and equal-count bonus.

## Observations

Mean absolute gap errors in MeV are shown by the parity of the species held fixed.

| Gap | Cases | Test 02 | Shell penalty | With sharing | Liquid drop with shell penalty |
|---|---:|---:|---:|---:|---:|
| Neutron, even Z | 551 | 0.749 | 0.582 | 0.656 | 0.563 |
| Neutron, odd Z | 522 | 0.738 | 0.546 | 0.630 | 0.529 |
| Proton, even N | 502 | 1.030 | 0.875 | 0.919 | 0.861 |
| Proton, odd N | 473 | 1.026 | 0.870 | 0.906 | 0.864 |

On the 51 even-even centers with a conventional magic proton count, the shell penalty increases error from 2.200 to 2.459 MeV. The shared term brings it to 1.696 MeV. Across 530 isobar steps, sharing lowers error from 1.848 to 1.662 MeV.

## Findings

The quadratic term gives a gap increment of $-2C/L$ inside a shell and $C(2-1/L_- -1/L_+)$ at closure. It corrects curvature along each isotope chain. Separate proton and neutron penalties cancel from the mixed difference, leaving the variation across chains unresolved.

## Summary

**The occupancy hypothesis improves all four aggregate gap scores.** It also helps the conventional model. Absolute binding and the response to adding the other species need separate checks.

## Reproduction

From the lab root run **python test-03-shell-occupancy/verify_shell_fill.py** after Test 02. The [mass table](fill-masses.csv) covers 2,548 nuclei. The [differences table](fill-differences.csv) contains 3,578 observations across seven comparisons, with overlapping nuclei.
