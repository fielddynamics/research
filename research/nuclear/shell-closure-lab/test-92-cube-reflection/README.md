# Test 92 · Can the cube response distinguish reflected nuclear shells?

[Proof 32](../../../../proofs/shell-reflection-obstruction/) · [Cube model](../../../hadamard-null-cone-vortex-flywheel/closure-audit/electron-hadamard/CUBE_READ.md) · [Verifier](verify.py) · [Six cases](six.csv) · [All scores](scores.csv) · [Errors](errors.csv) · [Fits](fits.csv)

**Hypothesis.** Preserving all 21 invariant contrasts might give a new correction that distinguishes the three reflected pairs in Proof 32. Use the existing cube return at $t=3\pi/2$ and the exact three-neighbor procedure of Test 86. No nuclear data select the time. The conversion of a response into a bilinear binding term is an additional hypothesis. The fitted coefficient supplies the MeV scale.

**Finding.** The projected response distinguishes Ne–Ca and Mg–Ar in the original layout. It assigns exactly the same correction to Si-28 and S-32. This gives a sharp six-target bound in a larger model class. On held-out elements, the projected term raises mean absolute error from 0.311398 to 0.316211 MeV. Using the π first-visit order gives 0.311538 MeV. Keep the existing shell-sharing benchmark.

## 1 · A conditional extension of Proof 32

Let $b_i$ be the indicator of the first $4+i$ pair slots, $0\le i\le6$. Let $Y$ be the raw one-port cube transfer, $Q$ the average over the simultaneous three-cycle, and $P$ the constant projector. Use $K=Y^T(Q-P)Y$ and the cross term $b_i^TKb_j$. The four-corner difference at step $i$ reduces to

$$ (b_i-b_{i-1})^T K (b_i-b_{i-1})=K_{3+i,3+i}.$$

Every off-diagonal term cancels. This explains why full information recovery need not predict the binding difference.

**Lemma.** For any kernel invariant under simultaneous relabeling of the three nonzero symbols, the six diagonal values in the Test 86 layout have the form $(A,B,C,C,A,C)$. The addresses in order are 010, 011, 012, 013, 020, 021 in base four. The first and fifth are related by a symbol permutation, as are the third, fourth and sixth. These are precisely the three orbits among these six addresses. The conclusion also holds for any function of such diagonal responses. In particular swapping labels 2 and 3 exchanges Si and S. This symmetry holds at every time for the proposed port-zero filter because the gain depends only on the symbol pattern and $Q$ averages both orientations of the turn.

For a raw Walsh multiplier with no orbit projection, the diagonal of $Y^TY$ is constant. Every entry of every normalized Walsh row has squared modulus $1/64$. Thus changing the frequency weights alone cannot separate any pair with that raw bilinear energy.

**Fixed-coefficient theorem.** Retain $a=23.29$ MeV, allow every reflection-symmetric correction of Proof 32, and add a common linear coefficient on the projected cube response. Then the smallest possible maximum absolute error over the six targets is

$$\frac{4093484227}{3900000000}\ {\rm MeV}=1.049611340256\ldots\ {\rm MeV}.$$

**Lower bound.** For Si and S the observed mixed differences are 12.07082811 and 9.01611825 MeV. Their symmetry slope difference is $8/195$. The lemma forces all the other corrections in this class to agree. The triangle inequality gives

$$\max(|e_{\rm Si}|,|e_{\rm S}|)\ge \tfrac12|3.05470986-23.29(8/195)|.$$

The lower bound survives multiple such kernels, nonlinear combinations of their mixed differences, and changes of time. A general signed shell term is outside this class. The result does not revise the 0.558491 MeV optimum for Proof 32's separately defined signed model with a free symmetry coefficient.

**Sharpness.** For the four nonconstant frequency classes in the order used in the cube report, let $u$ be the vector of squared physical port gains. Directly summing Walsh signs gives

$$192(A,B,C)^T=
\begin{pmatrix}
31&22&6&2\\
31&6&22&2\\
15&14&22&10
\end{pmatrix}u.$$

The three reflected differences $v=(A-C,B-A,0)$ are approximately $(0.01009768,-0.00639527,0)$. With a coefficient of 50 MeV per unit response, subtract the symmetry and projected terms, then use each pair's residual midpoint as its common correction. The three absolute half-differences are 1.028142, 0.972192 and 1.049611 MeV. This attains the lower bound. The witness uses the six answers and never enters any forecast. The verifier uses rational Taylor enclosures for the gains and verifies the strict inequalities for the first two pairs.

**Section 6 check.** For the proof's signed model, $w=r\times t$ and $w\cdot v\simeq0.00020813046\ne0$. The projected term adds a linearly independent direction. With a free symmetry coefficient, a free signed coefficient and a free cube coefficient, the three pair differences can therefore be interpolated. The independent forecast comparison below is the relevant performance test.

## 2 · π first-visit control

Read the [archived 332-transition ledger](../../../hadamard-null-cone-vortex-flywheel/closure-audit/electron-hadamard/pi_ledger.csv) and order slots by first appearance. Retain all 64 addresses. With the earlier bit convention, positions 4 through 9 become 42, 53, 18, 11, 47, 23. In particular 18 and 11 are 102 and 023 in base four. Swap the first two digits, then cycle the nonzero symbols. This maps 102 to 023 while preserving the projected kernel. Si and S again have the same correction. The test concerns an ordering of a retained register. It makes no assumption about the elapsed time between visits.

## 3 · Same-fold forecast comparison

Use the original [Test 86 code](../test-86-three-neighbor/gate.py), corner choices, step-two training masks, exclusion of overlapping proton bands, fixed symmetry term, training-only Wigner fit and least absolute deviation fit. Estimate shell sharing and one additional coefficient jointly for each alternative. The verifier reproduces the archived shell and middle-grade forecasts row by row. This is retrospective reuse of AME2020. All variants still require three measured neighbors.

| Total binding MAE in MeV | 1,732 step-two | 1,410 step-two through A = 192 | 1,957 all shapes |
|---|---:|---:|---:|
| Shell sharing | 0.311398 | 0.343689 | 0.403327 |
| Plus flat invariant projector | 0.314137 | 0.345835 | 0.405728 |
| Plus raw cube | 0.316376 | 0.342364 | 0.407781 |
| Plus projected cube | 0.316211 | 0.347454 | 0.407530 |
| Plus projected cube, π first visits | 0.311538 | 0.343819 | 0.403463 |
| Plus Test 86 middle grade | 0.316011 | 0.346897 | 0.407085 |

The raw cube improves the through-192 subset by 0.001325 MeV and worsens both broader comparisons. The projected cube lowers the six-target MAE from 1.403691 to 1.368779 MeV. The flat projector does better there at 1.309096 MeV. Those six forecasts use different fitted bands, while the theorem asks for one common rule.

**Next requirement.** With the fixed symmetry term, a model targeting maximum error below 0.2 MeV must supply a Si-minus-S correction difference within 0.4 MeV of **2.09922268 MeV**. This is a necessary test of a proposed interaction before fitting the rest of the chart. A correction sensitive to the occupied background before differencing could escape the diagonal lemma. Changing only the weights on indistinguishable diagonals cannot.

## Reproduce

From this directory run **python3 -B verify.py** with NumPy, SciPy and SymPy. The script checks the 19 source masses, the six original observables, symbol permutations, rational bounds, and both Test 86 baseline forecasts. [Run output](results.txt)
