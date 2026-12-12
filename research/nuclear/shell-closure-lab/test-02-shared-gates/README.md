# Test 02 · What can a shared gate detect?

**Completed · Conditional projection theorem and exploratory comparison**

[Proof and model definitions](ANALYSIS.md) · [Figure PDF](shared-gate.pdf) · [Results](shared-gate.json)

## Hypothesis

If proton and neutron pair fields share the same sequence of gates, their overlap should capture changes in the neutron gap as proton pairs enter.

## Method

Use [Test 01](../test-01-independent-pairs/) as the frozen bulk benchmark. Reconstruct all 81 projected fields from zero to 80 pairs. A mixed difference compares four nuclei differing by one pair of each species. It cancels terms depending only on protons or only on neutrons. Test the direct overlap, then compare it with a smooth charge penalty and an extra binding term for equal even inventories.

## Observations

- The direct overlap changes **8 of 526** mixed differences. In 300 cases at least one new pair leaves its projected field unchanged.
- On 551 gaps the overlap raises mean absolute error from 1.457 to 4.097 MeV. Smooth Coulomb and asymmetry terms bring it to 0.824 MeV. An equal-count bonus brings it to 0.749 MeV.
- The bonus changes 49 gaps, improving 32 and worsening 17. The same bonus also helps a conventional liquid-drop model.
- At tin-132 the final hybrid still gives 0.717 MeV against 6.527 MeV for the evaluated gap.

## Findings

Nested projections imply $\langle X_p,X_q\rangle=R_{\min(p,q)}$. The direct overlap can contribute to the mixed difference only at equal pair counts. Even allowing an arbitrary nonlinear function of these projected fields leaves a mixed-difference MAE floor of approximately 0.307 MeV on the frozen bulk curve.

## Summary

**The projected fields discard information.** The alternative charge model improves the benchmark and provides the next baseline. Its success gives no evidence that the direct overlap caused that improvement.

## Reproduction

From the lab root run **python test-02-shared-gates/verify_shared_gate.py** after Test 01. Review [masses](shared-masses.csv), [mixed differences](shared-mixed.csv), [gaps](shared-gap.csv), [changes](shared-change.csv) and [same-mass comparisons](shared-isobar.csv).
