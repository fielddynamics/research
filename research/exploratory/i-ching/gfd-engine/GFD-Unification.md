# From six lines to a cubic current

The [GFD I Ching and Yang Hui synthesis](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis) already gave the split $6+18=24$ of the signed Pascal shell under Walsh reflection. The new result identifies the operator producing the split, its geometric meaning and a current experiment that reads both components.

**Theorem.** On four signed face patterns, identity plus twice the six-bit Walsh transform is the antipodally folded trigram cube adjacency in an explicit signed basis. After subtracting the signed energy 5 and reversing the sign, the isolated GFD Hamiltonian agrees with that adjacency on the two modes accessible from a marked antipodal pair. Two is the largest possible dimension of such an isometric intertwining at this shift. For a particular unit preparation the oriented current difference on all eight loops is $\sin^3(t)/\sqrt2$.

Open **GFD-Unification.html** for the offline experiment. The grid inspects one address at a time. Every run uses the complete signed shell. At the default angle, compare loop A0 at time π/2 under the three cell setups.

The claim uses the [refined cell](MODEL.md), default hopping, no neighbor, $g=\omega=0$, and dimensionless model units. Each chamber retains 16 subchannels on each of four faces. There are $2(64)+4=132$ complex coordinates with the four origins. The address system is a modern mathematical reading of six lines. Nothing here establishes historical intent or a law of nature.

## 1. The selection and the sign

Read each trigram bottom first, solid as one, weights 4, 2, 1. A hexagram is a pair of three-bit integers $a,b$. Counting solids gives row six of Yang Hui's triangle, the convolution of two copies of $(1,3,3,1)$. Pair corresponding bits as $2a_r+b_r$ to obtain a word $ijk$. The tile is $(f,i,j)$ with $f=i\oplus j\oplus k$, an invertible change of labels. Equivalently $f$ encodes the two trigram parities.

The four reflected positions in the Chinese Pascal triangle have rows $a,7-a$ and columns $b,7-b$, with zeros outside the triangle. Over the binary field, $(1+x)^a$ factors into $(1+x^{2^s})$ for each set bit of $a$. An odd entry means every column bit is a row bit. This is exactly absence of the digit 01. Complementing either or both inputs tests the other three absences. Thus the hit count is $4-|\{i,j,k\}|$.

One hit selects $4\cdot3\cdot2=24$ words. Assigning 4, 2, 1 separately gives the maximum multinomial $7!/(4!2!1!)=105$ since merging any two positive parts increases the denominator. Set $\chi(ijk)=\varepsilon_{ijkf}$ with the orientation $0123$ positive and zero on repeats. Parity selects support. The orientation convention supplies the signs.

For Wind below Fire, $011,101$ gives word $123$, missing face 0 (TIME), tile $012$, sign $-1$. At the same contact, $120$ has face 3, tile $312$ and sign $+1$. Distinguish this partner swap from the cancellation within a parent quartet at fixed $(f,i)$, where the two nonzero children exchange $j,k$.

## 2. The entire folded cube inside the signed shell

Use **word order** for the Walsh transform. Define the four columns $X_{ijk,t}=\varepsilon_{ijkt}$, so $X^\top X=6I$ and $\chi=X\mathbf1$. Put $d=(1,-1,-1,-1)^\top$, $D=\mathrm{diag}(d)$ and

$$
U=I-dd^\top/2,\qquad \mathcal W=U^{\otimes 3},\qquad Y=XD/\sqrt6.
$$

Here $U$ is the normalized order-four Hadamard matrix of the GFD frame. Its determinant is $-1$. For any orthogonal four-by-four $O$, alternating multilinearity gives $O^{\otimes3}X=\det(O)XO$. Contract both sides with a fourth column of $O$ to see the determinant. Therefore

$$
\mathcal W X=-XU,\qquad \mathcal W\chi=-2X_0,\qquad
(I+2\mathcal W)Y=Y(\mathbf1\mathbf1^\top-I).
$$

Label the eight trigram vertices by three-bit strings and join vertices differing in one bit. Pair each with its bitwise complement. Each vertex has one neighbor in every other pair. On normalized equal sums within pairs, adjacency is $A_4=\mathbf1\mathbf1^\top-I$. This proves the four-dimensional identity. The factor of two and identity shift turn Walsh eigenvalues $+1,-1$ into adjacency eigenvalues $3,-1$. The Walsh operator here acts on paired digits. The cube adjacency is a separate operator related by this equation.

