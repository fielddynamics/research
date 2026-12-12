# Task 23 · Does the present proton–neutron configuration generate shell distance?

**Completed · Start with equal weights · Species and occupancy**

[Plan](../TETB_PLAN.md) · [Prefix cancellation](../test-17-element-transfer/) · [Valence control](../test-19-parity-transfer/) · [Complete contrasts](../test-13-mixed-asymmetry/)

**Hypothesis.** Interior contacts make the response depend on how protons and neutrons share a configuration at fixed total count. A count-only term $g(A)$ vanishes from every Test 13 comparison. Separate terms $u(Z)+v(N)$ also vanish.

- [x] First test the proposed four-direction contribution without mass data. For an occupied set $S$ in a shell of $L$ places, the minimum Hamming distance to the empty and full states is already $\min(|S|,L-|S|)$ on any graph. Specify what extra prediction requires the interior links.
- [x] Use a tractable first model for $A\le64$. Give each occupied address one species label, with $Z$ proton and $N$ neutron labels. Enumerate or optimize over all tied minimum-cut configurations and assignments. Compute the attainable range of $\|M Q_{\rm cell}(p-n)\|^2$, where $M$ contains the twelve oriented contact differences, $Q_{\rm cell}$ averages over the threefold rotation and $p,n$ are disjoint binary occupation vectors. Compare with the species-blind sum and the 12-link matching control.
- [x] Check exchange symmetry, tetrahedral relabeling including the selected rotation axis and independence of arrival order. Avoid selecting a different tied assignment for each isotope by its measured energy. If symmetry leaves a range, report the range. An averaging or minimization prescription needs its own justification.
- [x] Freeze any unique response before scoring it. Take the six-point difference on every complete in-domain comparison. Count nonzero rows against the old prefix rule on exactly the same rows. Compare shell-distance behavior with the smooth parabolic control at the same endpoints, especially around half filling.
- [x] For larger systems derive a rule for sector transitions and proton and neutron sharing before extrapolating. Keep the finite-sector result if no such rule follows.

**Decision.** Advance a geometry-specific mechanism only if the contribution survives additive cancellation and changing the interior links changes an observable at fixed inventories. A nonunique prediction or a generic Hamming identity is a useful limit. Record whether the input unit is a nucleon or a pair throughout.

**Deliverables.** State conventions, symmetry and tie checks, response ranges by inventory, support table and a frozen candidate or an explicit obstruction.
