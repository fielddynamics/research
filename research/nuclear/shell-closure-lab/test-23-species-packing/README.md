# Test 23 · Species labels open four directions but leave a large ambiguity

**Completed · One 64-cell sector.** [Task](TASK.md) · [Frozen rules](../test-25-chamber-transfer/PROTOCOL.md) · [Verifier](verify_species.py) · [Extrema and means](inventories.csv) · [Coefficients](coefficients.csv) · [Contrast grid](grid.csv) · [Results](results.json)

## Hypothesis and method

Use one nucleon per occupied address. Recover every tied minimum-cut configuration at unit weight with the [Test 21](../test-21-junction-strength/) algorithm. The counts agree with Test 20 at all 65 populations. Assign $s_i=+1,-1,0$ for proton, neutron and empty. Take $R=\|MQs\|^2$ with one oriented difference per special edge and simultaneous rotation average $Q$.

Each of the four edge orbits involves six distinct sites. The two triples have $a,b$ occupied sites, with $i,j$ protons. That orbit contributes $(2(i-j)-a+b)^2/3$. Convolve the minimum and maximum costs of all four orbits by proton count, allocating any remaining protons to occupied sites outside the matching. This accounts for all labelings without listing every permutation. Direct brute force checks every labeling through $A=8$. All 24 vertex permutations preserve the minimizing sets and the orbit partition after moving the axis. Species exchange reverses the sign of $s$ and leaves the norm unchanged. No history enters.

## Findings

There are 2,600 minimizing masks across all populations. Of 2,145 nonnegative inventories, **2,062** have distinct minimum and maximum response. The count includes formal inventories outside the measured chart. At $(Z,N)=(8,8)$ the range is 0 to 12, with uniform mean $32/15$. Both matchings give that same mean. The unlabelled sum gives zero there. At $A=64$, moving a single proton among 63 neutron labels gives projected amplitudes spanning all four invariant directions. This is an algebraic example, not a proposed nucleus.

For the frozen uniform average, let $D$ be the mean sum of $a+b$ and $B$ the mean sum of $(a-b)^2$ over optimal masks, both summed over the four orbits. Distinct occupied sites have expected sign product $\rho=1-4ZN/[A(A-1)]$ for $A>1$. Consequently

$$\overline R=\frac{(1-\rho)D+\rho B}{3}=\frac{B}{3}+c_A ZN,\qquad c_A=\frac{4(D-B)}{3A(A-1)}.$$

This is a quadratic isobar law conditional on exchangeable labels. Since $ZN=(A^2-(N-Z)^2)/4$, a mass-dependent asymmetry coefficient can mimic it. The actual geometry enters through $c_A$. The six-point contrast of [Test 13](../test-13-mixed-asymmetry/) reduces exactly to

$$\mathcal A[\overline R]=2(Z-N)(2c_A-c_{A-2}-c_{A+2}).$$

The verifier checks the formula over the triangular grid for both matchings. Of 1,770 complete formal comparisons, 1,740 have nonzero response and 1,540 distinguish the matchings. These counts establish sensitivity only. [Test 25](../test-25-chamber-transfer/) restricts the comparison to the measured chart and the earlier controls.

## Verdict

The distance $d=\min(k,L-k)$ follows by counting changes needed to reach an empty or full shell on **any** graph. The ensemble law above has no intrinsic mid-shell corner at fixed A. It does not derive Test 19's distance rule. No energy or state-selection law picks a particular assignment among the ties. Beyond 64, a new sector would require a rule for distributing the two species and coupling sectors. No such rule was assumed. Run `python test-23-species-packing/verify_species.py` from the lab root.
