# Proof 38 · Five contrasts locate the torsion addresses

*Gravity Field Dynamics · Chapter 5*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [31 exact checks](verification.txt) · [Chapter plan](https://github.com/fielddynamics/gfd-monograph/blob/558f682247a9cc1937e28a54f05c78d6694121a5/books/field-closure-of-the-tetrad/editorial/plan.md)

## What do the 24 slots have in common?

For $(a,b,c)$ choose the centre on the first cut when $b=a$ and on the second when $c=a$. Exactly one centre visit selects a torsion slot. There are six such positions per face. Their indicator $m$ is independent of any values assigned to the slots.

**Theorem.** Put $u=b+a$, $v=c+a$ in the four-element field and write $h_\ell=4\mathbf1_{\ell=0}-1$. Then

$$
8m-3=h_u+h_v-\sum_{\lambda\ne0}h_{u+\lambda v}.
$$

The key calculation replaces a product by a sum over three slopes. There are only three cases to check. Both forms vanish, one vanishes, or neither vanishes. The five kernels share the four diagonal addresses. Their punctured parts give $24$ selected and $36$ unselected positions. The resulting grade counts are $(0,1,4)$ and the squared grade norms are $(0,3,12)$.

## What does a single probe measure?

For $f=m-\tfrac38\mathbf1$ the normalized reading is $\langle f,W_s f\rangle/\|f\|^2=(4+s)/5$. Reversal gives $3/5$. Multiplying by the pointing sign and projecting onto invariant contrasts instead gives $-f/4$. [Chapter 6](../signed-singer-basis/) recovers the trace using all 21 shifted readings.

The labels $0,1,2,3$ encode $0,1,\omega,\omega^2$. We use the graded connection dictionary of Proof 23 under proper tetrahedral rotations. A transposition fixes four selected positions and has trace zero on the torsion representation. This rules out the same dictionary under the unmodified full permutation action.

## Why the same fraction survives a change of places

Section 6 proves that every binary mask of 24 addresses invariant under simultaneous proper rotations has the same three squared grade norms. The ten possible supports all give $3/5$. Their values can still differ. Setting only the centre-first family to one and centring the record gives $-5/13$ at reversal.

[The orbit verifier](verify_masks.py) enumerates the invariant sets and applies the prefix projections directly. Its [nine supplementary checks](verification-masks.txt) include a counterexample with only a single axis fixed. No new Lean formalisation is claimed.

## Prior results and scope

Start with [the prefix averages](../nested-hadamard-reflection/). [Proof 23](../recursive-triforce-closure/lean/RecursiveTriforceClosure.lean) defines `evenPoint` and proves `pointing_counts`. [Proof 26](../recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean) gives `orbit_sum_values` and `orbit_sum_plane`. [Proof 35](../hadamard-gravity/lean/HadamardGravity.lean) gives `lemma1_triple_sums` and `lemma1_orthogonal` with squared norm 192. This paper derives the signed mask before choosing any station order.

The verifier constructs the character table, takes all 21 inner products and compares them to the formula. The five coefficients describe one indicator. They do not restrict the 24 torsion values to five degrees of freedom.

## Reproduce

Use the Python 3 standard library and a LaTeX distribution with pdfLaTeX, Latin Modern and TikZ. Run from this directory.

```sh
python verify.py
python verify_masks.py
latexmk -pdf -interaction=nonstopmode -halt-on-error proof.tex
```

Each test prints PASS or exits with FAIL. The verifier uses exact arithmetic. The manuscript gives the general argument. No new Lean formalisation is claimed.
