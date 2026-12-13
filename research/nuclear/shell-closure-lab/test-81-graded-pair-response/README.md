# Test 81 · From the vortex graph to the four-channel sign of G

**Exact finite-dimensional result, conditional dynamics and exploratory mass tests.**
[Core algebra](core.py) · [Null blocks](null_bridge.py) · [Mass experiment](matter.py) · [Results](results.json) · [Individual comparisons](responses.csv)

**Follow-up.** [Test 82](../test-82-native-grade-echo/) realizes the relative sign on prepared Stage VII states and derives their energy contrast.

## What the three proofs give together

Take the [Hadamard frame](../../../../proofs/hadamard-cube-frame/), the 15-site cube graph in [Vortices of the stellated octahedron](../../../../proofs/vortices-of-the-stellated-octahedron/) and the **full triangular matrices** of [G null rotation](../../../../proofs/g-null-rotation/). The four-dimensional sign change between the two graded operators has an exact realization on three tetrad registers. It detects an antisymmetric core response in register 2 together with a symmetric core response in register 3. Register 1 is unrestricted. This is a condition on the current state.

Three copies, their ordering, the rotation average and an interaction between copies are additional modeling choices. The theorems below distinguish measuring this condition from making it drive the dynamics. A single isolated vortex or the original C# oscillator has no such three-register instruction.

## 1 · Read the frame directly off the octahedron

Index the four TetA corners by the rows of $S=(+++,+--,-+-,--+)$, and TetB by their antipodes in the same order. Write $P=J_4/4$ for the constant projector and $D=I-P$. The Hadamard proof gives $S^TS=4I_3$ and $SS^T=4D$.

Use signed matrix entries, with $g,k$ the core-to-A and core-to-B entries. Let $F$ stack the three positive axes above the three negative ones. The $6\times4$ block from A to core is $g(\mathbf1+FS^T)/2$, with the first term an all-ones matrix. Taking normalized differences and sums across opposite vertices gives

$$
L_- = g S^T/\sqrt2,\quad L_+=g\mathbf1_{3\times4}/\sqrt2,
\qquad L_-^* L_-=2g^2D,\quad L_+^* L_+=6g^2P.
$$

On B the difference changes sign and $k$ replaces $g$. These are the initial amplitude derivatives up to $-i$ in units $\hbar=1$. In particular, the normalized difference recovers all three frame coordinates. An intensity measurement alone cannot recover their signs or distinguish a circular polarization from its conjugate.

**Finite time.** Let $o,f,a,b$ be the site energies, $h$ the signed octahedron edge entry, and $u,v,w$ the center couplings to core, A and B. Two orthonormal embeddings $E,V$ from [core.py](core.py) obey $HE=EM$ and $HV=V(L\otimes I_3)$, where

$$
M=\begin{pmatrix}
o&\sqrt6 u&2v&2w\\
\sqrt6u&f+4h&\sqrt6 g&\sqrt6 k\\
2v&\sqrt6 g&a&0\\
2w&\sqrt6 k&0&b
\end{pmatrix},\quad
L=\begin{pmatrix}
f&\sqrt2 g&-\sqrt2 k\\
\sqrt2 g&a&0\\
-\sqrt2 k&0&b
\end{pmatrix}.
$$

$E$ holds the center and three uniform families. $V$ holds the odd core and the two corner triplets. These 13 columns span every corner input. The other two core directions are inaccessible from it. The characteristic equation of $L$ is precisely the cubic of the vortex proof, including the unequal-coupling case. The scalar sector is necessary for the common mode.

For an A injection and $U=\exp(-itH)$, the two measured core powers as quadratic forms on the input are therefore

$$
K_-(t)=q_-(t)D,\quad K_+(t)=q_+(t)P,\qquad
q_-=|(e^{-itL})_{1,2}|^2,\quad q_+=|(e^{-itM})_{2,3}|^2.
$$

