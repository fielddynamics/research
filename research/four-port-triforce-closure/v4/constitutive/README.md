# Testing a two-state constitutive law in the v4 engine

**Chapter 6 to Chapter 7.** The numbers 13, 17 and 21 occur twice. They are signed local traces at three field strengths. At the transition alone they also occur, in reverse order, as the ranks of the full transfer before any step, after one step and after two steps. The first two rank losses are geometric consequences of the projector and the routing. Neither result identifies a measured gravitational coupling.

| Test | Result for the specified central-zero v4 model |
|---|---|
| Local signed response | $13+8x/(1+x)$ |
| Full one-step trace | $37/243$ at every field strength |
| Full transition ranks | $21,17,13,10,9,9,\ldots$ |
| Green-function ratio with fixed parity read | Strictly below $17/13$ on the entire physical interval |

See [the separate gauge, flag and continuous-time audit](audit.md), the [preceding response law](../../response-law/), and the [diagonal highlight equation](../../highlight/).

## 1. From binary occupancy to amplitude

Let $\mu$ be the occupied fraction of one of two states. With positive total rate, the equation

$$
\dot\mu=k_+(1-\mu)-k_-\mu
$$

relaxes to $\mu=k_+/(k_++k_-)$. Put $x=k_+/k_-$, with the endpoint interpreted by continuity. The two-state Hadamard transform gives

$$
\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}
\begin{pmatrix}\mu\\1-\mu\end{pmatrix}
=\frac1{\sqrt2}\begin{pmatrix}1\\z\end{pmatrix},\qquad
z=2\mu-1=\frac{x-1}{x+1}=\tanh\!\left(\frac{\log x}{2}\right).
$$

Interchanging the states sends $x$ to $1/x$ and $z$ to $-z$. Identifying this ratio with the physical acceleration $g/a_0$ requires a rate law. Exchange symmetry alone also allows $\mu=x^n/(1+x^n)$ for $n>0$, with the same three limiting counts. No assumption about universal behaviour of binary rings is needed.

On the 21 contrast stations define $D=D_2$, $E=I-D=D_1+D_3$ and $S=R_1R_2=I-2D$. The middle-grade projector has rank four. The proposed **mean amplitude** is

$$
R(x)=\mu I+(1-\mu)S=E+zD.
$$

This is also the expected amplitude if an independent binary switch chooses $I$ or $S$ with those probabilities. It is a modelling choice to propagate that amplitude. Random selection of lossless maps preserves power in each realization. The squared norm of their mean can decrease. In the mean model $I-R^*R=(1-z^2)D$.

## 2. Signed trace, power and a single torsion input

Seventeen directions keep amplitude one. Four acquire amplitude $z$. Consequently

$$
\boxed{\operatorname{tr}R=17+4z=13+8\mu},\qquad
\operatorname{tr}(R^*R)=17+4z^2.
$$

| $x$ | $\mu$ | $R$ | Signed trace | Sum of output powers |
|---|---:|---|---:|---:|
| 0 | 0 | $S$ | 13 | 21 |
| 1 | 1/2 | $E$ | 17 | 17 |
| Strong-field limit | 1 | $I$ | 21 | 21 |

The signed trace curve obeys $f(x)+f(1/x)=34$. Its slope with respect to $\log x$ at $x=1$ is 2, or $2n$ for the alternative family. Measuring a slope could distinguish these laws while the endpoint counts cannot. The ratio $17/13$ here compares two field settings.

For the signed [torsion line](../../torsion-line/), only station 14 is in the middle grade. Thus $R v=v+(z-1)e_{14}$, and the local matched amplitude is $v^T Rv/(v^Tv)=(4+z)/5$. This single amplitude differs from the trace over all stations.

## 3. Two ways to recover the response after routing

Keep the Chapter 6 shift $C$ and closed tensor $M=F^{\otimes3}|_V$ fixed. Replace the parity factor once, so $T_z=CR(x)M$, with no extra factor of $S$. Since $MD=DM$, the strong-field reference $A=CM$ gives

$$
 T_z=A(E+zD),\qquad T_{-1}=CSM,\qquad T_0=CE M,\qquad T_{+1}=CM.
$$

Here subscripts denote bias, so $T_0$ means $x=1$. A test with reference outputs can read the signed trace exactly without inverting a large matrix. Send each unit station $e_i$ through the reference and the test engine. Compare the signed amplitudes with the same input and relative phase.

$$
 \sum_{i=0}^{20}\frac{\langle Ae_i,T_z e_i\rangle}{\|Ae_i\|^2}
 =\operatorname{tr}(A^{-1}T_z)=17+4z .
$$

This works because each test column is a scalar multiple of its reference column. The raw one-step trace is constant. Two-step loops, however, detect the sign. The exact traces are

