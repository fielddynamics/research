# Study 18 · What crosses from TetB to TetA?

[Five-page illustrated report](study.pdf) · [All 12 contacts](contacts.csv) · [120 trials](responses.csv) · [Model](transfer.py) · [30 checks](test_transfer.py) · [Check log](checks.txt) · [Selected results](results.txt)

**The same signal can be fully present on TetA's lateral tiles and absent at every filtered port.** In the unchanged Stage IX model a signed difference between two six-cell TetB inputs moves to TetA with squared-norm fraction $\sin^2 t$. Both preparations produce identical filtered time histories. A separate pair of three-cell loads produces different port histories but identical scalar Field Origin histories.

The result depends on how the 64 addresses prepare the 36-site cell. We specify this choice below and also establish a symmetry restriction that applies to other linear preparations. This study leaves Proofs 26 and 35 unchanged.

## 1. A map between all 24 inner cells and all 24 formal torsion coordinates [T]

The [TetB atlas](../../exploratory/i-ching/tetb-coordinates/) places the 24 words with distinct digits on the inner shell of a depth-three Tetrix. Rebuilding cell vertices gives 126 junctions, 12 of them interior. For each buried contact write the two words as $ijk,ij\ell$ with $k<\ell$. The four letters are a permutation of 0, 1, 2, 3. Use the [torsion proof's seed](../../../proofs/torsion-regular-representation/) in the unit wedge basis. For amplitudes $b$ assign

$$T^i{}_{ij}=(b_{ijk}+b_{ij\ell})/\sqrt{2},\qquad
T^i{}_{k\ell}=(b_{ijk}-b_{ij\ell})/\sqrt{2}.$$

These equations are twelve orthogonal Hadamard blocks. The map commutes with simultaneous leg relabelling for all 24 permutations. Directly antisymmetrizing the lower two address digits spans only 12 coordinates. This construction uses the specified seed and Euclidean coefficient weights. It does not attach a spacetime connection or units to the cells.

## 2. Parity and Walsh give different tests [T]

For time label 0 let $\sigma=(1,-1,-1,-1)$. Frame parity, applied to all three tensor indices and pulled back to the addresses, swaps each contact with sign $\sigma_j$. This differs from both a plain contact swap and a permutation of the four labels. Changing the time label moves the positive sign with it. These are conclusions about the specified frame and map.

On the inner shell, compression of the normalized three-sweep symplectic Walsh read has eigenvalues $+1,-1,+1/2,-1/2$ with multiplicities $1,3,15,5$. Twenty independent input directions have components outside the shell after a read. The formal tensor space antisymmetric in the last two slots is instead closed under identical sweeps on all slots. Its trace is zero versus three for the inner compression. The two 24-dimensional realizations agree on leg relabelling but not on the full Walsh operator.

## 3. Eight inner triples and the fourth sum [T]

The XOR turn cycles the nonzero digits. The 24 inner words yield eight invariant orbit amplitudes. Contact, trigram exchange and pulled-back frame parity each split them into four positive and four negative directions. Keeping 13 outer contrasts separately gives the same trace $17+4s$ under each prescription. The pairwise intersections of their positive spaces, counting those outer contrasts, have dimensions 16, 14 and 15 as detailed in the report.

Use orbit order 120, 130, 123, 132 for the disputed four entries and put zero on the others. Each listed value applies to every address of that triple.

| Probe | Values | Contact | Exchange | Frame parity |
|---|---|---|---|---|
| X | + + − − | odd | even | even |
| Y | + − + − | even | odd | odd |

These are the discriminating inputs proposed in [section 5 of the atlas](../../exploratory/i-ching/tetb-coordinates/#5-two-rank-17-constructions-disagree). The remaining two orbit pairs agree under contact and exchange.

## 4. What the native cell can read [D]

We import [Study 08's cell](../paired-core/native_cell.py) unmodified. The Hamiltonian $H$ includes all eight central triangles and the four Field Origin coordinates. Face ownership follows the original mesh, with TetA at sites 1–16 and TetB at 17–32. The [active port convention](../../hadamard-null-cone-vortex-flywheel/NATIVE_WALSH_READ.md) uses rows 0–3 of the filter, including a base on the opposite face family.

**Chosen interface.** Prepare the twelve TetB lateral sites with $(Lb)_{ij}=\sum_k b_{ijk}$ for $i\ne j$, using the cell's apex and omitted-neighbour labels. Set all other amplitudes to zero. Compare a direct preparation $Lb$ with $LWb$ after one complete normalized Walsh read. The load is linear, omits equal indices and can change the norm. The two presentations use a common amplitude gain. The [Proof 26 source notes](../../../proofs/recursive-field-closure-response/sources/TETB_PACKING_WALSH_READ.md) supply prefix sums and the Walsh register. They leave the loading law open.

The filtered moments $CH^rLb$ are $i^r$ times derivatives at time zero. The first two orders from the direct presentation resolve three sums. Adding the Walsh presentation resolves exactly the fourth exchange sum. Page 4 gives an invertible four-by-four certificate. Tests 25–28 verify the result for all six ways to choose an ordered pair of address digits. This calculation concerns the inner eight orbit inputs alone.

**Why the odd part stays hidden.** On the XOR-invariant register the exchange-odd space transforms by the sign of the permutation of the nonzero labels. Each active port is fixed by at least one odd permutation. Consequently any compatible linear map from that space to the ports is zero. The native evolution respects this symmetry. All [Study 17](../trigram-routes/) words preserve the odd space and on the even invariant space they reduce to identity or Walsh. For any loader respecting this three-label symmetry the odd signal therefore remains absent from the coherent filtered output. The chosen loader additionally sends this whole seven-dimensional odd space to a single circulation line.

For $v=LY$ put $w=Hv-v$. The two vectors have squared norm 24 and support on opposite chambers. Exact calculation gives $Hv=Hw=v+w$ and both filtered outputs vanish. Thus the entire trajectory is $e^{-it}(\cos t\,v-i\sin t\,w)$. A separate matrix exponential checks this at five times. Replacing the local filter by the full four-tile overlap as a diagnostic detects the lateral difference. We have not changed the Hamiltonian to simulate a new coupled lattice.

## 5. Changing inventory at fixed geometry [D]

Unit fills of orbit 012 and orbit 102 both have initial squared norm three after direct loading. They give TetA squared norms starting at $12t^2$ and $6t^2$ respectively. Their scalar Field Origin amplitudes both start at $-3t^2$. In fact the scalar history depends only on the sum of the initial TetB lateral amplitudes because the 12 sites are permuted transitively while the scalar is fixed. The 36 exact moments independently certify this by Cayley–Hamilton. A six-unit direct fill doubles the leading scalar amplitude. For inner-only inputs the Walsh-first preparation has zero lateral sum.

The CSV reports the coefficient of $t^2$ in the squared norm on the 16 original TetA tiles, the four first moments and the scalar second moment. Divide that last number by $-2$ for the scalar amplitude's quadratic coefficient. Time and amplitudes are in model units. The transfer describes a signed contrast between two preparations. No material particles are modeled.

**Physical question left open.** The native cell distinguishes some inventory patterns and hides others. Establishing a gravitational contribution would require an independently selected preparation, a physical observable and a coupling to the drained field law. A change in squared model amplitude cannot by itself be identified with a change in the gravitational field.

## Reproduction

Keep the other gravity studies alongside this directory. Python 3.10 or later requires NumPy, SymPy and SciPy. The report uses pdfLaTeX with TikZ and Latin Modern.

    python3 -B transfer.py > results.txt
    python3 -B -m unittest -v > checks.txt 2>&1
    pdflatex -halt-on-error study.tex
    pdflatex -halt-on-error study.tex
