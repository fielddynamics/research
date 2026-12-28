# Proof 37 · From channel averages to the coupling polynomial

*Gravity Field Dynamics · Chapter 4*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [24 exact checks](verification.txt) · [Chapter plan](https://github.com/fielddynamics/gfd-monograph/blob/558f682247a9cc1937e28a54f05c78d6694121a5/books/field-closure-of-the-tetrad/editorial/plan.md)

## What changes when four channel means are reflected?

[Proof 31, §5](../hadamard-vortex-return/proof.tex) gives the reversal and signed trace. This proof starts from the means and factors the operation into two nested reflections.

Start with means $(4,2,1,1)$. Reversing their deviations about the common mean gives $(0,2,3,3)$. Adding one offset per channel preserves every within-channel difference. In the common-turn invariant contrast space, exactly four directions change sign. All 21 dimensions survive.

**Lemma.** Let $P_j$ average over all digits beyond the first $j$ and set $D_j=P_j-P_{j-1}$. Then

$$
(2P_1-I)(2P_2-I)=I-2D_2,\qquad
\operatorname{tr}_{V_{21}}(I+(s-1)D_2)=17+4s.
$$

The manuscript derives the rule from the means, proves the rank counts, and separates signed trace, rank and squared norm. The assumptions specify which readings change. They do not determine a physical value of $s$.

## Which trace?

| Space | Dimension | Middle rank | Trace |
|---|---:|---:|---:|
| All readings | 64 | 12 | $52+12s$ |
| Common-turn invariants | 22 | 4 | $18+4s$ |
| Invariant contrasts | 21 | 4 | $17+4s$ |

Removing the constant leaves one face contrast. At reversal the trace is 13 and the rank is 21. The face pointing count gives the same polynomial under a separate weighting. With one reversed child among $K$, its middle coefficient is $(K-2)^2$, which equals $K$ only at $K=1$ and $K=4$. [Chapter 5](../five-contrast-torsion/) exhibits a field on which pointing and depth reversal disagree.

## Prior results and scope

[Proof 23](../recursive-triforce-closure/) gives the separate pointing check.

[Proof 26](../recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean) supplies `grade_counts`, `invariant_directions` and `graded_traces`. This note uses detail labels 1–3 in place of the Lean grade codes 0–2. Its projection factorization and real parameter calculation are checked separately below.

## Reproduce

Use Python 3 with SymPy and a LaTeX distribution with pdfLaTeX, Latin Modern and TikZ. Run from this directory.

```sh
python verify.py
latexmk -pdf -interaction=nonstopmode -halt-on-error proof.tex
```

Each test prints PASS or exits with FAIL. The verifier uses exact arithmetic. The manuscript gives the general argument. No new Lean formalisation is claimed.
