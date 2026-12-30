# Four hidden modes in the native GFD cell

**The two transverse directions exist and carry measurable currents.** They complete a folded trigram cube in the chamber-even sector with energies **1, 5, 5, 5**. The previous construction used energies 2 and 6 in a different sector. Its energy-6 eigenvector remains unique. The new construction preserves the internal frequency difference of four, with a one-unit change of the common energy. It does not add eigenvectors to the old radial states.

The exact result concerns one [native linear GFD cell](MODEL.md) at zero depth term. Every face still has 16 subchannels. The two chambers and four origin amplitudes give 132 complex coordinates. All energies, times and currents use the model's conventions. This is a mathematical use of the I Ching register and Chinese Pascal triangle, without a claim about their historical intent.

## Six investigations

| Question | Result | Derivation and test |
|---|---|---|
| Do smaller triangles supply the missing energies? | At 516 coordinates there are nine energy-6 modes, with no energy-2 mode. At 2,052 coordinates neither energy occurs. | [Child meshes](CHILD_DEPTH.md) |
| Can neighboring cubes supply them? | The 2-, 5- and 17-cell open clusters have no exact energy 6 at unit coupling for either tested interface. Nearby eigenvalues can carry negligible probe weight. | [Cluster spectra](PORT_SPECTRUM.md) |
| Which signed records survive the Pascal recursion? | Suffix XOR selects an oriented triangle. Its parent signal has six frequencies for opposite chamber signs and five for equal signs. | [Suffix and response](SIGNED_SUFFIX.md) |
| What happens to the hidden quartet at the next depth? | A local signed lift spans all four even modes at 6. They lose the frequency gap. A related sequence approaches a common phase at frequency 4 over bounded times. | [Lineage](LINEAGE.md) |
| What can cross a single resolved port? | For the marked transverse doublet the source pins 8/11 of the power. The receiver can approach 3/11. Reversing the winding flips the receiver TIME current. | [Port law](FOLDED_TRANSPORT.md) |
| Can the hidden modes remain hidden with contact forces? | With the optional positive vacancy coupling only the uniform line stays in the quartet. For all other launches outside power starts at order two and parent power at order six. | [Nonlinear test](FOLDED_NONLINEAR.md) |

## 1. Derive the quartet from the address rule

Use the [original signed register](UNIFICATION.md). Two trigrams supply three paired binary digits $c,u,k$ in base four. The I Ching address is the word $cuk$. The physical tile is $(f,c,u)$ with $f=c\oplus u\oplus k$. The reflected odd-entry test on Yang Hui's triangle selects 24 words with three distinct digits and maximum multinomial 105. Give them the sign $\chi=\varepsilon_{cukf}$, choosing $\varepsilon_{0123}=1$. All other words have zero sign.

Take an arbitrary four-vector $x$. In both chambers use the same amplitudes, and set all origin entries to zero. Define three maps into the cell,

$$
(Xx)_{fcu}=\chi x_f,\qquad (Cx)_{fcu}=\chi x_c,\qquad
(Bx)_{fcu}=[f=c]\sum_{j,k}\varepsilon_{fujk}\,x_j .
$$

$X$ uses the missing face. $C$ uses the first digit. On a base tile $B$ takes a signed difference of the remaining two labels. Its entries are the [oriented tetrahedral triangles](SIGNED_SUFFIX.md) already used in the contact analysis. Let $J$ be the four-by-four all-ones matrix. Applying the native shared-edge Hamiltonian gives

$$
HC=2B+3C-2X,\qquad HB=4C-2CJ+B+4X .
$$

The unwanted face term in $H(C+\lambda B)$ has coefficient $-2+4\lambda$. Requiring it to cancel for all four inputs fixes $\lambda=1/2$. Equivalently, clear denominators and obtain

$$
G=2C+B,\qquad HG=G(5I-J).
$$

This determines the energy gap from the actual edge coefficients. No time series or fitted frequency enters. For any input, the signed children cancel in each lateral quartet and the two remaining terms cancel in each base sum. The identity makes these cancellations persist for all time. Thus the cell can move internally while all parent amplitudes remain zero. Equal initial parent sums alone would not suffice.

