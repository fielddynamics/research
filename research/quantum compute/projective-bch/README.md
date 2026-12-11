---
title: "GFD projective addresses and quantum BCH codes"
subtitle: "Prior art, exact check-space equivalence, and an oscillator decoding benchmark"
date: "11 December 2026"
geometry: "a4paper,margin=23mm"
colorlinks: true
---

[Technical note (PDF)](GFD-quantum-code-context.pdf) · [Exact algebra results](algebra-results.json) · [Oscillator pilot results](oscillator-results.json) · [Initial CSS construction](initial-css-audit/verify_walsh_css.py)

# Findings

The GFD 64-address construction gives a concrete geometric presentation of a **known quantum BCH family**. The earlier \([[64,21,8]]\) construction is a fixed subcode of a \([[64,26,8]]\) CSS code. I matched the latter's 19 binary check generators in each sector to the dual of the extended primitive binary BCH \([64,45,8]\) code. The exact equivalence is at the level of check spaces in an explicit address basis.

The GFD contribution here is a link between its 21 projective address orbits, the ranks of error syndromes, and a logical Clifford action. This gives the repository's oscillator solver a test problem with a proven answer for every target. In the pilot, the repository's default oscillator found no feasible output in 30 cases. The exact geometric oracle solved all 512 targets.

# Published context

| Length and logical qubits | GFD construction in this audit | Grassl table construction |
| --- | --- | --- |
| \(64,21\) | Distance 8, fixed BCH subcode | Distance 11 |
| \(64,26\) | Distance 8, extended BCH CSS parent | Distance 10 |
| \(64,30\) | Outside this audit's family | Distance 8 |

Grassl's entries give constructed lower bounds for additive quantum codes. The codes in that table can have different symmetries, check structures, and gate properties. The 21- and 26-logical-qubit constructions examined here therefore have value as explicit structured examples. Their parameters fall below existing general constructions. The exact 21-qubit fixed subcode has been specified in this audit. I found no published generator match for that fixed subcode in the sources checked. [Grassl \(64,21\)](https://www.codetables.de/QECC.php?q=4&n=64&k=21) · [Grassl \(64,26\)](https://www.codetables.de/QECC.php?q=4&n=64&k=26) · [Grassl \(64,30\)](https://www.codetables.de/QECC.php?q=4&n=64&k=30)

CSS constructions from classical BCH and Reed–Muller codes are established. Taking \(\mathrm{RM}(2,6)\) on both check sides yields the standard \([[64,20,8]]\) CSS comparison. Steane's enlargement theorem concerns a broader stabilizer construction. The calculation below instead changes the CSS check spaces explicitly and proves the optimal number of logical qubits within that particular relaxation of \(\mathrm{RM}(2,6)\). [Steane, Quantum Reed–Muller Codes](https://arxiv.org/abs/quant-ph/9608026) · [Steane, Enlargement of Calderbank–Shor–Steane Quantum Codes](https://arxiv.org/abs/quant-ph/9802061) · [Grassl and Beth, Quantum BCH Codes](https://arxiv.org/abs/quant-ph/9910060) · [Error Correction Zoo, Quantum Reed–Muller code](https://errorcorrectionzoo.org/c/quantum_reed_muller)

# The bridge from Proof 26 to quantum-code checks

