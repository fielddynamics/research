# Task 24 · Can one energy law give both beryllium breakup and oxygen binding?

**Completed · Run the counting check immediately · Quantitative energy test**

[Plan](../TETB_PLAN.md) · [Contact counts](../test-20-tetb-chamber/packing.csv) · [Mass sources](../data/SOURCES.md) · [Oxygen configuration study](../../../isobar-contrast/OXYGEN_CONFIGURATION.md)

**Hypothesis.** A single present-state energy law with a physically justified scale predicts why two alpha particles are slightly unbound while three and four gain binding. Treat one occupied cell per nucleon and one quartet per alpha as explicit test assumptions.

Define positive binding by $B$, and $\Delta_m=B(^{4m}X)-m B(^{4}\mathrm{He})$ at $Z=N=2m$. The known AME2020 targets are approximately −0.09184, +7.27475 and +14.43667 MeV for $m=2,3,4$. The carbon-plus-alpha threshold is $\Delta_4-\Delta_3=7.16192$ MeV. These are development cases and the last value adds no independent datum.

**A constraint already available.** Test 20's maximum occupied contact counts are 6, 13, 21 and 30 at 4, 8, 12 and 16 cells. Subtracting isolated quartets leaves 1, 3 and 6 contacts. A contact-only rule $\Delta_m=J(1,3,6)_m$ necessarily misses a sign for any single real $J$. This argument applies to that rule alone. An existing baseline can contribute its own threshold difference.

- [x] Independently recover the thresholds from the mass table. Combine repeated mass coefficients before propagating marginal errors. Include bounds allowing correlations.
- [x] Compare full and exterior-only predictions. Account separately for the fixed SST baseline, the contribution of isolated quartets and the additional response of the combined state. Derive any conversion from dimensionless graph response to energy from a specified action or existing energy scale. Check dimensions, sign, and double counting.
- [x] If the physical scale cannot be derived, give scale-free constraints on the residual above the frozen baseline. Report a missing scale explicitly. Do not set it using oxygen and then score oxygen.
- [x] Before adding further terms, freeze a prediction for neon-20 and magnesium-24 and then extend in steps of four through calcium-40 where data permit. Document the limits of an alpha-cluster reading, including competing configurations.

**Decision.** Require the correct sign on each of the first three thresholds, smaller absolute error on beryllium and oxygen than both frozen baseline and exterior control, and lower mean absolute error on the extension. Publish individual residuals even if the rule fails. The sign check alone is insufficient.

**Deliverables.** A transparent energy balance, threshold and uncertainty table, full versus exterior comparison and a decision on whether a MeV prediction is justified.