### Why this is the whole hidden even sector

Any always-invisible even field has vanishing origin entries at every time. In one chamber let $M$ denote the even surface matrix and $R$ the 16 quartet sums. The rows of $R M^j$ for $j=0,\ldots,4$ must annihilate its initial state. Their cumulative ranks are at least 16, 32, 47, 55 and 60 by exact elimination modulo a prime. That leaves at most four of the 64 coordinates. The four columns of $G$ attain this upper bound. Prescribing their contact values fixes the base entries uniquely because the contact restriction is injective on this space.

## 2. Match a full folded cube and specify the shift

Set $P=J/4$, $Q=I-P$. Direct counting gives $C^\top C=12I$, $B^\top B=16Q$, $B^\top C=0$ and $G^\top G=48P+64Q$. Consequently

$$
F=G(P/\sqrt{48}+Q/8),\quad F^\dagger F=I,\quad
F^\dagger H F=5I-J=4I-A_4,\quad A_4=J-I.
$$

$A_4$ is the adjacency of the eight-vertex trigram cube on equal sums of opposite corners. Every vertex has one neighbor in each other antipodal pair. The [six-bit Walsh calculation](UNIFICATION.md) gives exactly this same $A_4$ in the signed basis with its stated orientation. More explicitly, if $Y$ denotes those four orthonormal Walsh columns, $FY^\dagger$ intertwines $I+2\mathcal W$ with $4I-H$ on their respective ranges. Under a permutation of tips the labels on $G$ acquire the permutation sign, as expected for oriented records.

The uniform vector has energy 1 and its orthogonal complement has energy 5. Marking face 0 splits the complement into a radial direction $(3,-1,-1,-1)$ and the two transverse directions

$$
(0,a,b,c),\qquad a+b+c=0.
$$

The latter describe the previously missing symmetry type. The original two-mode map used $5I-H$ on a chamber-odd base sector and a separate energy-5 reference. Its interference experiment remains unchanged. The new shift cannot be discarded when mixing sectors. For example, the new rotating state at energy 5 is stationary relative to that reference, unlike a mode at 6.

The optional engine depth matrix $N=2I-P_1-P_2$ equals $2I$ on this entire quartet because both prefix reads vanish. Thus adding $\omega N$ moves all four energies by $2\omega$. Choosing $\omega=1/2$ relocates them to 2 and 6. This is an explicit tuning of the entire quartet, with no autonomous selection of that value. It also changes the phase of the original signed mode. The added term is independent of subdividing the physical mesh.

## 3. What distinguishes these modes experimentally?

For a unit four-vector $x$, the encoded motion is

$$
e^{-itH}Fx=F(e^{-it}P+e^{-5it}Q)x .
$$

**Axis experiment.** Launch $Fe_0$. The marked coordinate has power $1-3\sin^2(2t)/4$, and each of the other three has $\sin^2(2t)/4$. All four reach $1/4$ at $\pi/4$ and the marked power returns to one at $\pi/2$. All parent amplitudes remain zero. This real preparation only tests the radial sector.

**Transverse experiment.** With $\zeta=e^{2\pi i/3}$ launch $F(0,1,\zeta,\bar\zeta)^\top/\sqrt3$. Real and imaginary parts are independent transverse contrasts in quadrature. For either chamber's loop $\ell$ write $T_\ell[j,k]=\sum_r\varepsilon_{\ell jkr}$. The skew loop matrix satisfies $G^\top R_\ell G=16T_\ell$ and $F^\top R_\ell F=T_\ell/4$. The four currents are constant,

$$
(J_0,J_1,J_2,J_3)=\frac{\sqrt3}{24}(3,-1,-1,-1).
$$

The conjugate launch reverses them without changing any site power. Orientation is prepared. An isolated symmetric radial launch cannot create either transverse direction. With the marked threefold rotation intact, repeated linear evolution preserves that symmetry even after coupling.