## 3. Which part actually propagates?

Let $w,z$ be the outer and central base indicators $[f=i\ne j]$ and $[f=i=j]$ in TetA, negated in TetB and zero on origins. Set $W=w/\sqrt{24}$, $Z=z/\sqrt8$, $S=(\chi,-\chi,0)/\sqrt{48}$ in **tile order**. Direct multiplication by the [native matrix](reference/gfd64/model.py) gives

$$
Hw=5w-3z,\quad Hz=-w+3z,\quad HS=5S.
$$

On $V=\mathrm{span}\{W,Z\}$ send $W$ to the normalized pair $q_0=(|000\rangle+|111\rangle)/\sqrt2$ and $Z$ to the normalized sum $q_1$ of the other six. Both restrictions then have the same matrix,

$$
[5I-H]_{W,Z}=[A(Q_3)]_{q_0,q_1}
=\begin{pmatrix}0&\sqrt3\\ \sqrt3&2\end{pmatrix}.
$$

This identification exchanges the roles of the outer sum and marked pair. It is a map of normalized modes that exchanges two different orbit sizes. In signed word coordinates its isometry is

$$
\Phi W=X_0/\sqrt6,\qquad \Phi Z=-(X_1+X_2+X_3)/\sqrt{18},
\qquad \Phi(5I-H)=(I+2\mathcal W)\Phi .
$$

There is a direct way to construct $\Phi$ from the loops. Let $R_t$ denote the TetA oriented skew matrix on face $t$, followed by restriction to TetA and reordering into words. Checking the mesh gives $R_t w=-4X_t$ and $R_t z=0$. On $V$,

$$
\Phi x=-\tfrac12\left[R_0 x+\tfrac13\sum_{t=1}^3 R_t(H-5I)x\right].
$$

Face 0 marks an axis. Changing axis in the cube requires transporting the identification. Odd permutations of the tips also change the orientation sign of $X$. The equivalence does not identify spatial rotations of all fields.

**Obstruction.** Four base indicators indexed by $f\oplus j$, with the same chamber signs, give two additional outer contrasts with energy 5. They would need energy 6. More strongly, the full $132\times132$ matrix has $\dim\ker(H-6I)=1$ by exact rational elimination. The folded cube has eigenvalues $3,-1,-1,-1$. Its three independent $-1$ eigenvectors cannot fit into this one-dimensional energy-6 space. Even allowing arbitrary cell coordinates at this shift, at most one direction per eigenvalue can intertwine. The radial pair attains that maximum.

## 4. How the contact radius enters the current

For each loop use the full skew matrix with entries $-2H_{ab}$ on edges $a\to b$. The current is $J(x+iy)=x^\top R y$. The [six active bonds](SHARP_BOUND.md) on each loop give $w^\top R(\sqrt{48}S)=24$, with zero for $z$. The real vector representing $x\mapsto x^\top R S$ on $V$ is $L=W/\sqrt2$. Set $K=(H-4I)/2$ on $V$. Then $K^2=I$, $\Phi K=-\mathcal W\Phi$ and

$$
\Phi L=-\mathcal W\chi/\sqrt{48},\qquad \Phi KL=\chi/\sqrt{48}.
$$

Thus the response and its dynamical reflection are exactly the Walsh-first and direct signed records, with the displayed signs and normalization. Their half-sum has squared norm $18/48=3/8$, their half-difference $6/48=1/8$.

Independently, use the tetrahedral frame $v_i\cdot v_j=4\delta_{ij}-1$. For each ordered flag $(i,j,k,f)$ the [actual mesh bonds](CONTACT_FRAME.md) select endpoints $Y_f=(v_i-v_f)/4$ and $Y_k=(v_i-v_k)/4$. Their Gram matrix is the same as that of $(L,KL)$, with diagonal $1/2$ and off-diagonal $1/4$. The resulting isometry for this flag sends

$$
\frac{L+KL}{2}\mapsto P_{ij}=\frac{3v_i+v_j}{8},\qquad
\frac{L-KL}{2}\mapsto D_{ij}=\frac{v_k-v_f}{8}.
$$

The extremal word $ijk$ followed by $n-3$ copies of $f$ has position $P_{ij}-2^{-n}v_f$. The midpoint is the limiting contact. The finite depth-three position has squared radius $35/64$. The tangent direction comes from exchanging the last two labels. The flag must be specified to place these vectors in space.

## 5. A prediction and an inverse measurement

