# Two fully resolved Hadamard cubes

The two-cell model has 264 complex amplitudes. Each cell retains the full 64 addresses in each chamber and its four Field Origin components. In the default experiment a pair of opposite child amplitudes transfers **10.626%** of its power by time 1. The earlier uniform rule transfers **1.622%** from exactly the same preparation.

These are predictions of a finite GFD Hamiltonian. The existing Flower model specifies the coarse routing and the overlap plane. The new result is a **conditional** child-level derivation. We require agreement on the three shared base edges during unfolding and constant normalized amplitudes on the section triangles. Other physical laws for propagating a surface wave into the section would need independent justification.

## 1. How two cubes overlap

Use the overlapping-origin diamond placement from [Unified Hadamard–Flower field dynamics, §§2–6](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/UNIFIED_HADAMARD_FIELD_DYNAMICS.md). For a pair, the centers are zero and $s_i$, one of the four sign triples with product +1. Each origin is a corner of the other cube. In the default orientation $s_0=(1,1,1)$ the two side-2 cubes intersect in the unit cube $[0,1]^3$. The active sections come from the facing stellations inside this volume.

The common plane is $s_i\cdot x=3/2$. One triangle has vertices $Q_j=(5s_i+3s_j)/8$ for $j\ne i$. The other has vertices $s_i-Q_j$. Their intersection is a hexagon covering two thirds of either section. The two entire surfaces remain dynamical even where their projected sections have zero intersection.

## 2. Which faces and which children

A face has sixteen subchannels. A bond also has sixteen coordinates per end, gathered from **four different patches**. At port 0 the patch order is

| Patch | Cell 0 | Cell 1 |
|---|---|---|
| Lateral opposite base vertex 1 | A · 10u | B · 10u |
| Lateral opposite base vertex 2 | A · 20u | B · 20u |
| Lateral opposite base vertex 3 | A · 30u | B · 30u |
| Physical base | B · 00u | A · 00u |

Each row spans $u=0,1,2,3$. For port $i$, take the three omitted labels $j\ne i$ in ascending order, then $j=i$ for the base. Each address is $(j,i,u)$. The chamber assignment flips across the bond. Both cubes retain identical global axes. The receiver faces the source along its local $-s_i$.

Unfold a lateral across its base hinge. The apex lands on $-s_j$ in the unfolded net. Project that net to the section with the common similarity $U\mapsto s_i/2-(3/8)(U-s_i/3)$. Each hinge stays matched pointwise. The resulting section child label is

$$v=u\oplus i\oplus j.$$

On the base $i=j$ so $v=u$. In the 64-address trigram convention this same expression is the third Pascal digit of $(c,u,f\oplus c\oplus u)$ when $c=i$ and $f=j$. This equality concerns addresses. It supplies no time scale. The [unfolding proof](UNFOLDING.md) derives the permutation and the cuts it requires.

## 3. Transmission law

Let $T_a$ denote the routed tile of row $a$ in the first section. Let $F_0,F_1$ be the $132\times16$ coordinate injections from the ordered patches into their respective cells. Use normalized piecewise-constant section functions. Their inner products give

$$R_{ab}=\frac{|T_a\cap(s_i-T_b)|}{|T_a|},\qquad K=F_0 R F_1^T.$$

The same physical tile area occurs on both sides. **49 of 256 entries are positive.** Three lateral apex children miss the opposite section, and $R$ has rank 13. With $E$ the normalized parent injection, giving amplitude $1/2$ to each child, $E^T R E=W$ exactly. The previous comparison $R_{\rm uniform}=E W E^T$ has rank 4. Fixing only $W$ leaves many possible child matrices. Even imposing all 24 relabelings permits an alternative that changes 36 labeled weights, as shown in the [independent audit](INTERFACE_AUDIT.md).

For the [single-cell operator](MODEL.md) $H$ including any selected depth term and the local optional force $N$,

$$
i\frac{d}{dt}\binom{x}{y}=
\begin{pmatrix} H&-\kappa K\\-\kappa K^T&H\end{pmatrix}
\binom{x}{y}+\binom{N(x)}{N(y)}.
$$

Write $X=F_0^T x$ and $Y=F_1^T y$. The instantaneous directed flux is

$$\dot P_1=-\dot P_0=\sum_{ab}2\kappa R_{ab}\operatorname{Im}(\overline{X_a}Y_b),\qquad P_1=\|y\|^2.$$

