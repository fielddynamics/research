# Tests 16–18 · From 403 contrasts to predictions

**Recorded before computing the new scores.** The lab has already inspected AME2020, including the 357 local transfer comparisons. All exercises are retrospective. We will use the even-even subset and the fixed Test 02 baseline. No tuning of SST, the shell endpoints, charge law or zinc reference. Save every trial including adverse cases.

## 16 · How much structure lies beyond separate inventories?

Rebuild the 403 rows of Test 13. Project the binding residual onto the orthogonal complement of the additive functions of Z, N and A, using ordinary Euclidean weight per nucleus. Verify invariance to the choice of complete contrast basis. Compare zero sharing, constant three-quarter sharing, directional sharing, three-face energy, dynamic throat and current. Rank by projected RMS over the 663 sites. Check the contribution of the three wider rows and the propagated marginal uncertainty. This is descriptive.

## 17 · Does the same pattern transfer across elements?

Primary sample is the original 357 local six-mass comparisons avoiding equal inventories and the nine development masses around tin. Keep other local and three wider comparisons separate. Hold out centers in consecutive proton bands 1–20, 21–40, 41–60, 61–80 and above 80. Purge any training row using an element in the test support, including the outer neighbors. Use nested blocked validation to select the lowest pooled inner MAE within each training set. For Test 18 apply this same rule using the target element band with two extra proton units of padding on either side.

Include the fixed candidates in Test 16. Separately allow a single fitted coefficient on each of the following shapes above Test 02. Use least absolute deviations without an intercept. These are empirical probes.

- Harmonic sharing of parabolic shell loads as in Test 03.
- Harmonic sharing of pair distances to the nearest shell boundary, a valence-count control.
- Product of those distances, a second valence control.
- The prefix overlap from the 64-address rotationally averaged invariant contrast projector, both as a total and by grade. Use the Test 03 pair ledger.
- A four-pair periodic sharing control with the same parabolic rule.

Compare the selected predictor to both zero and constant sharing. Require lower pooled MAE and improvement over both in a majority of the nonempty outer bands. Report performance by closure proximity. No claim of independent observations.

## 18 · Can the contrasts recover a missing mass?

For each identifiable even-even site hide its mass. Use all 403 contrasts to predict it by fitting the additive part to the other masses. Derive a rank-based identifiability test and compare the analytic predictions with explicit refits. Separately average all available local six-point predictions for that site, each using five observed neighbors. Use the same neighbors and targets when comparing corrections. Record the number of unidentified sites and propagate mass errors. Compare the Test 17 selection with fixed zero, fixed constant and a purely additive reference. For a positive result require lower global leave-one-out MAE and RMSE than both sharing controls, and lower local MAE on common sites. Report the non-tin, unequal-inventory subset as a sensitivity check.

These are conditional interpolations using other evaluated masses. They do not measure a stand-alone theory's absolute binding accuracy. Previous choices informed by the same evaluation are frozen.
