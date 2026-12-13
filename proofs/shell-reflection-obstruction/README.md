# A Shell-Reflection Obstruction for Nuclear Binding Forecasts

*Proof 32 · Gravity Field Dynamics (GFD) · Field Dynamics Research*

`nuclear-binding` `shell-reflection` `mixed-differences` `Walsh-contrasts` `AME2020` `proof`

---

This folder holds a three-page proof ([PDF](shell_reflection_obstruction.pdf), [LaTeX](shell_reflection_obstruction.tex)), a [Python verifier](verify_shell_reflection_obstruction.py) with [40 checks](verify_output.txt) and the [19 evaluated mass records](masses.csv) used in the application.

**What the model loses.** At the first step above oxygen-16 and the final step into calcium-40, the shared load is traversed in opposite directions. The mixed difference uses a plus sign for both diagonal corners. It therefore returns the same value for entering and leaving. This ambiguity also pairs magnesium-24 with argon-36 and silicon-28 with sulfur-32. Reflection here means position within a shell, distinct from exchanging protons and neutrons.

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
