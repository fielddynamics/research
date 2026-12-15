# Study 19 · Eight vortices, one core, one throat

[Eight-page report](study.pdf) · [Throat calculation](throat.py) · [Outlet results](throat_results.txt) · [Cell](native.py) · [Refinement](refine.py) · [Six meshes](refinement.csv) · [30 cell tests](test_native.py) · [8 throat tests](test_throat.py) · [Check log](checks.txt) · [Exact outputs](results.txt)

**A pattern can change on TetA without increasing the flow down the drain.** The [flywheel geometry paper](../../../proofs/flywheel-tetrad-geometry/) distinguishes interaction from spatial continuity. Within the GFD premise, the two time faces meet at one nonlinear Field Origin. The eight constituent vortices drive a shared core vortex on the twelve bonds among the eight central triangles. The scalar site $O$ measures only one coordinate. The signed input in [Study 18](../tetb-transfer/) does not by itself prepare the circulating core.

## Reanalysis · What must pass through the throat?

We distinguish three models. The diagrams on pages 1 and 2 show two different observables.

1. **Closed linear graph [T].** The 48 entries between chamber blocks are effective interactions. The six carrying current for the Study 18 contrast describe changes in tile occupation. This closed graph has no drain. Deleting only the twelve lateral transpose links forces all five balanced TetB patterns below to stay in TetB, even with all central connections intact.
2. **Open driven core [D].** Using the [Stage VIII throat](../../hadamard-null-cone-vortex-flywheel/OPEN_THROAT.md) with the original forcing, the net inward current from each of eight rings is $3/20$, the core angular moment has magnitude $8/15$, and source, core influx and directional outlet agree at $6/5$. All four scalar and polar site coordinates vanish. There is no missing flow to assign elsewhere.
3. **One nonlinear interaction on that background [D].** For these uniform weights the 48 entries factor through a single 12-component registered read on each side, as in the [vertex factorization](../../hadamard-null-cone-vortex-flywheel/vertex-research/VERTEX_FACTORIZATION.md). The Stage VII weights give a different matrix. Applying the [aperture gain](../../hadamard-null-cone-vortex-flywheel/vertex-research/APERTURE_AND_SEED_RECRUITMENT.md) to the uniform cell is a new conditional choice. From the isolated balanced start with an empty partner the gain is zero. With all eight rings driven, we choose the drive intensity $7080/47047$ to obtain unit gain. A unit contrast then adds $\sin^2 t$ to the background TetA occupation while leaving the outlet at exactly $8496/47047$.

**Why the last result holds.** Both the real overlap controlling the interaction and the central amplitudes are unchanged by the contrast. The two added chamber amplitudes stay in quadrature and have zero overlap with their respective backgrounds. The drive therefore sustains the same gain and the outlet exports the same amount. At sufficiently small contrast the eight nonzero background ring currents also keep their original signs by continuity.

The physical question concerns a receiving domain. The open model removes occupation into an unresolved sink, whereas the nonlinear vertex exchanges occupation between labelled sectors. Equating that sink with the other chamber would require a receiver equation and a matching flux balance. The calculation establishes neither a second route nor the identity of those two observables. See the [Field Origin vertex](../../hadamard-null-cone-vortex-flywheel/FIELD_ORIGIN_VERTEX.md) and the [eightfold collective flywheel](../../gfd-geometric-algebra/chapters/10-eightfold-collective-flywheel.md).

## 1 · Find every silent TetB start [T]

We take the [Stage IX cell](../paired-core/native_cell.py) as given. The original chambers own tiles 1–16 and 17–32. Port labels group tiles differently. Each port weights three lateral tiles by one and an opposite central tile by six. The origin consists of the scalar at 0 and the polar coordinates 33–35. Amplitudes and time are in model units.

Write $x_{ij}$ for an amplitude at vertex $i$ on a face omitting $j$, with zero diagonal. When all the initial amplitudes belong to TetB, the condition $C\psi(t)=0$ for every time is equivalent to

* all four TetB central amplitudes vanish,
* all four row sums and all four column sums of $x$ vanish.

The first two port moments force these constraints. Seven sums are independent. For sufficiency let $B,A$ insert the arrays into the respective lateral slots. With $v=Bx$ and $w=-A x^\top$, the exact identities $Hv=Hw=v+w$ give

$$\psi(t)=e^{-it}(\cos t\,v-i\sin t\,w).$$

The moving state is a superposition of eigenvectors $v-w$ and $v+w$ with eigenvalues 0 and 2. Each eigenspace has dimension five. This classification uses no address loader. For the comparison we take the oriented triangle $1\to2\to3\to1$ with amplitudes $+1$ along the arrows and $-1$ in reverse. It gives $v=LY/2$ in Study 18's notation. It has squared norm six. A nonempty nonnegative fill cannot satisfy these equations.