**Raw-register control.** On any unit contrast $Qx=x$, $G^\top X=8(J-I)$ and $G^\top C=24I$. Therefore the hidden powers of the normalized launches $Xx/\sqrt{12}$ and $Cx/\sqrt{12}$ are $1/12$ and $3/4$, respectively. Completing the base gives 1. These powers persist because the hidden subspace and its orthogonal complement are invariant. The parent histories therefore distinguish preparations that agree at the initial instant.

## 4. What changes when the cell opens?

At port 0 the uniform law annihilates all four hidden modes. With resolved child overlap the transverse launch sends power to an empty second cell. At unit coupling, receiver power begins as $5t^2/864$. Only $3/160$ of this leading power lies in its own hidden quartet. The receiver TIME loop starts as $-5\sqrt3\,t^4/1296$. Reversing the phase orientation reverses that loop while the entire received power trace stays identical.

The all-time transfer ceiling $3/11$ for this preparation is approached at weak coupling on a long clock. At $\kappa=0.025$ the full pair solve gives about 0.272720 at $t=144\pi/(11\kappa)$. At unit coupling it gives 0.253959 at $t=50$. The limit concerns a single port and this transverse preparation. Other launches can transfer more.

A time-resolved test can distinguish two mechanisms. For this resolved bond, **receiver parent power** begins as $t^2/432$ at unit coupling. For the same launch in an isolated cell with the vacancy law at $g=1$, **local parent power** begins as approximately $0.003182t^6$. Each setup changes only one effect. More general fields and simultaneous perturbations require separate tests.

## 5. Reproduce

From the source directory run the following with Node and Python 3.10+ with NumPy, SciPy and SymPy.

    python -B bundle.py
    node folded_test.js
    node experiments.js folded 3 --csv
    python -B folded.py
    python -B child_depth.py
    python -B signed_suffix.py
    python -B port_spectrum.py
    python -B lineage.py
    python -B folded_transport.py
    python -B folded_star.py
    python -B folded_nonlinear.py

Open **Hadamard-Field-Lab.html → Experiments → Folded cube**. The two new 3D seeds are also available under the fine mesh. Run the full checks with [verify.py](verify.py). With a trusted [source research checkout](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7), the optional mesh comparison checks every matrix entry through 32,772 coordinates after geometric reordering. The PDF guide can be built with ReportLab, DejaVu Sans and Noto Serif using the report script.

## 6. Open all four ports

This further test uses the same circulating state in a five-cell star, with one empty neighbor on each port. **The 3/11 bound is specific to one bond.** In this geometry essentially all the power can leave the center in the weak-coupling limit.

Let D project onto the entire isolated energy-5 space and Tᵢ be the source-to-leaf block for port i at unit coupling. In the resonant approximation the central-to-leaf matrix A is the vertical stack of the four D Tᵢ D blocks. Exact rational multiplication in [folded_star.py](folded_star.py) gives

    A† A x = (713/10368) x     for every x in the folded energy-5 triplet.

The vector identity for a triplet input was checked in the full energy-5 space, so it also excludes leakage into the three other central directions at this order. Each input therefore forms a resonant pair with the normalized stack A x / σ, where σ² = 713/10368. The [same weak-coupling argument](FOLDED_TRANSPORT.md) gives total receiver power sin²(κσt) + O(κ) at fixed κt. The four shares at the first weak-limit maximum for the winding launch are 33/5704 at port 0 and 5671/17112 at each other port.

| κ | Time π/(2κσ) | Measured total outside center | Port 0 | Each other port |
|---:|---:|---:|---:|---:|
| 1 | 5.98994 | 0.619676 | 0.020617 | 0.199686 |
| 0.25 | 23.95977 | 0.977368 | 0.006824 | 0.323515 |
| 0.1 | 59.89942 | 0.995926 | 0.005972 | 0.329985 |
| 0.025 | 239.59767 | 0.999496 | 0.005800 | 0.331232 |

The full 660-coordinate engine agreed with independent diagonalization to within 3 × 10⁻¹² in vector norm. These times sample the first peak of the limiting formula, without optimizing the finite-coupling answer. Taking κ to zero at fixed time would give zero transfer.
