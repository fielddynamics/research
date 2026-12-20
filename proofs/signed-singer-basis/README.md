# A signed Singer basis from the torsion mask

*Unnumbered proof draft · Gravity Field Dynamics · Chapter 6*

[PDF](proof.pdf) · [LaTeX](proof.tex) · [Standalone verifier](verify.py) · [46 exact checks](verification.txt) · [21 independent controls](verification_referee.txt) · [Chapter plan](https://github.com/fielddynamics/gfd-monograph/blob/558f682247a9cc1937e28a54f05c78d6694121a5/books/field-closure-of-the-tetrad/editorial/plan.md)

## Can one probe distinguish all 21 directions?

Yes, with signed linear readings. Use the [five-contrast mask](../five-contrast-torsion/) and the precise order of [Proof 35](../hadamard-gravity/proof.tex). With $Ce_j=e_{j+1\bmod 21}$ and $q=e_7+e_{14}-e_9-e_{15}-e_{18}$, the synthesis matrix is

$$
\mathcal B=[q,Cq,\ldots,C^{20}q],\qquad \det\mathcal B=-2^{19}.
$$

The proof separates the 21st roots into cube roots and seventh roots. The three factors at the trivial seventh root give $-16$. Each remaining conjugate pair contributes $8\cdot2^2$. This also gives the squared singular values, with multiplicities, without numerical eigensolvers.

## What can the probe recover?

For $N=[h_0,\ldots,h_{20}]/\sqrt{192}$, the signed readings $y=\mathcal B^TN^Ta$ determine exactly $NN^Ta$. The condition number on invariant contrasts is four. On the 24 torsion slots only eight triple sums survive. The 16 invisible differences include $\delta_{001}-\delta_{002}$. All 16 fine invariant contrasts remain observable.

## How does this recover the coupling polynomial?

[One normalized mask](../five-contrast-torsion/) measures $(4+s)/5$. Each row of $\mathcal B$ has squared length five. For diagonal $A=N^TW_sN$ this gives

$$
\sum_{j=0}^{20}\frac{\langle C^jq,A C^jq\rangle}{5}=17+4s.
$$

For general $A$, measure $M=\mathcal B^T A\mathcal B$ and use $\operatorname{tr}((\mathcal B^T\mathcal B)^{-1}M)$. The sum of the normalized diagonal readings alone need not equal the trace.

## Which results depend on transport?

The technical note proves full rank for all ten two-positive signings on this support. Conjugating the frequency shift by $H(a,b,c)=(a+c,b+c,c)$ while keeping the mask fixed preserves the three grades and changes the determinant to $-260096$. The quoted dyadic determinant requires the specified relative order and integer coordinates.

## Prior results and scope

[HadamardGravity.lean](../hadamard-gravity/lean/HadamardGravity.lean) defines `Lmap`, `v0` and `uc`. Its `lemma2_cycle` supplies the order and `lemma1_orthogonal` fixes the normalization. The new test recovers $q$ from the 64-address indicator before computing the determinant by integer elimination and by cyclotomic resultants.

The integer determinant belongs to $q$. The centred mask in unit coordinates is $\sqrt3\,q$. The signed measurement matrix is the transpose of the synthesis matrix. The four shifted intensity marks of Proof 35 are a separate experiment. This theorem assumes neither physical mixing nor equal station gains.

## Reproduce

Use Python 3 with SymPy and a LaTeX distribution with pdfLaTeX, Latin Modern and TikZ. Run from this directory.

```sh
python verify.py
python verify_referee.py
latexmk -pdf -interaction=nonstopmode -halt-on-error proof.tex
```

[Independent controls](verify_referee.py) use only the Python standard library, with direct address pullback and rational elimination. Compare their output with [the transcript](verification_referee.txt). Both scripts exit with a nonzero status on failure. The verifier uses exact arithmetic. The manuscript gives the general argument. No new Lean formalisation is claimed.
