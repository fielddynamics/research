# Study 15 · What the 17 positions can control

[Illustrated report](study.pdf) · [30 tests](test_control.py) · [Test output](checks.txt) · [Exact results](results.txt) · [Switch recipes](controls.csv)

**[T] The Field Origin labels give a basis for the binary sign controls.** In [Proof 35](https://github.com/fielddynamics/research/blob/59cb1fe/proofs/hadamard-gravity/proof.tex), the Field Origin projector keeps 17 positions in Singer order. [Study 14](../sign-averaging/) found a binary code of dimension 17 by multiplying shifted copies of the four-direction reflection. Place one switch at each retained position. Every reachable pattern has a unique recipe using these switches.

The correspondence acts on the coordinate labels. Complex amplitudes and binary switch states have different scalars. The construction uses the marked line, the Singer cycle and permission to apply shifted reflections. It does not identify the source-center response space of Study 13 or alter Proof 35.

## Encoding and decoding

Use positions 0 through 20 modulo 21. Let $M=\{1,4,14,16\}$, $F=M^c$, and let $J$ insert 17 coordinates into $F$ with zeros on $M$. The amplitude projector is $E=JJ^T$. With $B$ the scan of Proof 35 and $C$ forward shift, define the binary map $T=B^T=\sum_{j\in M}C^j$. This local notation for $T$ differs from the transmission operator in Proof 35. Apply the mask $C^j U C^{-j}$ whenever switch $j$ is set. Multiplying signs adds their reversal bits modulo two.

| Operation on a switch vector $x$ | Independent binary outputs |
|---|---:|
| Encode $TJx$ | 17 |
| Read $J^T TJx$ | 16 |
| Read $J^T R TJx$ with $R e_j=e_{-j}$ | 17 |

The missing bit in the middle row is exactly switch 0. That switch reverses the four omitted signs. Any one of those signs resolves the ambiguity. The last row changes which signs are observed by omitting positions 5, 7, 17 and 20. Reordering the original observations without changing their membership would preserve the ambiguity. We make no assumption that reflection is a linear Walsh address permutation.

**Independent certificates.** In the report's binary parity matrix $H$, the columns at $M$ span dimension three and those at $-M$ span dimension four. Since $RTR=T^T$, the latter four columns also decide independence of the 17 generators at $F$. The reflected square minor has exact integer determinant 175. We independently compare all 131072 control words with the unrestricted breadth-first search from Study 14. The code implements both matrix inversion and a direct decoder using $T^4=T$. This identity follows by doubling exponents twice modulo 21 in characteristic two. The resulting period three on the code is distinct from both the Singer period and the number of Walsh digit sweeps.

## Why the count 13 appears

For the unit shift, $M$ and $M+1$ are disjoint. Exactly 13 retained switches advance to another retained switch. The [four exceptions](feedback.csv) can be implemented by combinations of retained controls. These substitutions transport the cycle to the 17-bit register without losing information. All 131072 words split into one fixed word, one orbit of length 3, one of length 7 and 6241 of length 21.

For amplitudes write $E_1=CEC^{-1}$ and $U_1=CUC^{-1}$. Then

$$
Q=EE_1=(U+U_1)/2,\qquad
(\operatorname{tr} I,\operatorname{tr} E,\operatorname{tr} Q)=(21,17,13).
$$

The overlap is also 13 at seven other strides. The remaining nonzero strides give 14. See [all 21 strides](steps.csv). Repeated physical projections discard directions, unlike the lossless substitutions in the binary control register. The unit-step hard mask reaches zero after ten steps.

**[D] Distinguishing two source laws.** Comparing the dimensions gives $17/13$ and an inverse survival fraction for uniform surviving weight. Under Proof 35's linear source, the transparent-reference responses satisfy $F_U(e)=(1-e^2)^4 F_Q(e)$. Both have slope 13. The second derivatives are 148 for the signed mask and 156 for the two-projector mask. This is a distinction under the same source calibration and without extra quadratic terms. It leaves the choice of physical mechanism and the normalization of gravity open.

## Controls on the interpretation

- [Anchors](anchors.csv) rebase the five possible marked points on one line. Two choices preserve multiplication by four on the rebased set. Those choices generate the same 17-dimensional code. The other three give dimension 20. Generating all lines by direct field incidence confirms 42 and 63 flags respectively among 105.
- The 17 retained positions are sufficient without being a unique choice. Among 5985 possible four-position omissions, 2268 give independent retained generators and 2268 allow full decoding. The two sets differ.
- The [24-setting schedule](controls.csv) uses only the 17 retained controls. Start each row from the same input and apply the listed shifts. Sign columns use Singer order. Within Study 14's fixed Paley tagging, exhaustive search over the $6^7$ column assignments reduces the retained-control peak from 11 to 9 and the total from 164 to 144. The unrestricted 21-control schedule needed 110. This counts shifted reflections, excluding reset and routing costs.
- The address-level replay uses the original 64-dimensional reflection. A separate propagation check uses Study 13's Fourier blocks to generate detector observations and the real graph to invert the powers. Both neighbors recover the synthetic product ratio $5/9$.

## Reproduction

Keep the gravity studies together. From this directory with Python 3.10+, NumPy, SymPy and SciPy, run

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python3 -B control.py >results.txt
    python3 -B -m unittest -v >checks.txt 2>&1
    pdflatex study.tex
    pdflatex study.tex

The PDF build uses Latin Modern and TikZ. The Python script regenerates the four CSV files. From the parent directory, run `python3 -B verify_all.py` to check all 15 studies.
