# A Shell-Reflection Obstruction for Nuclear Binding Forecasts

*Proof 32 · Gravity Field Dynamics (GFD) · Field Dynamics Research*

`nuclear-binding` `shell-reflection` `mixed-differences` `Walsh-contrasts` `AME2020` `proof`

---

This folder holds a three-page proof ([PDF](shell_reflection_obstruction.pdf), [LaTeX](shell_reflection_obstruction.tex)), a [Python verifier](verify_shell_reflection_obstruction.py) with [40 checks](verify_output.txt) and the [19 evaluated mass records](masses.csv) used in the application.

**What the model loses.** At the first step above oxygen-16 and the final step into calcium-40, the shared load is traversed in opposite directions. The mixed difference uses a plus sign for both diagonal corners. It therefore returns the same value for entering and leaving. This ambiguity also pairs magnesium-24 with argon-36 and silicon-28 with sulfur-32. Reflection here means position within a shell, distinct from exchanging protons and neutrons.

[**Latest follow-up**](#two-shell-follow-up) · Test 93 checks the occupied-background model against a second shell, from titanium-44 to nickel-56.

## Reconstructing the binding table

[Chapter 9 corollary](reconstruction.pdf) · [Source](reconstruction.tex) · [Seven symbolic checks](reconstruction-checks.txt) · [Python](verify_reconstruction.py) · [Lean scope](LEAN_AUDIT.md)

A single mixed difference is four times the mean-normalized Walsh product coefficient. Given every difference on a complete rectangular grid, the first row and first column recover the entire table. Without those edges, arbitrary additive row and column terms remain invisible. The six reflected targets alone do not furnish a complete grid.

Run `python3 verify_reconstruction.py` and `pdflatex -halt-on-error reconstruction.tex` in this directory. Run `lake build GridInverse` in [lean/](lean/) to check the supplement independently.

## How close is the binding-energy curve?

[**Test 86**](../../research/nuclear/shell-closure-lab/test-86-three-neighbor/) forecasts one missing binding energy at a time from three measured neighbors. On **1,732 nuclei across 96 elements**, the shell-sharing forecast has a mean absolute error of **0.311 MeV per nucleus**. It places **1,639 of 1,732 nuclei (94.6%)** within 1 MeV of AME2020.

[![Binding per nucleon peaks at nickel-62 in AME2020 and chromium-52 in the forecast. The error plot below shows the largest deviations among light nuclei.](figures/binding-curve.png)](figures/binding-curve.pdf)

[Two-page comparison (PDF)](figures/binding-curve.pdf) · [Interactive chart (download the HTML and open locally)](figures/binding-curve.html) · [All 1,957 isotope forecasts (CSV)](figures/isotope-errors.csv)

**Reading the curve.** Several nuclei can have the same mass number $A$. The upper panel connects the highest binding energy per nucleon at each $A$, selected independently for AME2020 and the forecast. Within this sample AME2020 peaks at nickel-62 (8.7946 MeV per nucleon), while the forecast peaks at chromium-52 (8.8011). The lower panel compares every forecast with the same nucleus in AME2020. Positive values mean excess predicted binding.

**What the model adds.** Three measured neighbors already supply most of the curve. The model estimates the remaining mixed difference. On the same 1,732 targets, the mean absolute error in total binding changes as follows.

| Forecast | Mean absolute error (MeV) |
|---|---:|
| Three neighbors alone | 1.824 |
| Add the symmetry and Wigner terms | 0.346 |
| Also add shell sharing | **0.311** |
| Also add the middle Hadamard grade | 0.316 |

Shell sharing reduces the error by 9.9% relative to the symmetry and Wigner terms. Adding the middle grade slightly increases it. Across all 1,957 targets, including 225 with alternative neighbor arrangements, the shell-sharing error rises to 0.403 MeV.

**Why Proof 32 matters.** The shell-sharing forecast misses neon-20 by −2.572 MeV and calcium-40 by −0.191 MeV. These are two reflected steps. Test 86 fits coefficients on other elements for each held-out band. Proof 32 asks how small the **largest** error can be on six targets when **one common rule** must serve all six. Its bound and the full-sample mean answer different questions.

## Shell reflection and the three invariant grades (Theorem 1 and Lemma 1)

Use one frozen prediction rule for all six step-two, equal-proton-and-neutron targets. Add the standard symmetry contribution with a common coefficient to any function of the following mixed differences.

- Any number of surfaces built from the separate pair loads $U(k)=k(6-k)/6$.
- A constant-coefficient Wigner term.
- Any or all of the three equal-weight, simultaneous-turn prefix bilinear forms defined in the PDF, in the address order of Test 86.

Every such correction agrees at reflected steps. Conversely, the three distinct shared-load differences alone can represent every reflection-symmetric correction on the six targets. The rank-1, rank-4 and rank-16 reads give the identical tuple $(3/64,1/48,1/4)$ at every step. Changing their weights or applying a nonlinear function to those differences cannot recover the missing direction.

## Sharp error bounds (Theorems 2 and 3) and AME2020 application (Corollary 1)

The measured mass of each target is compared with its forecast from three known neighbors and one estimated mixed difference. The table gives the **smallest achievable maximum absolute error** across these six targets. Even an optimizer given the six answers cannot do better inside the stated classes.

| Shared model | Best worst-case error in MeV |
|---|---:|
| Symmetry coefficient fixed at 23.29 MeV, arbitrary reflection-symmetric correction | 1.280584 |
| Same with one freely chosen symmetry coefficient | 0.701912 |
| Also fit one linear weight on the signed shared load in Section 4 | 0.558491 |

These are conditional bounds using the tabulated mass values. They do not describe average errors across the full chart. Test 86 uses different fitted coefficients for different held-out bands. A rule with explicit mass dependence, other interactions or normalized powers before differencing can also fall outside this theorem. The signed surface is a trial extension with no claim to a microscopic derivation.

For each pair let $\epsilon_i$ be the sum of the quoted standard uncertainties from both four-corner measurements, converted to MeV. If each input changes by at most its own quoted standard uncertainty, the triangle inequality bounds the changes in the three lower-bound expressions by $\epsilon_1/2$, $(r_1\epsilon_3+r_3\epsilon_1)/(2(r_1+r_3))$ and $\sum_i |w_i|\epsilon_i/(2\|w\|_1)$ respectively. Rounding the verified limits up gives 0.401, 0.222 and 0.190 keV. These are deterministic sensitivity checks. No statistical independence or confidence level is assumed.

## Implication for a further linear term (Section 6)

For a proposed additional linear term, take its three differences in the order Ne–Ca, Mg–Ar, Si–S. Dot them with $w=r\times t$ from Section 4. A zero result leaves the signed-model obstruction intact. A nonzero result permits exact interpolation with enough adjustable parameters. Predictive evidence would require deriving or freezing the coefficients independently and evaluating another shell.

## Follow-up on the oscillator response

[Test 92](../../research/nuclear/shell-closure-lab/test-92-cube-reflection/) applies Section 6 to a projected cube response. It adds an independent direction but leaves Si-28 and S-32 indistinguishable at the correction level. With fixed symmetry and arbitrary reflected corrections, adding this term changes the sharp worst-case bound from 1.280584 to 1.049611 MeV. Held-out mean error on the 1,732 step-two targets rises from 0.311398 to 0.316211 MeV. The original proof and benchmark remain unchanged.

## Two-shell follow-up

[**Occupied-background derivation and tests**](../../research/nuclear/shell-closure-lab/test-93-occupied-background/) · [Exact matrices](../../research/nuclear/shell-closure-lab/test-93-occupied-background/two_shells.txt) · [All forecast scores](../../research/nuclear/shell-closure-lab/test-93-occupied-background/scores.csv)

A shared proton–neutron slot now interacts with the slots already occupied. The mixed difference includes their contributions, separating Si-28 and S-32 by a term proportional to $-K_{76}$. The coefficient learned from other elements supplies only **0.000256 MeV** of the **2.099223 MeV** required after the fixed symmetry term. Adding this projected cubic term raises the 1,732-target MAE from 0.311398 to 0.313969 MeV.

**Why a second shell matters.** An exploratory combination of the projected bilinear response and a raw cubic response can fit the original six nuclei to a worst error of 0.191288 MeV. Carrying those same slopes into the next shell gives the wrong sign for both new pair differences. Refitting one common pair of slopes to all ten targets leaves a best worst-case error of 0.705332 MeV. These optimizations use the answers and allow an independent midpoint for each reflected pair.

[![AME2020 residuals compared with the six-target fit carried into the next shell](../../research/nuclear/shell-closure-lab/test-93-occupied-background/two-shells.png)](../../research/nuclear/shell-closure-lab/test-93-occupied-background/two-shells.pdf)

**A new exact constraint.** Order the pair differences of the proposed corrections as Ne–Ca, Mg–Ar, Si–S, Ti–Ni and Cr–Fe. For the same two terms in Test 86 address order, even allowing independent signed weights for all seven classes invariant under digit permutations and simultaneous nonzero-symbol relabeling, every predicted vector $x$ satisfies

$$-x_1-2x_2+4x_3+2x_4+x_5=0.$$

With the symmetry coefficient fixed at 23.29 MeV, the measured residuals give 4.718334 MeV on the left. The exact rank-four calculation gives a sharp worst-error floor of **0.235917 MeV** across ten nuclei for this expanded family. Allowing each mass to vary within its quoted standard uncertainty changes that floor by at most 0.002598 MeV. [Full assumptions, certificate and limitations](../../research/nuclear/shell-closure-lab/test-93-occupied-background/README.md)

This follow-up extends the research around Proof 32. The three-page proof, its signed-model bound and its 40 original checks remain unchanged.

## Contents

| File | Contents |
|---|---|
| [`shell_reflection_obstruction.pdf`](shell_reflection_obstruction.pdf) | Two-column preprint, three pages |
| [`shell_reflection_obstruction.tex`](shell_reflection_obstruction.tex) | LaTeX source including the diagram |
| [`iopjournal.cls`](iopjournal.cls) | IOP class shared with the vortex and Hadamard proofs |
| [`verify_shell_reflection_obstruction.py`](verify_shell_reflection_obstruction.py) | Rational checks of the geometry and error bounds |
| [`verify_output.txt`](verify_output.txt) | Standalone verifier output |
| [`masses.csv`](masses.csv) | AME2020 atomic mass excesses and standard uncertainties in keV |

## Reproduce

From this directory, use Python 3.10 or later and a TeX installation with pdfLaTeX, TikZ, amsthm and booktabs. Run pdfLaTeX twice to resolve citations and equation references.

```sh
python3 verify_shell_reflection_obstruction.py
pdflatex shell_reflection_obstruction.tex
pdflatex shell_reflection_obstruction.tex
```

The verifier uses the Python standard library. The mathematical checks use exact fractions. For an additional comparison with the repository data, run `python3 verify_shell_reflection_obstruction.py --lab` in the checkout. This compares all 19 records and the six Test 86 targets. The analytical proof has no Lean formalization.

## Related

Data come from M. Wang et al., [AME2020, part II](https://doi.org/10.1088/1674-1137/abddaf), via the lab's [mass excesses](../../research/nuclear/shell-closure-lab/data/ame2020_mass_excess.csv) and [uncertainties](../../research/nuclear/shell-closure-lab/data/ame2020-sigma.csv). The PDF derives the result directly. Related work includes [Proof 26](../recursive-field-closure-response/), [Proof 28](../isobar-error-floor/) and [Test 86](../../research/nuclear/shell-closure-lab/test-86-three-neighbor/). Repository-relative links require the checkout.

[Tests 87–91 · From shell counts to energies](../../research/nuclear/shell-closure-lab/SHELL_ENERGIES.md) follow up on the information lost under reflection. [Test 88](../../research/nuclear/shell-closure-lab/test-88-transition-exchange/) derives the four-orientation spectrum. [Test 91](../../research/nuclear/shell-closure-lab/test-91-boundary-transfer/) compares nuclear forecasts with zero, one and three measured neighbors.
