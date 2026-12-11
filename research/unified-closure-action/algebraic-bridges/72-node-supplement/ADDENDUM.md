---
title: "GFD 72-node supplement"
subtitle: "Verification scope and an exact length-64 CSS construction"
date: "11 December 2026"
geometry: "a4paper,margin=24mm"
colorlinks: true
---

# Verification scope

The supplied bridge suite runs successfully and reports **101 numerical checks for B1–B8**. It contains no checks for B9–B29. The supplied DAG auditor, B1–B8 specification, and GFD-TN-001 PDF are byte-identical to their files in the earlier release. The attached DAG auditor also passes against the earlier 51-node manifest.

The schema 2.0 edge manifest was unavailable in the attachments and accessible default branch. The 72-node graph's acyclicity and status provenance therefore remain unverified. The tier headings in the new summary sum to 59. Counting the 29 bridge rows at their stated tiers alongside the earlier manifest's 43 non-bridge nodes gives 72, conditional on those 43 nodes keeping their tiers.

| Tier | Summary heading | 29 catalog entries plus earlier non-bridge nodes |
| --- | ---: | ---: |
| 0 | 5 | 5 |
| 1 | 4 | 4 |
| 2 | 8 | 8 |
| 3 | 8 | 11 |
| 4 | 10 | 14 |
| 5 | 12 | 16 |
| 6 | 12 | 14 |
| **Total** | **59** | **72** |

This conditional count reconciles the headline total. It leaves the 72-node edge list and ancestry checks open. The imported Python bridge checks use assertions and require standard Python execution with assertions enabled. The attachment audit records the file hashes and the per-bridge check counts in the companion JSON.

# B28 extension on the 64 addresses

Let \(V=\mathbb F_2^6\simeq\mathbb F_4^3\), and let \(C=\mathrm{RM}(2,6)\) be the evaluations on all 64 points of multilinear binary polynomials of degree at most two. It has dimension \(1+6+15=22\). Write the coefficient of \(x_i x_j\) in \(q\in C\) as \(q_{ij}\), with indices \(0,\ldots,5\). Define the hyperplane

$$
C'=\{q\in C:q_{01}+q_{23}+q_{45}=0\}.
$$

Use \(C'\) for the \(X\) checks and \(C\) for the \(Z\) checks. These are explicit commuting CSS generators. For any pair of generators their product as evaluation polynomials has degree at most four. Every monomial of degree below six sums to zero modulo two across \(V\), giving orthogonality. The ranks are 21 and 22, so the code encodes \(64-21-22=21\) logical qubits. For comparison, using \(C\) on both sides gives the standard \([[64,20,8]]\) Reed–Muller CSS code.

## Exact distance

The classical dual \(C^\perp=\mathrm{RM}(3,6)\) has distance 8. A word \(u\in (C')^\perp\) either lies in \(C^\perp\), or its pairing with \(q\in C\) is exactly \(q_{01}+q_{23}+q_{45}\). In the latter case, let \(M\) be the \(6\times w\) binary matrix whose columns are the support points of \(u\). Orthogonality to the constant and linear polynomials gives even \(w\) and \(M\mathbf 1=0\). Its quadratic moments give

$$
MM^\mathsf T=J\oplus J\oplus J,\qquad
J=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

The right side has rank six. Thus \(M\) has rank six, and its column relation gives \(w\geq7\). Even parity gives \(w\geq8\). This proves the distance lower bound in both CSS sectors. The cubic monomial \(x_0x_1x_2\) has weight eight, is orthogonal to \(C\), and belongs to neither check space. It saturates the bound.

$$
\boxed{[[64,21,8]]}
$$

## Symmetry and independent checks

Multiplication by \(\omega\) on each \(\mathbb F_4\) coordinate acts on the corresponding binary pair as \((a,b)\mapsto(b,a+b)\). It preserves \(J\) and hence the quadratic-moment functional defining \(C'\). The resulting permutation of the 64 addresses has one fixed point and 21 three-element orbits. It preserves both check spaces. The construction uses the catalog's address symmetry and 21/22 CSS check balance. The generator matrices of the catalog's separate \([[64,21,3]]\) orbit code are needed to compare the two codes.

The companion Python program independently verifies the check ranks, commutation and permutation symmetry. For each error sector of both codes, it enumerates all 43,745 words of weight at most three and finds distinct syndromes. A word of weight at most six would be a difference of two such words. The all-ones check excludes the odd weights, including seven. A weight-eight logical word supplies the upper bound. The program also gives a conjugate logical pair for the additional qubit, with \(X\) weight 16 and \(Z\) weight eight.

A gate caveat follows directly from the same evaluations. In the standard \([[64,20,8]]\) code, \(x_0x_1+x_2x_3+x_4x_5\) is an \(X\)-stabilizer word of weight 28. Bare bitwise \(T\) gives it phase \(-1\) while giving the zero word phase \(+1\). The uniform stabilizer-coset state therefore leaves the codespace under that operation. Any transversal-gate claim needs a specified gate and check spaces.

# Additional equation-level corrections

- **B23.** With the earlier forward scale \(a_0=16Gm_e/r_e^2\) and the stated \(G\) that includes \(1+\alpha/(2\pi)\), substitution gives
  \[
  r_q=r_e\left(\frac{m_e}{m}\right)^{2/3}
  \left[\frac{13\,\alpha^{-22}}{272\left(1+\alpha/(2\pi)\right)}\right]^{1/3}.
  \]
  The displayed catalog expression follows when that correction is dropped. The missing scale factor is approximately \(0.99961316\).
- **B24.** For the specified function \(F\) and \(y=x^2\), the trace combination expands as \(yF'(y)-2F(y)=-x^3/3+x^5/5+O(x^6)\). This confirms the quartic coefficient is zero at the algebraic level.
- **B29.** The displayed differential equation has the exact dimensionless kink \(\sigma=\tanh\theta\). The associated static linearization is \(-d^2/d\theta^2+4-6\,\mathrm{sech}^2\theta\). The translation mode \(\mathrm{sech}^2\theta\) has eigenvalue zero and the shape mode \(\mathrm{sech}\theta\,\tanh\theta\) has eigenvalue three. Interpretation as dynamical frequencies requires a time-kinetic term.

The gravitational conclusions in GFD-TN-001 retain their static spherical assumptions. The CSS result is an exact algebraic construction on the address space.

# Reproduction

Run the companion \texttt{verify\_walsh\_css.py} using standard Python 3.10 or later. It uses only the standard library and reports its evidence as JSON. The technical-note PDF, earlier release snapshot, and supplied 72-node summary are the sources for this addendum.
