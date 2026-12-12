# Test 27 · What must change when four quartets form oxygen?

[Task](TASK.md) · [Verifier](verify_curvature.py) · [Fixed-state responses](restricted.csv) · [Rearrangement ranges](orientation-ranges.csv) · [Four-mass windows](windows.csv) · [Summary](results.json) · [Figure PDF](curvature.pdf)

**Result.** The measured combination of four binding energies below is −7.663098 MeV. The frozen Test 02 baseline contributes −1.127604 MeV. A correction based on unchanged quartet states and fixed pair interactions contributes exactly zero, leaving **−6.535494 MeV** unexplained. Rearrangement escapes the identity. The data used here cannot select a unique rearrangement mechanism.

![The correction implied by a fixed pair model and the measured difference across 13 mass windows.](curvature.png)

## The hypothesis

The [rank-17 study](../test-26-orbit-energies/) suggests testing whether **correlations** can explain the missing energy. Consider one 16-cell corner. In base-four addresses its four quartets can be represented by 00*, 01*, 02* and 03*. The first is inactive on the inner matching. The other three are the variable neighbors. Retain the first and choose zero, one, two or three of its neighbors, corresponding to mass numbers 4, 8, 12 and 16.

At each count average uniformly over subsets of that size. Applying all 24 corner permutations gives exactly the minimum masks from [Test 21](../test-21-junction-strength/), with equal multiplicity at each mass number. Each quartet has two protons and two neutrons. This is a bookkeeping hypothesis about occupancy. The mass data alone do not establish localized alpha clusters in these states.

Here is the key restriction. Draw one joint set of amplitudes for the four quartets. Whenever a subset is evaluated, retain the amplitudes on its occupied quartets. The joint draw can correlate their orientations arbitrarily. Its distribution and the pair interaction coefficients must be the same for all restrictions. This tests a fixed description of several systems, without assuming that a particular physical sequence of formation occurred.

## A finite-difference theorem

For one realization let $x_i$ indicate the presence of active neighbor $i$. A fixed one- and two-quartet energy has the form

$$E(x)=h_0+\sum_{i=1}^3 h_i x_i+\sum_{i<j}h_{ij}x_i x_j.$$

All interactions with the retained quartet enter the constant and linear coefficients. The coefficients can depend on the joint orientation. A fixed quadratic Hamiltonian on additive amplitudes has this form because $x_i^2=x_i$. Either orbit penalty in Test 26 qualifies. Signed combinations and arbitrary constant scales also qualify.

Write $\bar E_k$ for the average at $k$ active neighbors. Then

$$\bar E_k=h_0+\frac{k}{3}\sum_i h_i+\frac{k(k-1)}{6}\sum_{i<j}h_{ij}.$$

Consequently

$$\bar E_3-3\bar E_2+3\bar E_1-\bar E_0=0.$$

The identity holds before averaging the joint state, so correlations within the common distribution cannot change it. For a general function on the three binary variables the left side isolates the coefficient of $x_1x_2x_3$ in the multilinear expansion. A nonzero coefficient after eliminating unobserved variables can arise from state relaxation or a change in the baseline. It does not identify a microscopic three-body force.

**Checks.** The verifier contracts the eight subset rows with the third-difference signs and checks that the full quadratic matrix vanishes in integer arithmetic. It also tests $6^4=1,296$ locally balanced assignments under all 24 label permutations, or 31,104 identities per rule, with both contact and trigram exchange. The [restricted table](restricted.csv) lists the responses grouped by identical averages. It recovers the Test 26 local means when assignments are equally likely.

## A physical target in MeV

For positive total binding energy $B$, form

$$D=B(^{16}\mathrm O)-3B(^{12}\mathrm C)+3B(^{8}\mathrm{Be})-B(^{4}\mathrm{He}).$$

The terms linear in proton and neutron counts vanish. The calculation uses the negative of the same combination of AME2020 atomic mass excesses and cross-checks the lab's binding table. Replacing every binding by its value relative to the corresponding number of isolated alphas leaves $D$ unchanged.

| Relative to isolated alphas | AME2020 | Test 02 | Required change |
|---|---:|---:|---:|
| He-4 | 0 | 0 | 0 |
| Be-8 | −0.091840 | 6.403661 | −6.495501 |
| C-12 | 7.274748 | 14.722474 | −7.447727 |
| O-16 | 14.436666 | 23.828835 | −9.392169 |
| Third difference | −7.663098 | −1.127604 | **−6.535494** |

Any fixed pair correction that matches the first two nontrivial thresholds would put oxygen at **20.972159 MeV** relative to four alphas. This is conditional elimination using two known values. It is not an independent prediction. More generally the triangle inequality forces at least one of the three relative errors to reach $6.535494/7=0.933642$ MeV. For four unconstrained absolute binding errors the bound is $6.535494/8=0.816937$ MeV.

The propagated standard deviation of $D$ from the listed mass uncertainties is 0.00010500 MeV under independence. A bound allowing arbitrary covariance is 0.00010545 MeV, the sum of the weighted marginal uncertainties. Neither includes model uncertainty. The baseline has sizeable errors on individual masses. Thus the residual is a constraint on a proposed improvement to that baseline.

## What if the state changes with the inventory?

A separate calculation fixes an occupied subset at each size and averages over the 24 label permutations. The extreme contact responses attainable by independently choosing balanced orientations are 0 to 4/3 at Be, 0 to 10/3 at C, and 0 to 6 at O. Intermediate means can be obtained by mixing states.

As an explicit **fitted counterexample**, set the contact scale from Be at its maximum, approximately 4.871626 MeV per response unit. Then C and O would require mean responses 1.52880 and 1.92793. Both lie within their respective ranges. The corresponding mixtures of the upper and lower extremes have upper weights 0.459 and 0.321, chosen using those same observations. This shows exactly where the obstruction ends. It provides no out-of-sample evidence and no derivation of a coupling constant.

The next discriminating calculation is to minimize or average a separately specified interacting energy at each inventory, allowing labels to reorganize. Its scale and state rule must come from independent inputs for a predictive test. Check all three thresholds as well as $D$. The 12 later sliding windows in [windows.csv](windows.csv) provide context only. The four-quartet corner argument does not apply unchanged across sectors or boundaries.

Run **python verify_curvature.py --plot** in this folder after Test 26. The experimental data are reused retrospectively.