Indices here start at one. This follows by exponentiating the intertwining identities and holds for arbitrary real values of all ten graph parameters. The 120° turn below is a rotation about a **leg**. The vortex theorem's axial rotoreflection has order four.

## 2 · A two-register measurement identifies the middle grade

Use three tetrad factors. On each, the leg rotation $C$ fixes corner 0 and cycles the others. Set $R=C^{\otimes3}$, $Q=(I+R+R^2)/3$ and $\Pi=Q-P^{\otimes3}$. On the Walsh side every nonconstant orbit has three members. There are 21. The three orthogonal detail projectors, classified by the last nonconstant digit, are

$$
D_1=D\otimes P\otimes P,\quad D_2=I\otimes D\otimes P,\quad
D_3=I\otimes I\otimes D.
$$

Their ranks after $Q$ are 1, 4 and 16. On any input $x$ in the contrast space, including correlated inputs, the simultaneous odd/even power divided by $q_-q_+$ is $\|D_2x\|^2$ when the denominator is nonzero. The short-time coefficient before division is $12g^4t^4$ for identical copies. At a zero of either transfer the read fails. This is an observable, with no assumption of a classical inventory update.

Write $n_j$ for the contrast projector on digit $j$. Then $D_2=n_2(1-n_3)$. Every nonempty subset of active digits occurs on $\Pi$. On the slice $n_1=1$, the mixed finite difference in $n_2,n_3$ of this function is $-1$. Any constant plus independent one-digit terms gives zero. **Two-digit coupling is minimal in this additive projector model.** The scalar label in the graded 1-block is itself a contrast and differs from the total count.

The binary regrouping of two trigrams into three bit pairs gives the symplectic Walsh table and the simultaneous digit cycle. A physical leg turn applied to two entire eight-corner cubes instead fixes four addresses and gives invariant rank 24. It cannot be conjugate to this $R$, with one fixed address and invariant rank 22. The choice of representation matters.

## 3 · Transport the full null rotation, then cancel it

For $A(t)=\left(\begin{smallmatrix}1&0\\t&1\end{smallmatrix}\right)$ let $S(t)=A(t)\otimes A(t)$ and

$$
M_s(t)=1\oplus sS(t)\oplus [S(t)\otimes S(t)].
$$

Here $t$ is a shear parameter independent of graph time. Select each frequency triple by rotating its last nonzero digit to a fixed label $h\in\{1,2,3\}$. Order the preceding digits lexicographically. Form $Z$ from the sums of the corresponding three unnormalized Walsh columns divided by $\sqrt{192}$. Orthogonality gives $Z^TZ=I$ and $ZZ^T=\Pi$. The lifted operator is $\mathcal M_s(t)=ZM_s(t)Z^T$. Direct multiplication proves

$$
\mathcal M_s(t)\mathcal M_b(u)=\mathcal M_{sb}(t+u),\qquad
\boxed{\mathcal M_s(t)\mathcal M_1(-t)=\Pi+(s-1)QD_2.}
$$

The inverse is on the contrast space. The individual shears depend on the orbit label convention. The relative operation is independent of both the common shear and that convention. Different shears leave a residual shear. At $s=-1$ the middle block gets **minus the entire four-vector**, time component included. At $s=0$ it is removed. This resolves the operator identification conditional on the encoded registers. Spatial parity composed with $S(1)$ would give graded trace 1.

The trace remains $17+4s$ and the determinant of $\exp[(\log\alpha)M_s(t)]$ is $\alpha^{17+4s}$ for positive $\alpha$. The full shear has operator norm $((1+\sqrt5)/2)^4$ at $t=1$ for the three grades. It cannot itself be a lossless amplitude propagation in this norm. The relative sign can.

### An independent-gain check

| Last active digit | One active | Two active | Three active |
|---|---:|---:|---:|
| 1 | 1 | 0 | 0 |
| 2 | 1 | 3 | 0 |
| 3 | 1 | 6 | 9 |

