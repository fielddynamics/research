# A signed Singer basis from the torsion mask

*Unnumbered proof draft · Gravity Field Dynamics · Chapter 6*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [26 exact checks](verification.txt) · [Chapter plan](https://github.com/fielddynamics/gfd-monograph/blob/558f682247a9cc1937e28a54f05c78d6694121a5/books/field-closure-of-the-tetrad/editorial/plan.md)

## Can one probe distinguish all 21 directions?

Yes, with signed linear readings. Use the [five-contrast mask](../five-contrast-torsion/) and the precise order of [Proof 35](../hadamard-gravity/proof.tex). With $Ce_j=e_{j+1\bmod 21}$ and $q=e_7+e_{14}-e_9-e_{15}-e_{18}$, the synthesis matrix is

$$
\mathcal B=[q,Cq,\ldots,C^{20}q],\qquad \det\mathcal B=-2^{19}.
$$

The proof separates the 21st roots into cube roots and seventh roots. The three factors at the trivial seventh root give $-16$. Each remaining conjugate pair contributes $8\cdot2^2$. This also gives the squared singular values, with multiplicities, without numerical eigensolvers.

## Prior results and scope

[HadamardGravity.lean](../hadamard-gravity/lean/HadamardGravity.lean) defines `Lmap`, `v0` and `uc`. Its `lemma2_cycle` supplies the order and `lemma1_orthogonal` fixes the normalization. The new test recovers $q$ from the 64-address indicator before computing the determinant by integer elimination and by cyclotomic resultants.

The integer determinant belongs to $q$. The centred mask in unit coordinates is $\sqrt3\,q$. The signed measurement matrix is the transpose of the synthesis matrix. The four shifted intensity marks of Proof 35 are a separate experiment. This theorem assumes neither physical mixing nor equal station gains.

## Reproduce

Use Python 3 with SymPy and a LaTeX distribution with pdfLaTeX, Latin Modern and TikZ. Run from this directory.

```sh
python verify.py
latexmk -pdf -interaction=nonstopmode -halt-on-error proof.tex
```

Each test prints PASS or exits with FAIL. The verifier uses exact arithmetic. The manuscript gives the general argument. No new Lean formalisation is claimed.
