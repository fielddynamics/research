# Test 01 · Independent proton and neutron pairs

**Completed · Exploratory comparison with AME2020**

[Full derivation](ANALYSIS.md) · [Figure PDF](isotope-benchmark.pdf) · [Numerical results](metrics.json)

## Hypothesis

A penalty for unfilled resonance modes in separate proton and neutron inventories should improve both Paper XIII's binding curve and the spacing between neighboring isotopes. It should outperform subtracting the same mean energy from every nucleus.

## Method

Freeze the Paper XIII curve. Subtract 2.17174554 MeV per missing unit of pair response, using the existing Paper XI scale as a trial conversion. Average adjacent pair counts for odd species. Test 2,548 evaluated nuclei of 110 elements and 551 even-even two-neutron gaps. Compare the correction with subtracting its own sample mean and with reference mass tables on common coverage.

## Observations

| Mean absolute error | Paper XIII | Independent pairs | Mean subtraction |
|---|---:|---:|---:|
| Binding (keV per nucleon) | 263.66 | 227.63 | 226.07 |
| Two-neutron gap (MeV) | 1.457 | 4.595 | 1.457 |

The trial improves 1,887 individual masses and worsens 621. Another 40 are unchanged. The original 81 entries give 94.23 keV per nucleon against their archived values and 122.00 against AME2020.

## Findings

A uniform shift explains the reduction in average binding error. At fixed proton count, the independent proton term cancels from the two-neutron gap. The convex gap error has a positive right derivative at zero penalty on these 551 cases. Every positive rescaling of this particular penalty worsens their mean gap error.

## Summary

**The hypothesis fails the control and gap tests.** Retain the binding curve as a baseline and test an interaction that can vary with both inventories.

## Reproduction

From the lab root run **python test-01-independent-pairs/verify_isotope_benchmark.py**. The [source tables](../data/SOURCES.md) supply the masses. Inspect [isotopes](isotopes.csv), [elements](elements.csv), [gaps](gaps.csv) and [pair responses](pair-response.csv).
