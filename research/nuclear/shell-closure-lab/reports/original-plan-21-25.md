# TetB chamber research plan · Tests 21–25

**Status · Five planned tasks.** The central question is whether the twelve interior junctions change a measurable prediction beyond what shell distance and the exterior already explain.

Test 20 found that every 64-cell address touches the exterior, yet twelve contacts occur inside TetB. The first octahedral gap coincides with the TetA–TetB intersection. Continuing the recursion to depth three is a resonance hypothesis beyond the existing spatial lattice. Both contact rules reproduce the three exposed links of a filled 16-cell corner, so that example cannot decide between them.

| Task | First question | Result needed |
|---|---|---|
| 21 · Junction strength | Does recursive filling survive unequal contact weights? | Exact interval of strengths and first competing configurations |
| 22 · Boundary response | Can a face read distinguish the four sensitive directions? | A distinguishing response or a certificate of invisibility |
| 23 · Species packing | Can two species give a signal at fixed total count? | An assignment rule with a measurable contrast or bounds on ambiguity |
| 24 · Alpha thresholds | What changes the sign between beryllium and oxygen? | One scale and a threshold table, or a scale-free obstruction |
| 25 · Transfer | Does any gain persist across elements? | Matched comparisons by parity and proton range |

## Execution order

- [ ] **21** Start the exact packing calculation. No mass data are needed.
- [ ] **22** Start with equal weights and the exterior control. Revisit the result over the interval from 21.
- [ ] **23** Start with the same two controls. Use 22 to identify which modes can be read and 21 to test robustness.
- [ ] **24** Reproduce the alpha thresholds and contact-count obstruction immediately. Use 22–23 for a candidate energy contribution only if its inputs are defined.
- [ ] **25** Prepare the reference comparisons independently. Freeze one candidate before scoring. If the physical bridge remains open, finish the mathematical diagnostics and record the missing input.

## Lab rules

Each task has its own work order. Keep the hypothesis, assumptions, calculation, observations, counterexamples and verdict together in the numbered folder. Commit each completed experiment separately and add it to the lab runner when its verification script and reference outputs exist. Preserve negative findings. Keep the previous binding rule as the control. The planned tests do not change it.

---

# Task 21 · How strong must the twelve interior contacts be?

**Planned · Start here · Exact optimization**

Plan · Contact list · Optimizer

**Hypothesis.** The recursive address order remains optimal for a nonzero interval of interior coupling strengths around equal weighting. The alternative is that equal weighting is a special tie.

For a binary configuration $b$, hold the 114 exterior contacts at unit strength. Write $C_{\rm out}$ and $C_{\rm in}$ for the numbers of occupied–empty contacts of each kind. Minimize

$$E_\lambda(b)=C_{\rm out}(b)+\lambda C_{\rm in}(b),\qquad \lambda\ge0,\qquad \sum_i b_i=k.$$

- [ ] Extend the Test 20 recursion. For each population, corner mask and interior cut count retain the smallest exterior cut, tie count and witness. Take the lower envelope of the resulting lines using rational breakpoints.
- [ ] For each $k=0,\ldots,64$ find the full interval where the first $k$ addresses are optimal, including endpoint ties. Intersect all 65 intervals. Separately record when a complete quartet and a complete 16-cell corner cease to be minimizers.
- [ ] Check $\lambda=0,1$ against the archived tables. Check complement symmetry and brute-force small cases. For a control, move the 12 weighted links to a different disjoint matching of existing edges using a published deterministic permutation or seed. Preserve the graph and label any change in weighted degrees.
- [ ] Plot the breakpoints and save a counterexample configuration for each lost optimum.

**Early check.** At $k=2$ the prefix 000,001 costs 5. The competing pair 012,021 has four exterior mismatches and two interior ones. Prefix optimality therefore requires $\lambda\ge1/2$. Check whether another count imposes a stronger condition.

**Decision.** Call the all-count result robust to small perturbations only if 1 lies strictly inside the common interval. If it is an endpoint or isolated, identify the responsible occupancies. A favorable interval alone cannot select a physical coupling.

**Deliverables.** Verifier, exact interval and witness table, diagram and lab record. Pass the intervals to Task 22 without choosing a weight from nuclear masses.

---

# Task 22 · Can a face measurement detect an interior resonance?

**Planned · Can start alongside Task 21 · Linear response**

