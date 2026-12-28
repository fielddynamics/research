# Study 21 · One fixed interface, three comparisons

[Eight-page report](study.pdf) · [24 aperture incidences](apertures.csv) · [Model](comparisons.py) · [30 tests](test_comparisons.py) · [Test log](checks.txt) · [Results](results.txt) · [Report source](study.tex)

**Can the three comparisons of [Study 20](../pascal-selection/) arise without changing the preparation or minimizing a prescribed penalty?** A fixed interface can produce all three. In a proposed extension of the 36-site cell, the freely varied static equation then selects the signed volume up to an arbitrary amplitude, except at one coupling for each routing. This finding depends on a new boundary interaction. The existing collective drive alone cannot select the pattern.

## 1. What the present action leaves unresolved [T]

On the 24 inner words of the [TetB atlas](../../exploratory/i-ching/tetb-coordinates/), the directional read of [Proof 42](../../../proofs/proof-42-from-the-hadamard-record-to-the-collective-drive/) has rank three. Any action depending on the words solely through this read is insensitive to 21 independent directions. Giving the action all three single-slot drives still leaves 15 directions invisible. The signed volume and the six-sign reversal of Study 20 give identical zero drives.

The three prefix grades of [Proof 26](../../../proofs/recursive-field-closure-response/) place the entire 12-dimensional kernel of the first contact measurement in the finest grade. A rotation of the four corner labels also preserves that kernel. This rules out those operations alone as explanations for the three comparisons.

## 2. Geometry of the twelve contacts [T]

Extend word $ijk$ by its missing digit $\ell$. Its triangular footprint on the face opposite $\ell$ has barycentric centroid $(13,7,4,0)/24$ in that order. Register a [Proof 40 aperture](../../../proofs/hexagonal-aperture/) at each face and assign the nearest hexagon vertex. Using the repository's inverted TetB tips $w_i$ gives

$$X_{ijk}=(2w_i+w_j)/3=X_{ij\ell}.$$

Words 012 and 013 meet inside the chamber and then map to the same point on the outer edge 01. This holds for all twelve buried pairs. The two locations differ. The pairing is the same.

In the four-position word, [Proof 41's reflections](../../../proofs/triforce-transmission/) are $A=(23)$ and $B=(12)$. The exchange at the shared vertex is $C=(34)$. Write $R$ for the twelve sums over the two copies of each point. Since $U=BA$ sends $ijk$ to $kij$, observing the same $R$ after zero, one and two steps retains the pairs 12, 31 and 23. Even for the constant generator $h=\delta I-uA-dB$ with $ud\ne0$, the successive kernels of $R,Rh,Rh^2$ intersect in dimensions **12, 4, 1**. Their final line is the sign of the four-position permutation, $\chi_{ijk}=\varepsilon_{ijk\ell}$.

## 3. Free variation of the coupled system [D]

The new assumptions are separate amplitudes on the two faces at a common point, a positive pair susceptibility as in [Proof 49](../../../proofs/proof-49-hadamard-quadratures-and-face-vortices/), and reciprocal coupling to the [native cell](../paired-core/native_cell.py). With the second pair strength set to one, the proposed generator is

$$\mathcal H=\begin{pmatrix} -u(I+A)-(I+B)&gZ^*\\gZ&H_{36}\end{pmatrix}.$$

The local link sends each common point sum to both adjoining lateral tiles. The control uses the original [Study 18](../tetb-transfer/) assignment. For $u>0$ and real $g\ne0$, every solution of $\mathcal H(b,c)=0$ has $(b,c)=\alpha(\chi,0)$ except at the following resonances.

| Link | Extra static direction appears at | Equal pair strengths |
|---|---|---|
| Both adjacent tiles | $8g^2=3(u+1)$ | $g^2=3/4$ |
| Study 18 assignment | $2g^2=3(u+1)$ | $g^2=3$ |

At resonance a uniform inner input accompanied by a nonzero cell field gives a second independent solution. The report proves both formulas using a principal minor of order 59. Degree bounds make the 338 integer determinant evaluations a complete polynomial certificate. The signed mode is a stationary saddle. Its amplitude can vanish.

## 4. Survival and excitation [D, E]

With all sixteen TetA sites observed, the invisible dimension of the joint state falls from 44 to 28, 12, 4 and finally 1 as successive derivatives are included. This holds even at resonance. A separate passive sink on all TetA sites preserves only the initial projection onto $(\chi,0)$. At unit couplings the existing filtered ports leave **24** joint directions unseen.

A drive from the original cell or ordinary face-pair sums has zero overlap with the signed mode. If the two incidences must carry the same scalar, the mode is excluded altogether. A physical identification still needs a carrier of opposite face amplitudes and a mechanism that excites it. This study leaves the continuum action and gravitational normalization unchanged.

## Reproduction

Keep the other gravity studies in place. From this directory use Python 3.10 or later with NumPy, SciPy and SymPy. Tests 19 and 20 check both determinant identities. Test 29 checks a finite-time evolution numerically. The others use exact arithmetic. The report uses pdfLaTeX with TikZ and Latin Modern.

    python3 -B comparisons.py > results.txt
    python3 -B -m unittest -v > checks.txt 2>&1
    pdflatex -halt-on-error study.tex
    pdflatex -halt-on-error study.tex

The first command also generates the aperture table. Preserve leading zeros when importing its digit columns. Run the full [gravity suite](../verify_all.py) from the parent directory.