$$
 \operatorname{tr}T_z=\frac{37}{243},\qquad
 \operatorname{tr}(T_z^2)=\frac{13577+32886z}{531441}.
$$

Expansion gives no quadratic term since $DAD=0$. The two-step result determines $z$ from the model coefficients. At $x=0,1,\infty$ its numerator is respectively $-19309,13577,46463$. This is a model-dependent inference of the local response.

## 4. Rank theorem for the full transition

The reference $A$ is invertible and $\det T_z=z^4\det A$. All finite powers have rank 21 for $z\ne0$. At $z=0$, the four blocked inputs are $J=\{1,4,14,16\}$, and their shifted set is $J+1=\{2,5,15,17\}$. The sets are disjoint.

Since $M$ is invertible and preserves both grade blocks,

$$
 \ker T_0=\operatorname{im}D,\qquad
 \operatorname{im}T_0=C\operatorname{im}E=(C\operatorname{im}D)^\perp.
$$

Disjoint support gives $\ker T_0\subset\operatorname{im}T_0$. Applying rank-nullity once more,

$$
 \boxed{\operatorname{rank}I=21,\quad\operatorname{rank}T_0=17,\quad
 \operatorname{rank}T_0^2=17-4=13.}
$$

This part holds for any invertible bond preserving both blocks and the same disjoint routing. Direct rational ranks for the stated bond then give 10, 9, 9 at steps 3, 4, 5. Once consecutive ranks agree the image is stable. The successive losses $4,4,3,1,0$ count the zero-eigenvalue Jordan chains of length at least 1, 2, 3, 4, 5. Their lengths are $4,3,3,2$. The other nine directions still attenuate because $\|T_z\|_2\le5/9$ on the physical interval. Rank counts surviving independent directions, without measuring their returned power. In particular a rank ratio of $17/13$ is not a derivation of a stiffness ratio.

## 5. Can field weighting restore the Green trace identity?

Use the same fixed even and signed probes as in the highlight test. Put $G_z=(I-T_z)^{-1}$, $a=\operatorname{tr}(EG_z)$ and $b=\operatorname{tr}(DG_z)$. The norm bound ensures existence. Then

$$
 \frac{\operatorname{tr}(E G_z)}{\operatorname{tr}(S G_z)}
 =\frac{a}{a-b}=\frac{17}{13}
 \quad\Longleftrightarrow\quad 4a-17b=0
$$

where the denominator is nonzero. Replacing the probe as well as the dynamics gives a different ratio $a/(a+zb)$, reported separately.

**Exact interval check.** Write $D=LL^T$ with four unit station columns. Define $G_0=(I-AE)^{-1}$, $B=G_0AL$ and $H=I_4-zL^TB$. The rank-four inverse formula gives

$$
 G_z=G_0+zBH^{-1}L^TG_0.
$$

The determinant lemma makes $\det H$ nonzero on $[-1,1]$. For $Y=E,D$ compute

$$
 N_Y=(\det H)\operatorname{tr}(YG_0)+z\operatorname{tr}(\operatorname{adj}(H)L^TG_0YB).
$$

These are polynomials of degree at most four. The [exact coefficients](results.txt) for $4N_E-17N_D$ and $N_E-N_D$ are listed in descending order after removing positive common factors. In each case the constant exceeds the sum of the absolute values of all other coefficients. Both polynomials are strictly positive on the whole interval, giving

$$
 \boxed{\frac{17}{13}-\frac{a}{a-b}
 =\frac{4N_E-17N_D}{13(N_E-N_D)}>0.}
$$

The script independently counts roots and compares the reduced traces with direct inversions. This obstruction holds at fixed bond duration one. The test does not rule out changing the kernel, the routing or the observable.

| Field ratio | Fixed-probe ratio | Rank after 21 steps | Fraction of surviving intensity in the initial torsion direction |
|---|---:|---:|---:|
| 0 | 1.3009090090 | 21 | 0.0003498295 |
| 1 | 1.3033838774 | 9 | 0.0038389949 |
| Strong-field limit | 1.3060223281 | 21 | 0.0057749840 |

## Reproduce

Run with Python 3 and SymPy from this directory, keeping assertions enabled.

```sh
python test_law.py > results.txt
python verify_v4.py > audit-results.txt
```

[The constitutive check](test_law.py) imports [the existing model](../model.py) and regenerates [the field sweep](response.csv). In the CSV, `oo` is the strong-field limit. The two means are $a/17,b/4$. The two ratios use the fixed parity probe and the variable response probe respectively. The intensity columns use $|v^TT_z^{21}v|^2/\|v\|^4$ and $\|T_z^{21}v\|^2/\|v\|^2$, followed by their quotient. The [standalone audit](verify_v4.py) checks the gauge, flag and bond generator in [the accompanying note](audit.md).
