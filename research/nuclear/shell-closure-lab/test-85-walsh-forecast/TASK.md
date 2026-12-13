# Test 85 · Forecast design

**Question.** Can we beat repetition of the last gain and identify what the Hadamard operation adds? This is a retrospective experiment. The data and prior tests have already been examined.

## Comparisons specified before scoring these variants

Recreate all 1,957 Test 84 follow-up windows and the A ≤ 192 subset. Report mean and median absolute errors and RMSE in MeV. The first benchmark permits the same four known diagonal masses as the old capacity model.

1. Test repetition, the original 1/64 rule and a repeat forecast corrected by the predicted second difference of the Test 01 Paper XIII envelope, then the Test 02 charge correction and Test 03 additive shell penalty. Include Test 03's liquid-drop control with and without shell penalty. Keep archived constants unchanged.
2. Use those same inputs to estimate how much the two past curvature modes matter. Compare learning the scale of the liquid-drop and shell corrections separately with adding the sum and difference of past curvatures. Fit by least absolute deviations on other proton-number blocks. Hold out ten consecutive target Z values at a time and discard all training windows sharing any test proton number, including inputs. No intercept. Compare to the same regression in raw coordinates.
3. Separately, use a 2 by 2 Walsh transform on the proton-neutron grid, steps of two. This changes the required measurements. Withhold the upper corner. Predict the mixed coefficient using zero, Test 02, and Test 03's liquid-drop formula with and without its contact term. Check the exact cancellation of additive shell corrections and compare with the original forecasts on matched rows. Report a full-coverage rule using plain repeat at missing rectangles.
4. Separate shell and non-shell windows by whether a proton or neutron count of the penultimate nucleus is within one of 2, 8, 20, 28, 50, 82, 126. Record oxygen and zinc even if a method fails. Keep the existing Zn-64 calibration of Paper XIII explicit.

The archive's measured constants and previously inspected samples preclude independent physical validation. The questions concern comparative prediction and algebra. No fitting to the held-out targets, selection by target residual or tuning on oxygen.

## Additional checks after inspecting the first aggregate results

- Test a nearby mixed coefficient from the preceding nucleus at (Z−1,N−1), predicting the same mixed difference after scaling inversely with central A. Compare to no scaling. These extra neighboring measurements may change the errors independently of the basis. If unavailable, use the planned rectangle with contact, then the blocked diagonal forecast.
- Use the FRDM table's AME2003 availability flag as a historical proxy. For the fitted model use only five-mass windows entirely flagged 1 to estimate coefficients. Test flagged 0 endpoints only when their four diagonal inputs are all flagged 1. Restrict all rectangle inputs the same way. The values are AME2020 revisions. This tests coverage transfer, not a historical blind forecast.

## Final exploratory control

The shorter step uses the six-mass Garvey–Kelson relation. After testing it, compare the two scales on the common set and estimate a one-coefficient blend with the same block exclusions. For the availability proxy train the blend only on fully flagged neighborhoods. These later comparisons are exploratory.

**Completed.** The same-input correction and the neighboring-mass forecasts both improved average error. Basis equivalence, the coverage limitation, and exceptions for light nuclei are documented in [README.md](README.md).
