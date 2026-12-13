# Proof 31 · An exact Hadamard return on the stellated octahedron

[Five-page proof](GFD-Proof-31.pdf) · [LaTeX](proof.tex) · [Python verification](verify_return.py) · [Check log](verification.txt)

**Question.** [Proof 4](../hadamard-cube-frame/) finds a Hadamard matrix in the corners of the cube. [Proof 16](../vortices-of-the-stellated-octahedron/) finds circulating waves on a graph built from the same corners. Can one fixed set of couplings make the graph carry out the transform for every input?

**Yes, for an explicitly constructed Hamiltonian.** Start with one unit of amplitude at the first corner. At time $\pi$ in model units, the four amplitudes in that chamber are $(-1,1,1,1)/2$. The core and opposite chamber receive zero final amplitude. The same rule works for all superpositions and for both chambers at once.

**Follow-up.** [Test 84](../../research/nuclear/shell-closure-lab/test-84-antipodal-clock/) shows why identical chambers work when restricted to opposite copies of one input. It derives the clock and the weighted coupling ratios under explicit assumptions, then tests the limits of using the return for binding energies.

## The local result

Let $P$ average the four coordinates, $R=2P-I$ and $J=\operatorname{diag}(-1,1,1,1)$. For the 15 sites in origin, octahedron, TetA and TetB order, the exact propagator is

$$e^{-i\pi H}=1\oplus X_{\rm antipodal}\oplus R\oplus R,\qquad -JRJ=H_4/2.$$

The four scalar modes and two even core modes return with phase $+1$. The nine vector modes, including both senses of circulation, return with phase $-1$. This fixes every matrix entry. No initial vortex preparation is required. A full eight-point Walsh transform would also have to mix the chambers.

The proof solves for the center links by prescribing four even eigenvalues. It also shows **why equal chambers fail** on this graph. With identical corner energies, center links and incidence strengths, a mean and a difference share one energy. The required return would give them opposite signs. That is impossible for any elapsed time.

## What connects to the graded operator

[Proof 23](../recursive-triforce-closure/) and [Proof 26](../recursive-field-closure-response/) supply the recursive space. Hold the finest differences, apply the corner return to each group of four middle-level means and restore the differences. With unequal weights, align each normalized mean direction before the read and undo that alignment afterwards. This wiring is an additional assumption.

On the rotation-invariant contrasts of ranks $1,4,16$, the result is

$$U=I-2D_2=M_{-1}(t)M_{+1}(t)^{-1}.$$

This is the **relative sign** between the two graded matrices in [Proof 12](../g-null-rotation/). The identity, the arithmetic mean of the endpoints and the return have traces $21,17,13$. The construction leaves the underlying shear parameter free. The trace alone does not identify the four-dimensional subspace.

The bound radial model in [Test 83](../../research/nuclear/shell-closure-lab/test-83-unified-response/) independently gives $U=I-(7I-T)(T-I)/4$ for its measured linear operator $T$. This equality assumes nested radial links with radii $1,2,4,8$ and no lateral transfer. It extends [Test 81](../../research/nuclear/shell-closure-lab/test-81-graded-pair-response/) and [Test 82](../../research/nuclear/shell-closure-lab/test-82-native-grade-echo/) by supplying a fixed local propagator on the 15-site graph. The larger Triforce graph requires its own analysis.

**Physical scope.** The graph permits this read. Its symmetry alone does not select the required frequencies or the wiring. No value of Newton's constant, nuclear energy scale or binding gap follows. A physical test would fix the link ratios independently, then check the predicted spectrum and return time.

## Reproduce

From this directory, with Python 3, SymPy, NumPy and SciPy installed, run

~~~sh
python -B verify_return.py
pdflatex -jobname=GFD-Proof-31 proof.tex
pdflatex -jobname=GFD-Proof-31 proof.tex
~~~

The script has 49 checks. It combines exact identities and interval bounds with a numerical matrix exponential and a perturbation control. The written proof is the argument for exact equality. There is no Lean formalization in this package.
