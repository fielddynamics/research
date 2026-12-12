# Test 04 · Does shell order matter?

**Completed · Sensitivity analysis**

[All 96 scores](orders.csv) · [Independent verifier](verify_order.py)

## Hypothesis

With the same four widths and energy scale, the inherited order of 4, 11, 16 and 22 pairs should give smaller gap errors than rearrangements.

## Method

Permute the four widths between pair counts 10 and 63. Keep the other endpoints and the Test 02 baseline fixed. Exclude every gap triplet touching equal proton and neutron counts to remove the pair bonus. Reconstruct the gap correction directly from the curvature in [Test 03](../test-03-shell-occupancy/). Compare each score with the earlier mass-based calculation.

## Observations

Mean absolute gap errors are in MeV.

| Gap | Cases | Inherited | Second best | Without shell penalty |
|---|---:|---:|---:|---:|
| Neutron, even Z | 502 | 0.396 | 0.462 | 0.592 |
| Neutron, odd Z | 522 | 0.546 | 0.624 | 0.738 |
| Proton, even N | 456 | 0.706 | 0.753 | 0.884 |
| Proton, odd N | 473 | 0.870 | 0.900 | 1.026 |

## Findings

The inherited order ranks first in all four samples. Swapping the first two widths gives the runner-up for neutron gaps. Swapping the last two gives the runner-up for proton gaps. All 96 scores agree with the earlier calculation within 0.000000001 MeV.

## Summary

**The placement of the boundaries matters.** The original endpoints incorporate conventional magic numbers. The four comparisons share mass data, so their ranks cannot establish an independent probability or uniquely identify the underlying geometry.

## Reproduction

From the lab root run **python test-04-shell-order/verify_order.py**. It reads the [Test 03 differences](../test-03-shell-occupancy/fill-differences.csv) and [archived scores](../test-03-shell-occupancy/shell-fill.json), then rebuilds the ranked CSV.