An empty receiver starts with zero flux. Its amplitude starts as $y(t)=i\kappa tK^Tx(0)+O(t^2)$. A positive input on one tile therefore gives a positive imaginary leading amplitude on every directly coupled receiver tile. A superposition can interfere.

For $\kappa=1$, $g=\omega=0$, real source and empty receiver, the raw powers start as follows. Percentages in the UI divide by the conserved total norm.

| Source in cell 0 | Total norm | Resolved $P_1$ leading term | Uniform $P_1$ leading term |
|---|---:|---:|---:|
| Port contrast, base centre minus one corner | 1 | $17t^2/81$ | $7t^4/162$ |
| Opposite signed chambers | 12 | $2t^2/3$ | Identically zero |
| TetB contrast | 8 | $37t^4/54$ | $2t^4/81$ |

The restricted alternating vector $w$ obeys $Rw=-2w/3$. Uniform parent averaging kills $w$. This explains why the signed preparation can communicate directly across a resolved port even with zero mean in each parent.

## 4. How the TIME phase propagates

The TIME face is opposite tip 0. A bond along tip 0 and a rotation on face 0 are distinct operations. Let the standard TetB contrast be $[0,1,0,-1]_{f\oplus c}/2$ at each child. Rotate its face-zero entries by $e^{i\phi}$. The coefficients below assume unit hopping, one pair, $g=\omega=0$, and no bias. Let $J_f$ denote the receiver’s oriented TetB face loop, in the [specified 12-edge order](MODEL.md).

For port 0,

$$
J_1(t)=\frac{134-72\cos\phi}{243}t^5
       +\frac{391\sin\phi}{1458}t^6+O(t^7),\qquad J_3(t)=-J_1(t).
$$

For port 1,

$$J_3(t)=\frac{2\sin\phi}{27}t^6+O(t^7).$$

Thus the early signal on face 3 at port 1 distinguishes opposite TIME phase preparations. The raw received power still begins at $37t^4/54$ for all four directions and phases. The phase-sensitive observable contains information that the leading power alone loses. The Hamiltonian prescribes no discrete clock interval or calibrated signal speed.

## 5. Does circulation emerge?

For the real TetB contrast at port 0, the receiver starts empty and develops the following loop vector without an imposed phase, bias or nonlinear term.

$$
(J_0,J_1,J_2,J_3)=\frac{62}{243}t^5(0,1,0,-1)+O(t^7).
$$

Uniform averaging gives $1/243$ in place of $62/243$. The factor 62 concerns the **leading coefficient** only. At port 1 the same unphased input moves the leading pair to faces 0 and 2. The selected direction matters.

The isolated contrast is invariant under simultaneous XOR translations. Those translations carry its four loops into one another. Exchanging labels 1 and 3 flips the sign of the input and reverses the oriented face-zero loop. Quadratic currents are unchanged by the overall sign, so all four isolated sums vanish. The port-0 pair retains that reflection but loses the translations that change its selected bond. The reflection forces sums 0 and 2 to vanish and sums 1 and 3 to oppose one another. It allows the nonzero pair observed above. For a scalar origin pulse, each face has a reversing reflection fixing both that face and the chosen port. All four sums remain zero.

The model generates local circulation from a directional preparation and a bond. This does not demonstrate autonomous selection of a unique physical TIME face, an unstable signed background, or a persistent one-way transfer. Individual edge currents can flow with zero loop sum.

## How to reproduce the algebra

[transmission.py](transmission.py) builds the two-cell matrix from the earlier GFD64 source plus independent integer overlap counts. If $L$ is the full real linear Hamiltonian, iterate $z_{n+1}=-i(36L)z_n$. The coefficient of $t^n$ in the state is $z_n/(36^n n!)$, with a common initial normalization. Convolve the real and imaginary series to form each power and oriented current. Integer products and rational division give [the coefficients through order nine](transmission.csv).

Linearity in the two pieces of the input gives $z(t)=a(t)+e^{i\phi}b(t)$. Every quadratic reading therefore has only constant, cosine and sine terms in $\phi$. The four quarter-turn preparations recover those coefficients and check their consistency. The live benchmarks independently evaluate short finite steps of the browser solver. Finite-time percentages use full integration.

    python -B transmission.py --csv transmission.csv
    node simulate.js pair.json > pair-trace.csv
    node simulate.js --check

[interface_weights.csv](interface_weights.csv) lists every labeled tile pair for all four bonds. Divide the resolved numerator by nine or the uniform numerator by 36 to obtain the area weight. The actual Hamiltonian entry is the weight multiplied by −κ.
