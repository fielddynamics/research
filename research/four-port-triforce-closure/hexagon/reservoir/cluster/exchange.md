# Chamber exchange and stationary response

Run `python exchange.py` with the dependencies of [singer.py](singer.py). See [64 cases](exchange.csv), [canonical weights](exchange_weights.csv) and [checks](exchange.txt). This is a mathematical extension of the [stationary criterion](singer.md). The additional statements below have no claim of Lean coverage.

## An exact obstruction before any numerical search

Use the real station coordinates of [model.py](model.py), $T=YM$, $Y=CS$, and $M$ the restriction of the reflected three-level tensor. Let $L=[e_0,e_7,e_{14}]$, $P_0=L(I_3-\mathbf1\mathbf1^T/3)L^T$ and $P=\mathrm{diag}(P_0,0)$. Denote the two-chamber step by $O$ and chamber exchange by $J$. Reversibility $JOJ=O^T$ forces the lower diagonal block to be $T^T$, reversing the order of **all** factors. It also forces both off-diagonal blocks to be symmetric.

**Theorem.** For this $T,P$, every exchange-reversible orthogonal completion with full-rank orbit average $G$ fails $G^2=\eta G$.

**Proof.** Direct rational multiplication gives $\mathrm{tr}(P_0 T)=0$ and $\mathrm{tr}(T)=37/243$. For every matrix commuting with $O$, its trace pairing with $P$ equals that with $G$ by cyclicity and Cesàro averaging. In particular
$$
\mathrm{tr}(GO)=\mathrm{tr}(PO)=0,\qquad
\mathrm{tr}(O)=74/243.
$$
A full-rank solution of $G^2=\eta G$ with trace two in dimension 42 would be $I/21$. It would have $\mathrm{tr}(GO)=74/5103$, a contradiction. This argument uses neither numerical ranks nor an assumed simple spectrum. For rank $r<42$, flatness would require $G=(2/r)\Pi$ and $\mathrm{tr}(\Pi O)=0$ on its invariant support. Any successful completion must hide modes whose total step trace is $74/243$. This necessary condition does not guarantee existence.

## Scope of the sign search

For this invertible strict contraction, write $O=\left(\begin{smallmatrix}T&B\\C_0&T^T\end{smallmatrix}\right)$. Then $C_0^2=I-M^2$, so $C_0$ commutes with $M$ by positive functional calculus. Put $D=\sqrt{I-M^2}$. All solutions have
$$
C_0=-KD,\qquad B=YKD Y^T,\qquad
K=K^T,\quad K^2=I,\quad KM=MK .
$$
Indeed $K=-C_0D^{-1}$ and the cross equation $TC_0+BT=0$ determines $B$. Substitution verifies orthogonality. On each repeated eigenspace $K$ may reflect about an arbitrary subspace. Scalar signs cover only the cases $K_i=\pm I$. A simultaneous global sign reversal conjugates the step by $\mathrm{diag}(I,-I)$ and preserves the read.

In decreasing order of singular value the blocks are $5/9,25/81,125/729,4/81,20/729,8/729$ with dimensions $3,3,1,6,6,2$. The sign strings refer to $B$. The all-positive exchange completion differs from the earlier dilation with lower diagonal block $-T^T$.

## Response and numerical checks

Compute $G$ by grouping equal phases in the complex Schur basis. This implements the infinite-time formula in floating point. An independent average over $2^{23}$ steps by power doubling differs by $6.61\times10^{-6}$ or less in Frobenius norm for the positive choice. The numerical rank threshold is $10^{-10}$. The trace obstruction above is exact.

For eigenvalues $w_i$ of $G$, the relevant distribution assigns probability $w_i/2$ to $r_i=w_i/\eta$, where $\eta=\sum_i w_i^2/2$. Uniform averaging over nonzero eigenvalues changes the optimization. The code compares
$$
b(1)=1-\tfrac12\mathrm{tr}\big[P(I+G/\eta)^{-1}\big]
=1-\tfrac12\sum_i\frac{w_i}{1+r_i},\qquad
\tfrac12-b(1)=\tfrac18\sum_i w_i\frac{(r_i-1)^2}{1+r_i}.
$$

| Completion | $b(1)$ | Gap | $b'(1)$ |
|---|---:|---:|---:|
| Exchange, all positive | 0.467683 | 0.032317 | 0.230777 |
| Best scalar signs `+---++` or inverse | 0.486356 | 0.013644 | 0.240748 |
| Earlier output transport, without exchange constraint | 0.487698 | 0.012302 | 0.242110 |
| AQUAL target | 0.500000 | 0 | 0.250000 |

For the all-positive case $\eta=0.07009315436$ and $\|G^2-\eta G\|_F=0.01360624028$. The primary objective was the response gap, not minimization of the matrix residual. Neither the test nor the trace theorem classifies all lower-rank choices. A symmetry commuting with $O$ would need to constrain the probe or its orbit average as well before irreducibility could imply flatness.

## Conventions for the monograph

* On the unit cube the two parity tetrahedra intersect in a regular octahedron. A planar hexagon requires a separate registration of two centred triangular faces by a half turn. The [area calculation](../../hex-boundary/) and the [reflected area lift](duality.md) make distinct assumptions.
* For the integer station column $v=e_7+e_{14}-e_9-e_{15}-e_{18}$, the support is the difference set. The determinant of $[v,Cv,\ldots,C^{20}v]$ is $-2^{19}$. With raw Walsh columns $U$, the centred indicator is $Uv/8$, so in the orthonormal basis $U/\sqrt{192}$ its coordinates are $\sqrt3\,v$. A determinant in that basis changes by $(\sqrt3)^{21}$.
* The [swap calculation](README.md) uses $Q=\sum\gamma_{ij}(\tau_{ij}-I)$ on populations. Its lift to density matrices uses $\sum\gamma_{ij}(\tau_{ij}\rho\tau_{ij}^\dagger-\rho)$. The latter restricts to $Q$ on diagonal populations. A discrete convex combination of swaps need not agree with the jump semigroup on coherences.
* With the fixed ordered adjacent read $(y_{k+1},y_k)$ and the seed $(0,1,1)$ only $k=0$ gives $13,17,21,13$. The six rows are in the transcript. A simultaneous zero has no ratio.
* Two independent standard real normals give unit exponential half-square energy. Two independent circular complex normals with equal variance give normalized gamma shape two, rate two, by adding two independent exponentials and dividing by two. The latter doubles the minimum relative entropy at fixed normalized mean.
* For $x>0$, $\mathcal P=13+8x/(1+x)$ obeys $d\mathcal P/d\ln x=(\mathcal P-13)(21-\mathcal P)/8$ by direct differentiation. Replacing $x$ by $1/x$ gives $34-\mathcal P$. This is load dependence, not a time evolution.
* With $x=|\nabla\Phi|/a_0$, $F(x^2)=x^2-2x+2\ln(1+x)=2x^3/3+O(x^4)$. The positive field density $a_0^2F/(8\pi G_{\rm N})$ has leading term $|\nabla\Phi|^3/(12\pi G_{\rm N}a_0)$. Under spatial dilation the cubic gradient factor cancels the three-dimensional volume factor on correspondingly scaled domains. Varying with matter term $+\rho\Phi$ gives $\nabla\cdot(|\nabla\Phi|\nabla\Phi)=4\pi G_{\rm N}a_0\rho$ in this limit. For an isolated finite spherical source, $r^2g^2\to G_{\rm N}Ma_0$ and $g=v^2/r$ imply $v_\infty^4=G_{\rm N}Ma_0$. This uses the asymptotic flux, without assuming finite total energy at infinity.
