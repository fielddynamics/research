# Task 25 · Does the chamber improve prediction beyond known examples?

**Completed under the scale-free branch · Retrospective**

[Results](README.md) · [Frozen protocol](PROTOCOL.md)

The one-sector limit leaves 35 primary comparisons and no wider comparisons. The band checks cover dimensionless responses. We had no independently reserved measurements, derived energy scale or multi-sector extension. The conditional performance tables below remain in the work order for a future model.

[Plan](../TETB_PLAN.md) · [Projection](../test-16-interaction-map/) · [Element blocks](../test-17-element-transfer/) · [Recovery](../test-18-missing-masses/) · [Parity data](../test-19-parity-transfer/)

**Hypothesis.** A fixed chamber contribution improves nuclear predictions beyond valence distance, especially where the interior and exterior controls disagree. The earlier recovery improvement for $Z>40$ was only 0.46 keV on average.

- [x] Before scoring, record one primary formula, its sign, normalization, sector rule, parity extension, input data hashes and eligible nuclei. Freeze SST and all inherited shell endpoints. A missing species map or energy scale limits the test to dimensionless diagnostics.
- [x] Compare the full graph, exterior deletion, matching control, Test 02, and both Test 19 valence controls on identical rows. Repeat the exact 403-direction projection on the full even-even grid only if all required predictions exist. Otherwise rebuild and certify the restricted rank. Report excluded sites.
- [x] Use the 357 primary local comparisons from Test 17, the three wider directions separately, and all three odd-inventory groups. Repeat held-out proton bands with overlapping training supports removed. Any calibration is secondary and must use training elements only.
- **Conditional, inapplicable here.** Report contrast MAE and RMSE, missing-mass interpolation, and direct binding percentage error in separate tables. Recompute the parity controls on the eligible subset. Include signed errors, tail cases, $Z\le20$, $21\le Z\le40$ and $Z>40$, plus shifts of the assumed endpoints by one pair. Use leave-one-band-out sensitivity to assess dependence on a single region.
- [x] Where dates and provenance permit, seal a separate list of newly measured masses absent from the development data before inspecting their values. Exclude extrapolated entries. If none are available label every score retrospective.

**Decision.** For a broad improvement require smaller six-mass MAE than exterior and both valence controls on the primary even-even sample and in at least two odd-inventory groups, plus a positive gain over both valence controls for $Z>40$ and no worsening of matched direct binding error. A light-only result should be reported as such. If Task 24 lacks a scale, publish support, rank and identifiability results only.

**Deliverables.** Frozen protocol, row-level predictions, regional and parity tables, a reproducible figure and a recommendation to retain, narrow or reject the hypothesis.