For any real unit $x=\alpha W+\beta Z$ prepare $(x\pm S)/\sqrt2$. The two evolutions have identical parent amplitudes and every site power, since $S$ cancels in the parent sum and stays disjoint from the evolving base. The measured difference is

$$
\Delta J_x(t)=\operatorname{Im}\langle L,e^{i(H-5I)t}x\rangle
=\frac{\alpha\sin^3t-\sqrt3\,\beta\sin t\cos^2t}{\sqrt2}.
$$

For $W$, the three commuting bit flips in the cube give the return to the pair $q_0$ as the sum of staying and reaching its complement,

$$
\langle q_0,e^{-itA(Q_3)}q_0\rangle
=\cos^3t+(-i)^3\sin^3t=\tfrac14 e^{-3it}+\tfrac34 e^{it}.
$$

Equivalently the Walsh characters of the cube have eigenvalues $3-2k$ with multiplicities $\binom3k$. The antipodal sum keeps only even $k$, with weights $1/4,3/4$. Each one-bit flip contributes a sine to the complementary path. This explains the cubic onset and the same $1:3$ split. Multiplying the imaginary part by the native bond factor $1/\sqrt2$ gives the current separation. Either individual trace has half the magnitude.

Two readings of the difference on any loop give endpoint coordinates $\langle x,L\rangle=\Delta J_x(\pi/2)$ and $\langle x,KL\rangle=\sqrt2\,\Delta J_x(\pi/4)$. Equivalently,

$$
\alpha=\sqrt2\,\Delta J_x(\pi/2),\qquad
\beta=(\alpha-4\Delta J_x(\pi/4))/\sqrt3 .
$$

This inversion assumes a real partner in $V$. The [sharp bound](SHARP_BOUND.md) extends to arbitrary complex common partners under identical site-power histories and a single signed eigenmode reversal. The limit is $1/\sqrt2$. Reversing a mixture of both chamber signs can give 1 on a loop.

## 6. Tests that could have failed

[Controls](BRIDGE_CONTROLS.md) preserve the parent compression and tetrahedral symmetry while changing the two peak squares from $(3/8,1/8)$ to $(1/8,3/8)$ or $(3/32,1/32)$. A native nonlinear test at $g=1$ rotates the return by $e^{-it/(\sqrt{96}-1)}$, introducing a linear onset. The proposed identification depends on the microscopic law. No spontaneous selector or universal clock follows.

Run the following with Python 3.10+, NumPy, SciPy, SymPy and Node from this directory. The first command exports both predictions and direct JS engine differences across eight loops for 257 times at each of two contact strengths. The other three reproduce the independent geometry, sharpness and counterexample checks.

    python -B trigram_bridge.py --csv signal.csv
    python -B contact_frame.py
    python -B sharp_bound.py
    python -B bridge_controls.py

## 7. The first interface

We launched the same outer-base pair beside an empty second cell, with port 0 and no contact force. Run `node bridge_pair.js`. These are sampled maxima from 129 equally spaced times on $[0,\pi/2]$, with the half-density grid as a check. Coupling is 1 except in the baseline. The two-time inversion error is the maximum Euclidean distance from $(1,0)$ over the eight source loops. Outside power includes all of the second cell and the component of the source orthogonal to $W,Z,S$. Power difference is per site. Parent difference uses the norm across both cells.

| Interface | Outside power | Site power difference | Parent difference | Source current error | Inversion error |
|---|---:|---:|---:|---:|---:|
| Coupling zero | <1e−14 | <1e−14 | <1e−14 | <1e−14 | <1e−14 |
| Uniform | 0.005965 | 0.000622 | <1e−14 | 0.015286 | 0.048260 |
| Resolved | 0.062005 | 0.001049 | 0.047714 | 0.115563 | 0.184329 |

The uniform interface annihilates the signed mode because it couples through quartet sums. It still changes the common field. With the resolved interface the signed difference propagates into parent amplitudes. The source signal is sensitive to both effects. These are numerical comparisons for one port and preparation. They do not establish a universal error bound.


## Rebuild the illustrated note

With ReportLab, Noto Serif and DejaVu Sans installed in the locations listed in `unification_report.py`, run the following after generating signal.csv.

    python unification_report.py signal.csv GFD-Unification.pdf

The [archived atlas](reference/gfd64/atlas.csv), [native transfer](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer), [Pascal selection](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/pascal-selection) and [two hidden signs](QUOTIENT.md) supply the conventions and reference data.