For support size $m$, the $3^m$ choices on each fixed support fall into triples. This proves the table. Independent per-digit response $(P+rD)^{\otimes3}$ has determinant $r^{48}$ on the 21 contrasts. The graded trace of that response is $(2+s)r+(6+3s)r^2+9r^3$. A gain once per resolved contrast instead has determinant $r^{21}$. If $r$ is an amplitude with $|r|^2=\alpha$, the two squared determinant magnitudes are $\alpha^{48}$ and $\alpha^{21}$. The graph does not select the physical gain or derive Newton's constant.

## 4 · A pulse obstruction and an exact conditional interaction

A phase applied only to odd core 2 and even core 3, after free propagation and followed by its inverse, has corner compression

$$
I+(e^{i\phi}-1)\eta D_2,\qquad \eta=q_-q_+ .
$$

This follows from $e^{i\phi B}=I+(e^{i\phi}-1)B$ for a projector $B$. The missing power is $4\sin^2(\phi/2)\eta(1-\eta)\|D_2 x\|^2$. An exact sign change needs $\eta=1$. Perfect transfer from A to the odd core would equate their first moments of $L$, forcing $a=f$. Their second moments would then differ by $2k^2$. With both chambers connected, this single localized pulse cannot realize the sign.

**Constructive extension.** Take the full invariant sectors $\mathsf V=VV^T$ and $\mathsf E=EE^T$. Each commutes with $H$ and restricts on A corners to $D$ or $P$. Introduce the additional interaction

$$
H_{\rm int}=\lambda I\otimes\mathsf V\otimes\mathsf E.
$$

It commutes with independent graph evolution. In the interaction picture its exact corner action is $I+(e^{-i\lambda t/\hbar}-1)D_2$. At phase $\pi$ it implements the relative TetB sign with zero leakage. The mean of the identity and that reversal implements the origin filter. This Hamiltonian is a sufficient construction. The old graph does not supply $\lambda$ or impose the pulse duration. For a normalized encoded state, the interaction energy is $\lambda\|D_2x\|^2$. This gives a specific state variable to measure, with the physical energy scale still open.

## 5 · What can a MeV model actually distinguish?

Use [Test 03](../test-03-shell-occupancy/) pair prefixes and [Test 13](../test-13-mixed-asymmetry/) six-mass differences. The fixed-rule binding trial adds the cross term $C f_p^T K f_q$, with $p=Z_{\rm nuc}/2$, $q=N/2$, $C=17m_ec^2/4$ and $K=\mathcal M_s(t)$. This is a proposed bilinear response in the inherited MeV convention. It differs from the expectation of the added interaction in §4. No conversion between them has been proved. The prefix uses consecutive base-four addresses, wrapping every 64. A completed sector has zero contrast.

More generally let the interaction be $\sum_{i<p,j<q}K(i,j)$ in MeV. The six-mass observable below uses pair steps.

$$
B_{-1,+1}-B_{-1,0}-B_{0,+1}-B_{+1,-1}+B_{+1,0}+B_{0,-1}
=K(p,q-1)-K(p-1,q).
$$

The equality follows by canceling rectangles. All additive terms $u(p)+v(q)+w(p+q)$ cancel. A mixed charge background can remain. We subtract the archived Test 02 baseline. These are contrasts of six neighbors, **not** total energies or alpha breakup thresholds.

### A collision and how to break it

For each address $i$ write $w_i$ for the $21\times3$ array of signs in the Walsh triples, $c_i=w_i(1,1,1)^T$ and $z_i=w_i(1,\omega,\omega^2)^T$ with $\omega=e^{2\pi i/3}$. Separate rotation averaging retains $X_{ij}=c_ic_j^T$. Simultaneous rotation also permits

$$
Y_{ij}=2\Re(z_i z_j^*)=3w_iw_j^T-X_{ij}.
$$

The right side uses integers only. Pairing is by a consistent orientation within each triple as implemented in core.py. This real winding feature uses a chosen reference for cross-mode terms. It is one subset of the possible joint responses. It does not require interpreting two classical inventories as quantum states.