Plan · Interior modes · Earlier full-cell elimination

**Hypothesis.** An accessible surface drive can distinguish the chamber from the exterior-only graph. Four invariant fine directions respond to the added quadratic cost. Their visibility to a particular drive is unknown.

- [ ] Form the graph Laplacian $L_\lambda=L_{\rm out}+\lambda M^TM$ with one signed incidence row in $M$ per interior contact. Verify the 12 independent rows and the four invariant combinations under simultaneous threefold rotation $Q$.
- [ ] Define a four-column face read $F_{wi}=1$ if cell word $w$ omits digit $i$, zero otherwise. Normalize each column and retain the overlap matrix. Compare the common input, the three independent zero-sum inputs and a second read using only the extreme cells 000, 111, 222, 333.
- [ ] Compare $F^T(zI-L_\lambda)^{-1}F$ at $\lambda=0,1$ using exact moments $F^TL_\lambda^jF$ first. Find the first differing moment for each read or certify equality by a rational identity. For two 64-state operators the first 128 moments suffice by Cayley–Hamilton on their direct sum.
- [ ] Compute the rank of the reachable subspace after projection onto the four invariant interior directions. Report observable pole residues, grouping degenerate eigenvalues. Zero response to one symmetric drive need not imply zero response to all drives.
- [ ] Check whether the repository's Stage VII or IX dynamics supply a justified map to these 64 amplitudes and the coupling range from Task 21. Document normalization, symmetry and any free parameters. A graph Laplacian by itself supplies neither a physical frequency nor a MeV conversion.

**Decision.** Require an explicit input and output with a nonzero difference that survives subtraction of the common mode. If the native map is absent, retain the result as a conditional graph prediction. If the reads are identical, state exactly which measurements cannot distinguish the models.

**Deliverables.** Reproducible matrices, visibility ranks, first distinguishing moments, response figure and a derivation or a precise account of the missing physical map.

---

# Task 23 · Does the present proton–neutron configuration generate shell distance?

**Planned · Start with equal weights · Species and occupancy**

Plan · Prefix cancellation · Valence control · Complete contrasts

**Hypothesis.** Interior contacts make the response depend on how protons and neutrons share a configuration at fixed total count. A count-only term $g(A)$ vanishes from every Test 13 comparison. Separate terms $u(Z)+v(N)$ also vanish.

- [ ] First test the proposed four-direction contribution without mass data. For an occupied set $S$ in a shell of $L$ places, the minimum Hamming distance to the empty and full states is already $\min(|S|,L-|S|)$ on any graph. Specify what extra prediction requires the interior links.
- [ ] Use a tractable first model for $A\le64$. Give each occupied address one species label, with $Z$ proton and $N$ neutron labels. Enumerate or optimize over all tied minimum-cut configurations and assignments. Compute the attainable range of $\|M Q_{\rm cell}(p-n)\|^2$, where $M$ contains the twelve oriented contact differences, $Q_{\rm cell}$ averages over the threefold rotation and $p,n$ are disjoint binary occupation vectors. Compare with the species-blind sum and the 12-link matching control.
- [ ] Check exchange symmetry, tetrahedral relabeling including the selected rotation axis and independence of arrival order. Avoid selecting a different tied assignment for each isotope by its measured energy. If symmetry leaves a range, report the range. An averaging or minimization prescription needs its own justification.
- [ ] Freeze any unique response before scoring it. Take the six-point difference on every complete in-domain comparison. Count nonzero rows against the old prefix rule on exactly the same rows. Compare shell-distance behavior with the smooth parabolic control at the same endpoints, especially around half filling.
- [ ] For larger systems derive a rule for sector transitions and proton and neutron sharing before extrapolating. Keep the finite-sector result if no such rule follows.

**Decision.** Advance a geometry-specific mechanism only if the contribution survives additive cancellation and changing the interior links changes an observable at fixed inventories. A nonunique prediction or a generic Hamming identity is a useful limit. Record whether the input unit is a nucleon or a pair throughout.

**Deliverables.** State conventions, symmetry and tie checks, response ranges by inventory, support table and a frozen candidate or an explicit obstruction.

---

# Task 24 · Can one energy law give both beryllium breakup and oxygen binding?

**Planned · Run the counting check immediately · Quantitative energy test**

Plan · Contact counts · Mass sources · Oxygen configuration study

