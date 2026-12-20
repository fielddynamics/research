# Five contrasts locate the torsion addresses

*Unnumbered proof draft · Gravity Field Dynamics · Chapter 5*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [22 exact checks](verification.txt) · [Chapter plan](https://github.com/fielddynamics/gfd-monograph/blob/558f682247a9cc1937e28a54f05c78d6694121a5/books/field-closure-of-the-tetrad/editorial/plan.md)

## What do the 24 slots have in common?

For $(a,b,c)$ choose the centre on the first cut when $b=a$ and on the second when $c=a$. Exactly one centre visit selects a torsion slot. There are six such positions per face. Their indicator $m$ is independent of any values assigned to the slots.

**Theorem.** Put $u=b+a$, $v=c+a$ in the four-element field and write $h_\ell=4\mathbf1_{\ell=0}-1$. Then

$$
8m-3=h_u+h_v-\sum_{\lambda\ne0}h_{u+\lambda v}.
$$

The key calculation replaces a product by a sum over three slopes. There are only three cases to check. Both forms vanish, one vanishes, or neither vanishes. The five kernels share the four diagonal addresses. Their punctured parts give $24$ selected and $36$ unselected positions. The resulting grade counts are $(0,1,4)$ and the squared grade norms are $(0,3,12)$.

## Prior results and scope

Start with [the prefix averages](../nested-hadamard-reflection/). [Proof 23](../recursive-triforce-closure/lean/RecursiveTriforceClosure.lean) defines `evenPoint` and proves `pointing_counts`. [Proof 26](../recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean) gives `orbit_sum_values` and `orbit_sum_plane`. [Proof 35](../hadamard-gravity/lean/HadamardGravity.lean) gives `lemma1_triple_sums` and `lemma1_orthogonal` with squared norm 192. This paper derives the signed mask before choosing any station order.

The verifier constructs the character table, takes all 21 inner products and compares them to the formula. The five coefficients describe one indicator. They do not restrict the 24 torsion values to five degrees of freedom.

## Reproduce

Use Python 3 with SymPy and a LaTeX distribution with pdfLaTeX, Latin Modern and TikZ. Run from this directory.

```sh
python verify.py
latexmk -pdf -interaction=nonstopmode -halt-on-error proof.tex
```

Each test prints PASS or exits with FAIL. The verifier uses exact arithmetic. The manuscript gives the general argument. No new Lean formalisation is claimed.
