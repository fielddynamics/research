# Study 20 · Does the dual tetrad select the Pascal pattern?

[Seven-page illustrated report](study.pdf) · [All 64 words](words.csv) · [Exact calculations](selection.py) · [30 tests](test_selection.py) · [Check log](checks.txt) · [Results](results.txt) · [Report source](study.tex)

**The oriented volume of the tetrad satisfies both conditions automatically. The present equations leave the choice of that response open.** This distinction matters because a nonzero stationary response in the repository's static model fails both conditions when read through the [Study 18 contact map](../tetb-transfer/).

The two conditions concern a signal $b$ on the 24 innermost cells of the [TetB atlas](../../exploratory/i-ching/tetb-coordinates/). After the normalized Walsh read $W$, does it stay on those cells, so $QWb=0$ for the projection $Q$ onto the other 40? Before the read, does it cancel on every lateral contact, so $(Lb)_{ij}=\sum_k b_{ijk}=0$ for $i\ne j$? We ask whether the action gives these properties without adding either as a constraint.

## 1. From the triangle to a signed volume [T]

The sixth binomial row counts the [64 hexagrams](../../exploratory/i-ching/) by the number of solid lines. For the tetrahedral version, pair corresponding lines of the two trigrams bottom first. The paired digits $i,j,k$ assign weights $4,2,1$ to four corners. These are exactly the terms with odd coefficients in the degree-seven expansion of $(x_0+x_1+x_2+x_3)^7$. The coefficient $7!/(4!2!1!)=105$ picks out the 24 words with three distinct digits.

What supplies the sign? Take the four tip vectors $v_i$ of TetA from [Proof 6](../../../proofs/gram-matrix-tetrad-equation/). On distinct words append the missing symbol $\ell$ and use $\varepsilon_{0123}=1$. Then

$$\det(v_i,v_j,v_k)=4\chi_{ijk},\qquad \chi_{ijk}=\varepsilon_{ijk\ell}.$$

The determinant vanishes on repeats. Its signs agree with the two [Study 16 masks](../hexagram-controls/), and reversing the tips reverses its sign. Since $\sum_k v_k=0$, the last slot sums to zero. Applying the same Walsh matrix to each slot preserves alternation, so repeated outputs vanish too. The mixed derivative of the oriented density with respect to three independent spatial columns gives exactly this determinant times the lapse.

There is also a converse. For any trilinear form evaluated on the tips, every slot sums to zero. If all 40 repeated entries vanish **before any projection**, the two remaining completions in each slot must be opposites. The swaps with the missing symbol generate all permutations, leaving only $c\chi$. The map from trilinear forms to the full register has rank 27 and its restriction to repeated words has rank 26.

For unrestricted inner inputs, let $A$ be the orthogonal projector onto tensors alternating in the three slots. Page 4 derives

$$\|QWb\|^2=\tfrac34\|(I-A)b\|^2.$$

This leaves four independent amplitudes, one per missing symbol. Direct cancellation equates all four. Under Study 18's physical frame parity, every nonzero input of definite parity sends at least $(3-\sqrt3)/8$ of its squared norm outside the shell.

## 2. Testing the stationary equations [D]

The [time-leg action](../../../proofs/sst-covariant-time-leg/) and the [two-potential reduction](../../../proofs/bimetric-two-potential-energy/) do not vary 24 independent amplitudes. A mixed derivative of one factor in the density need not equal the field response. Page 3 distinguishes the two independent gradients in Proof 9 from the auxiliary vector $q$ in the separate [read–settle–register proposal](../../read-settle-register-bridge/READ_SETTLE_REGISTER_BRIDGE.md).

In units $a_0=c=1$, an affine vacuum field with gradient $e_1$ has stationary auxiliary response $q=e_1/2$ with positive auxiliary Hessian. Pulling the registered components $T^0{}_{0j}=-q_j$ back through Study 18 gives

$$\|b\|^2=\|q\|^2,\qquad \|Lb\|^2=2\|q\|^2,\qquad
\|QWb\|^2=\frac{9\|q\|^2+|\sum_j q_j|^2}{16}.$$

Every nonzero response in this family fails both tests. The example sends **5/8** of the squared norm outside the shell. A different prescription, keeping only 24 entries of the eliminated energy's third derivative, also fails both tests. These results depend on the chosen field-to-word maps.

## 3. What the native cell can distinguish [D]

Reverse the six signs of $\chi$ on words beginning with zero to obtain $\eta$. The fixed direct and Walsh preparations give identical 36-site states for both inputs. The joint map has rank 18. No subsequent deterministic chamber evolution can resolve the difference from those states alone.

| Squared norm | Signed volume $\chi$ | Six signs reversed $\eta$ |
|---|---:|---:|
| Input | 24 | 24 |
| Direct lateral load | 0 | 0 |
| Lateral load after Walsh | 24 | 24 |
| Outside the inner shell after Walsh | 0 | 12 |

The separation becomes measurable using the unchanged [native cell](../native-transfer/). In three separate trials, retain slots 12, 23 and 31 in turn. Measure half the initial second derivative of TetA occupation for each direct preparation. Each reading is $\|P_A H L_{ij} b\|^2$, where $P_A$ selects sites 1–16 and $H$ is the Stage IX Hamiltonian. The dimensions invisible to the accumulated measurements fall from **12 to 4 to 1**. The last direction is $\chi$. For equal weights the smallest positive eigenvalue is 1. In contrast, the sum of the three signed Hamiltonian expectations has its minimum on the uniform input.

## 4. What remains open [E]

The three preparations provide a diagnostic. The model would still have to explain why the field compares the three settings and minimizes their combined reading at fixed nonzero norm. A second sufficient mechanism would be a unique covariant linear response to an exchange-odd drive under the full four-label symmetry. The [sign representation](../../../proofs/torsion-regular-representation/) then fixes the direction, leaving the strength undetermined. The physical source and its nonzero coupling remain to be derived.

## Reproduction

Keep the sibling gravity studies in place. Run from this directory with Python 3.10 or later, NumPy, SciPy and SymPy. The report uses pdfLaTeX, TikZ and Latin Modern.

    python3 -B selection.py > results.txt
    python3 -B -m unittest -v > checks.txt 2>&1
    pdflatex -halt-on-error study.tex
    pdflatex -halt-on-error study.tex

The first command also writes the word table. Preserve the leading zeros in the word column when importing it into a spreadsheet. Run the [gravity suite](../verify_all.py) from the parent directory.