**Hypothesis.** A single present-state energy law with a physically justified scale predicts why two alpha particles are slightly unbound while three and four gain binding. Treat one occupied cell per nucleon and one quartet per alpha as explicit test assumptions.

Define positive binding by $B$, and $\Delta_m=B(^{4m}X)-m B(^{4}\mathrm{He})$ at $Z=N=2m$. The known AME2020 targets are approximately −0.09184, +7.27475 and +14.43667 MeV for $m=2,3,4$. The carbon-plus-alpha threshold is $\Delta_4-\Delta_3=7.16192$ MeV. These are development cases and the last value adds no independent datum.

**A constraint already available.** Test 20's maximum occupied contact counts are 6, 13, 21 and 30 at 4, 8, 12 and 16 cells. Subtracting isolated quartets leaves 1, 3 and 6 contacts. A contact-only rule $\Delta_m=J(1,3,6)_m$ necessarily misses a sign for any single real $J$. This argument applies to that rule alone. An existing baseline can contribute its own threshold difference.

- [ ] Independently recover the thresholds from the mass table. Combine repeated mass coefficients before propagating marginal errors. Include bounds allowing correlations.
- [ ] Compare full and exterior-only predictions. Account separately for the fixed SST baseline, the contribution of isolated quartets and the additional response of the combined state. Derive any conversion from dimensionless graph response to energy from a specified action or existing energy scale. Check dimensions, sign, and double counting.
- [ ] If the physical scale cannot be derived, give scale-free constraints on the residual above the frozen baseline. Report a missing scale explicitly. Do not set it using oxygen and then score oxygen.
- [ ] Before adding further terms, freeze a prediction for neon-20 and magnesium-24 and then extend in steps of four through calcium-40 where data permit. Document the limits of an alpha-cluster reading, including competing configurations.

**Decision.** Require the correct sign on each of the first three thresholds, smaller absolute error on beryllium and oxygen than both frozen baseline and exterior control, and lower mean absolute error on the extension. Publish individual residuals even if the rule fails. The sign check alone is insufficient.

**Deliverables.** A transparent energy balance, threshold and uncertainty table, full versus exterior comparison and a decision on whether a MeV prediction is justified.

---

# Task 25 · Does the chamber improve prediction beyond known examples?

**Planned · Final comparison · Retrospective unless fresh measurements are reserved**

Plan · Projection · Element blocks · Recovery · Parity data

**Hypothesis.** A fixed chamber contribution improves nuclear predictions beyond valence distance, especially where the interior and exterior controls disagree. The earlier recovery improvement for $Z>40$ was only 0.46 keV on average.

- [ ] Before scoring, record one primary formula, its sign, normalization, sector rule, parity extension, input data hashes and eligible nuclei. Freeze SST and all inherited shell endpoints. A missing species map or energy scale limits the test to dimensionless diagnostics.
- [ ] Compare the full graph, exterior deletion, matching control, Test 02, and both Test 19 valence controls on identical rows. Repeat the exact 403-direction projection on the full even-even grid only if all required predictions exist. Otherwise rebuild and certify the restricted rank. Report excluded sites.
- [ ] Use the 357 primary local comparisons from Test 17, the three wider directions separately, and all three odd-inventory groups. Repeat held-out proton bands with overlapping training supports removed. Any calibration is secondary and must use training elements only.
- [ ] Report contrast MAE and RMSE, missing-mass interpolation, and direct binding percentage error in separate tables. Recompute the parity controls on the eligible subset. Include signed errors, tail cases, $Z\le20$, $21\le Z\le40$ and $Z>40$, plus shifts of the assumed endpoints by one pair. Use leave-one-band-out sensitivity to assess dependence on a single region.
- [ ] Where dates and provenance permit, seal a separate list of newly measured masses absent from the development data before inspecting their values. Exclude extrapolated entries. If none are available label every score retrospective.

**Decision.** For a broad improvement require smaller six-mass MAE than exterior and both valence controls on the primary even-even sample and in at least two odd-inventory groups, plus a positive gain over both valence controls for $Z>40$ and no worsening of matched direct binding error. A light-only result should be reported as such. If Task 24 lacks a scale, publish support, rank and identifiability results only.

**Deliverables.** Frozen protocol, row-level predictions, regional and parity tables, a reproducible figure and a recommendation to retain, narrow or reject the hypothesis.