At repository commit \texttt{f5f13ce}, Proof 26 uses the addresses \(V=\mathbb F_4^3\). Multiplication by \(\omega\) fixes zero and partitions the other 63 addresses into the 21 points of \(\mathrm{PG}(2,4)\). Proof 26 obtains 21 real Walsh contrasts on the Fourier side. The construction here uses the corresponding projective lines through zero on the address side, with binary moments as its observables. [Proof 26, §§3–4](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/proofs/recursive-field-closure-response/PROOF_26.md#3-fixed-address-geometry-and-reversible-read)

Represent a binary error by a subset of the 64 addresses. For an even error with zero first moment, define the second moment

$$
B=\sum_{p\text{ in the error}}pp^{\mathsf T}.
$$

The diagonal vanishes because the first moment vanishes. \(B\) is a binary alternating matrix. A projective point \([v]\) supplies the block \(P_v=\{0,v,\omega v,\omega^2v\}\). Writing \(w=\omega v\) gives

$$
 B(P_v)=v w^{\mathsf T}+w v^{\mathsf T}.
$$

This matrix has rank two. Every rank-two invariant alternating moment arises this way. Indeed, its image is a two-dimensional binary subspace invariant under \(\omega\), hence a one-dimensional \(\mathbb F_4\) subspace. A rank-two alternating moment on that image is unique over \(\mathbb F_2\).

The invariant moments form a nine-dimensional binary space, with 512 elements. In the block basis of the order-three action, each diagonal \(2\times2\) block has one parameter and each off-diagonal block has two. Rank gives a complete decoding benchmark on this invariant slice.

| Binary rank | Invariant moments | Fewest selected projective points | Minimum unrestricted weight | Minimum orbit-invariant weight |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 0 | 0 | 0 |
| 2 | 21 | 1 | 4 | 4 |
| 4 | 210 | 2 | 6 | 6 |
| 6 | 280 | 3 | 8 | 10 |

The Python verifier enumerates all invariant forms and every sum of up to three of the 21 plane moments. A rank-\(2r\) form requires at least \(r\) rank-two contributions, and the enumeration attains that bound for all 512 forms. A symmetric error consists of complete three-element orbits, with the origin included when required for even weight. This gives minimum symmetric weight \(3r+(r\bmod 2)\). For unrestricted even, zero-first-moment errors the lower bound is \(2r+2\) for nonzero \(B\): the support-column matrix \(M\) satisfies \(B=MM^{\mathsf T}\) and \(M\mathbf1=0\). The bound is attained by transforming the support \(\{0,e_1,\ldots,e_{2r},\sum_i e_i\}\). Its moment is full rank on its \(2r\)-dimensional span and all alternating forms of that rank are congruent.

This explains a practical limit. Enforcing the order-three symmetry on a decoder can raise the required weight from eight to ten. The orbit benchmark is therefore a complete model of the invariant moment slice. General Pauli decoding still needs the full site-resolved syndrome.

# The 26-qubit parent and its optimality within the check family

Set \(E=\mathbb F_{64}\), viewed as \(\mathbb F_8[\omega]\), with conjugation \(v\mapsto v^8\) over \(\mathbb F_8\). For \(a\in\mathbb F_8\), take the form

$$
B_a(v,w)=\operatorname{Tr}_{E/\mathbb F_2}(a\,v\,w^8).
$$

It is alternating because its diagonal argument is in \(\mathbb F_8\), whose elements have zero relative trace to \(\mathbb F_2\) through \(E\). For \(a\ne0\), nondegeneracy follows from the field trace pairing and bijectivity of \(w\mapsto w^8\). It is invariant under simultaneous multiplication by \(\omega\), since \(\omega\omega^8=1\). In the trace-self-dual \(\mathbb F_8\) basis used by the verifier, the form matrices act as invariant moments on the interleaved binary address coordinates. Their three-dimensional span contains the earlier full-rank moment with pairings \(01,23,45\).

Start with the 22-dimensional \(\mathrm{RM}(2,6)\) evaluation space. Keep the constant and six linear checks, and retain the quadratics annihilating every \(B_a\). This gives 19 checks in each sector. Any new nonzero dual coset has a full-rank moment and therefore weight at least eight. The cubic monomial \(x_0x_1x_2\) gives an exact weight-eight logical witness. Thus the code has parameters \([[64,26,8]]\). Adding two of the removed \(X\) checks and all three removed \(Z\) checks recovers the earlier \([[64,21,8]]\) code.

The 26 is maximal within CSS codes obtained by restricting the two \(\mathrm{RM}(2,6)\) check spaces while retaining all affine checks and distance eight. In each sector all nonzero released moments must have rank six. Lower-rank moments give weight-four or weight-six logical words, below the minimum weight 16 of the opposite check space. The binary Pfaffian of a \(6\times6\) alternating matrix is cubic. On an \(s\)-dimensional subspace with every nonzero moment full rank, its restriction equals the Boolean OR of the \(s\) coordinates. That function has algebraic degree \(s\), hence \(s\leq3\) in either sector. The two rank-19 check spaces reach this bound.

## Exact BCH identification

Over the same 64 field-labelled coordinates, I formed the rows for even parity and

$$
\sum_p e_p p=0,\qquad
\sum_p e_p p^3=0,\qquad
\sum_p e_p p^5=0 .
$$

On the 63 nonzero positions, binary cyclotomic closure gives the six consecutive roots of the primitive narrow-sense BCH code of designed distance seven. The parity coordinate extends it to length 64. Gaussian elimination over \(\mathbb F_2\) gives exactly the same 19-dimensional check space as the geometric construction. The verifier also finds 43,745 distinct syndromes for weights zero through three and gives an explicit weight-eight logical operator. The one-to-one match establishes BCH equivalence for this parent, independently of a parameter-table match.

## The three-cycle acts on logical qubits

In the parent code the physical permutation \(\omega\) acts on the 26 binary logical \(X\) coordinates as eight fixed coordinates and nine two-dimensional order-three blocks. The logical \(Z\) action is the dual. In a suitable logical CSS basis each two-dimensional block is \((a,b)\mapsto(b,a+b)\), realizable by two logical CNOTs. The earlier 21-qubit subcode has three fixed coordinates and the same nine blocks. Thus the five added checks remove five fixed logical coordinates and preserve all nine nontrivial order-three blocks.

This is an exact statement about a permutation of physical qubit labels. It specifies which logical action a physical realization would have to reproduce. The repository's t-bit operations act via continuous constitutive laws and include nonlinear correlators. Establishing a hardware connection requires demonstrating the address permutation, syndrome measurement, and preservation of the encoded state. [t-bit network algebra, §5](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/research/quantum%20compute/t-bit%20algebra/tbit_network_algebra.md#5-the-soft-cnot-as-correlator)

# Test of the Quantum Compute oscillator

The repository's Quantum Compute folder implements a classical phase-oscillator Ising sampler in software. The published examples include graph problems, software spin-glass benchmarks, and t-bit gate analogues. I used the pinned oscillator source as supplied, with its default 8,000-step schedule and 20 reads per test instance. [Quantum Compute README](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/research/quantum%20compute/README.md) · [Oscillator source](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/research/quantum%20compute/oscillator%20ising%20machine/oscillator_ising.py)

I encoded the 21 orbit choices and nine independent binary moment constraints as a QUBO. For each row, a nonnegative binary-encoded integer slack \(s_j\) enforces \(\sum_L A_{jL}y_L-b_j-2s_j=0\). The objective is \(\sum_L y_L\) plus four times the sum of squared constraint residuals. This penalty is sufficient because a feasible optimum uses at most three lines. The resulting instances have 51 binary variables and 570 couplers.

- **Exact benchmark.** All 512 oracle assignments achieve their proven QUBO minima. The optimum for a rank-\(2r\) target uses \(r\) projective points.
- **Oscillator pilot.** Across ten seeded targets per nonzero rank and 20 reads each, the oscillator produced no feasible projected syndrome across 600 reads and no QUBO ground state. No parameter tuning was performed. These numbers characterize this dense parity encoding and schedule.
- **Implication.** The projective read can serve as a classical decoder or as an exact reference for testing a parity-aware oscillator implementation. The current default oscillator and QUBO combination fails that reference check.

# Reproduction

Run the algebraic verifier with standard Python. For the optional pilot use NumPy 2.3.5, SciPy 1.17.0, and dimod 0.12.21. The benchmark uses the sibling oscillator source, Git blob \texttt{24b1bc0} at the pinned commit. The JSON files include the exact check rows, ranks, logical action, and per-instance oscillator outcomes.

    python -B verify_projective_bch.py
    python -B benchmark_oscillator.py