## Ten questions, with the boundary of each answer

[T] denotes a mathematical result under stated assumptions, [D] a conditional model calculation and [E] an exploratory physical identification. The report gives derivations and counterexamples.

| Question | Result | Page |
|---|---|---|
| 1. Intrinsic or loaded? | [T] The cell supplies the two eigenspaces. The loader chooses a superposition. | 2 |
| 2. Refinement limit? | [T] The uniform embedding preserves the compressed Hamiltonian. At fixed time the TetA share tends to zero for fixed internal strength and to $\sin^2t$ for strength $n^7$. Both use the same external links. | 4 |
| 3. Does a potential select one operation? | [T] All three inner projections give gradients of convex potentials. The Euclidean prefix cost specifically picks contact. | 3 |
| 4. Must the origin light up? | [T] For lateral-only starts its scalar amplitude begins at $-t^2\sum x_{ij}$. A zero sum makes that scalar silent forever. All-port silence is stronger. | 2, 7 |
| 5. Smallest equivariant loader? | [T] Minimum image dimensions under full tetrahedral relabelling are 1 for any transfer, 2 for a wholly silent image and 3 to include the oriented example in such an image. | 3 |
| 6. Does a soft vacancy give the required susceptibility? | [D] The native static polar response is linear. The added finite quadratic penalty misses the cross-face derivative. The hard limit recovers it by construction. | 5 |
| 7. Is the average the drained share? | [T] A full-period mean is $1/2$ at every drive. Equality with $1/(1+x)$ occurs only at $x=1$. | 5 |
| 8. Can torsion carry this motion? | [D] A metric-compatible connection encodes both real quadratures injectively. Its prescribed time dependence leaves the source of the motion open. | 6 |
| 9. What responds first? | [D] For an additive scalar step the amplitude, port and selected lateral current begin at orders 1, 2 and 3. An onsite scalar perturbation has no effect. Neither coupling has been established as Newtonian. | 7 |
| 10. Is registration an origin flux? | [T] The norm continuity equation assigns the linear exchange to effective cross terms. The conserved exchange expectation is a separate quantity. | 2, 7 |

## Why a finer calculation can give a different answer

We extend the first [Triforce subdivision](../../vortex-induced-triforce-refinement/) with $n=2^d$ children along each edge. For constant internal strength the measured TetA share at $t=\pi/2$ falls from 1 at 36 sites to 0.00121948 at 32,772 sites. The proof uses a boundary truncation bound, independently of this numerical trend. The large exponent in the contrasting stiff limit is sufficient. We have no evidence it is necessary or physically preferred.

The CSV's detail share measures deviation from a uniform profile within each parent. This can occur in either chamber, so it overlaps the TetA share. The squared detail rate is the instantaneous squared norm of the part of the initial velocity outside the coarse space. It equals $5(n-1)$ for every normalized silent TetB start. A large initial derivative can coexist with small transfer at fixed time.

## What remains open [E]

[Proof 26](../../../proofs/recursive-field-closure-response/) supplies a reason for an inventory read. [Collective settlement](../../../proofs/collective-tetrad-settlement/) specifies a shared vacancy law. [Proof 35](../../../proofs/hadamard-gravity/) gives a conditional serial response. None fixes the physical loading, the microscopic energy penalty or a conversion from squared amplitude to acceleration here. The [torsion representation](../../../proofs/torsion-regular-representation/) concerns tensor coordinates. Metric compatibility permits the example on page 5 without choosing its evolution.

The next discriminating test is a source interaction specified independently of the target field law. A scalar force uniform under the tetrahedral group cannot excite the balanced patterns from rest. To make them observable at linear order one must identify which source or detector carries one of the two nontrivial symmetry types on page 3, or specify a background that breaks the symmetry. A fitted time weight can reproduce the desired mean without explaining it.

## Reproduce

Keep the sibling gravity directories together. Use Python 3.10 or later with NumPy, SymPy and SciPy. The matrix identities and rational tests use exact arithmetic. Time propagation and the edge exponential checks use floating point. The report requires pdfLaTeX, TikZ and Latin Modern.

    python3 -B native.py > results.txt
    python3 -B throat.py > throat_results.txt
    OPENBLAS_NUM_THREADS=1 python3 -B refine.py
    OPENBLAS_NUM_THREADS=1 python3 -B -m unittest -v > checks.txt 2>&1
    pdflatex -halt-on-error study.tex
    pdflatex -halt-on-error study.tex