At the Be-8 and C-12 centers the required residuals are $-0.519854$ and $-1.197333$ MeV. The independent-read differences of $X$ vanish at both. The differences of $Y$ are identical because simultaneous rotation maps the ordered pairs $(2,1),(1,2)$ to $(3,2),(2,3)$. Every fixed linear combination of these reads misses one residual by at least **0.338740 MeV** using central values and the stated background. A cross term multiplying $Y_{ij}$ by the current pair count $i+j$ breaks the equality. The count must enter inside the interaction. Adding a separate bulk curve cannot do it.

**Rank certificate.** Flatten each feature matrix after taking its indicated endpoint difference. Allow an independent coefficient for each column. For the first two cases the endpoint differences are incidences on a graph of addresses identified by independent or simultaneous rotation. Number of vertices minus connected components gives an upper bound. Modular elimination at prime 1009 attains it. For the last two cases full row rank modulo 1009 already proves equality over the rationals.

| Permitted features | Independent output directions |
|---|---:|
| $X$ | 310 of 400 |
| $X,Y$ | 377 of 400 |
| $X,Y,(i+j)X,(i+j)Y$ | 400 of 400 |
| Same four, adding Test 13's three wider stencils | 403 of 403 |

The load uses the unwrapped pair indices. The full design allows 1,764 coefficients. Full row rank permits arbitrary interpolation, including noise. These ranks concern accessible observables across a sample. They are distinct from the number of physical channels. Nothing here proves these coefficients are present in a nucleus.

### Measured errors

Mean absolute error of the six-mass observable in MeV on the archived [AME2020 sample](../data/SOURCES.md). The 303 cases are a subset of the 357. The label “transfer” follows Test 13. This exploratory exercise reuses previously inspected data.

| Rule | 357 transfer | 303 matched |
|---|---:|---:|
| Test 02 baseline | 0.23323 | 0.22462 |
| Earlier constant three-quarter sharing | 0.21925 | 0.21343 |
| Graded $s=+1$, zero shear | 0.26619 | 0.25405 |
| Graded $s=0$, zero shear | 0.27090 | 0.26063 |
| Graded $s=-1$, zero shear | 0.27930 | 0.27017 |
| Nine full shear trials, three anchors and three signs | 0.30462–0.33544 | 0.28756–0.32446 |
| Blocked fit, three depth sums | 0.24463 | 0.23686 |
| Blocked fit, plus three real winding sums | 0.25292 | 0.24654 |
| Blocked fit, plus six count products | 0.60430 | 0.64934 |

The fitted controls use only the three depth sums of diagonal entries for each feature family. They fit residuals by ordinary least squares without an intercept. Each block of ten proton numbers is held out in turn. Training excludes centers within four proton numbers of the held-out center range to prevent common masses. No full design was fitted. Overlapping mass differences, coefficient instability and prior inspection of this data preclude interpreting these as blind discovery scores. The tables use central mass values. The exact algebra is independent of measurement errors.

**Next target.** Derive an interaction that couples count to relative phase from a specified Hamiltonian, with a scale fixed independently of the evaluated masses. Require it to distinguish Be-8 and C-12, then beat the earlier sharing control on new measurements. The negative error comparison rules out claiming predictive progress from the extra rank alone.

## Reproduction

Use Python 3.12 with NumPy, SciPy and SymPy. From this directory run

~~~sh
OPENBLAS_NUM_THREADS=1 python -B -m unittest -v
OPENBLAS_NUM_THREADS=1 python -B matter.py
~~~

The first command runs 43 tests. The second rebuilds results.json and responses.csv. CSV predictions are corrections in MeV relative to Test 02. Blank entries are outside the blocked evaluation. Input files are the local AME2020 extract and Test 13's asymmetry and completion CSVs. The three upstream proof verifiers were separately rerun at repository revision 01ddc01. They passed 25/25, 81/81 and 41/41 checks respectively. These additions are Python and written algebra, with no new Lean certification.
