# Test 05 · What changes when zinc-64 sets the reference?

**Completed · Absolute energy control**

[Comparison table](reference.csv) · [Independent verifier](verify_reference.py)

## Hypothesis

The improvement in gap predictions may coexist with a shift in absolute binding. Preserving the earlier zinc-64 prediction should separate a reference shift from changes in the shape of the curve.

## Method

Zinc-64 has 15 proton pairs and 17 neutron pairs. Both occupy the 11-pair shell that begins at 14 pairs. Their combined occupancy penalty is $C(10/11+24/11)=6.712668$ MeV. Add this constant to each total binding and compare four cases. No measured zinc value is fitted. Each nuclide receives equal weight.

## Observations

| Prediction | All 2,548 nuclei (keV per nucleon) | All nuclei, mean absolute % error | Matched 2,081 (keV per nucleon) |
|---|---:|---:|---:|
| Previous hybrid | 161.50 | 2.700% | 93.93 |
| Shell penalty only | 193.94 | 3.117% | 142.30 |
| Offset only | 163.10 | 2.683% | 88.46 |
| Shell penalty plus zinc offset | 150.87 | 2.534% | 87.53 |

## Findings

The offset cancels identically from all zero-sum mass differences, including gaps. It changes absolute errors. On the matched subset, the offset alone accounts for most of the improvement from 93.93 to 87.53 keV per nucleon. On the full selection the offset alone increases absolute error per nucleon.

## Summary

**The binding result depends on a reference assumption.** The 2.534% figure requires the zinc-preserving shift. The gap result holds with or without it. The model still needs a physical justification for the absolute energy reference.

## Reproduction

From the lab root run **python test-05-zinc-reference/verify_reference.py**. It uses the [Test 03 masses](../test-03-shell-occupancy/fill-masses.csv) and the [Test 02 coverage flags](../test-02-shared-gates/shared-masses.csv).
