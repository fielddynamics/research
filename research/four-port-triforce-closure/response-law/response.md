# A two-chamber response law for the Triforce bond

**Working hypothesis for Volume I, Chapters 5–6.** Which part of the proposed coupling can be measured without calibrating to Newton's constant? The answer depends on the observable. The construction below uses a passive wave junction, a particular choice of shared variables and a coherent readout. No measured value of gravity or electromagnetism enters the junction.

## 1. Let the shared interface see the middle tile

Use the 64 addresses $(a,b,c)$, central-zero digits and ordinary sum inner product of [the reflected bond calculation](https://github.com/fielddynamics/research/tree/main/research/four-port-triforce-closure). Let $P=\mathbf1\mathbf1^T/4$ on a single digit. Write the reflected matrix as

$$
 F=\tfrac19\begin{pmatrix}6&1&1&1\\1&4&2&2\\1&2&4&2\\1&2&2&4\end{pmatrix}.
$$

Make a physical assumption about spatial resolution. At fixed face $a$, the junction exchanges differences between tile averages over $c$. It is insensitive to a common displacement of all four tiles and cannot resolve differences inside a tile. This is the middle-level wiring also discussed in [Proof 31](https://github.com/fielddynamics/research/tree/main/proofs/hadamard-vortex-return). The bond supplies relative edge weights for a quadratic energy. With $q_A,q_B$ the boundary displacements of two chambers, put

$$
 K=I\otimes(I-F)\otimes P,\quad
 E_{\rm link}=\tfrac{\kappa}{2}(q_A-q_B)^T K(q_A-q_B),\quad\kappa>0.
$$

Indeed $y^T(I-F)y=\frac12\sum_{ij}F_{ij}(y_i-y_j)^2$. The graph is connected, so only constant tile values cost zero within the averaged variables. The uniform digit and the two types of contrast have stiffness $0,4/9,7/9$. Restrict to the 21 zero-mean patterns invariant under the simultaneous third-turn. On this space the range projector is $D_2=I\otimes(I-P)\otimes P$ restricted to the same space. The multiplicities are $17,2,2$ respectively. The four nonzero modes span stations 1, 4, 14 and 16 in the Chapter 6 order.

## 2. Scattering from the energy

Attach two identical semi-infinite wave leads, one per chamber, with scalar characteristic impedance $Z>0$. For harmonic time dependence $e^{i\omega t}$ let $a,b$ denote incident and outgoing displacement amplitudes on each lead. Then $q=a+b$ and the force supplied to the junction is $i\omega Z(a-b)$. Balance this against the derivative of the link energy. In the common channel the force is zero and $b_+=a_+$. In the difference channel $i\omega Z(a_--b_-)=2\kappa K(a_-+b_-)$, giving

$$
 S(x)=(ixI+K)^{-1}(ixI-K),\qquad x=\frac{\omega Z}{2\kappa}.
$$

For one-sided excitation the reflection is $R=(I+S)/2$, transmission $T=(I-S)/2$. Each eigenvalue of $S$ has unit modulus, so $R^*R+T^*T=I$ and $R^*T+T^*R=0$. The junction is passive and lossless. Take the low-frequency limit from $x>0$ before setting $x$ to zero.

$$
 S_0=I-2D_2,\qquad R_0=I-D_2,\qquad T_0=D_2.
$$

A free difference mode returns in phase. A stiff difference mode reverses sign. Single-sided reflection cancels the latter against the common return. Thus the response masks arise from boundary conditions once the exchanged variables have been chosen.

## 3. Which measurement gives 17/13?

The amplitude traces are $\operatorname{tr}R_0=17$ and $\operatorname{tr}S_0=13$. To read them as intensity slopes, use a weak coherent branch. At each station interfere the original signal with $e/2$ times its response $Y$ before applying the gain. At zero frequency both candidate responses are diagonal in the station basis. For a complete diagonal circuit with baseline intensity $\mathcal P$,

$$
 I_Y(e)=\mathcal P\prod_i|1+eY_{ii}/2|^2,\qquad
 I'_Y(0)=\mathcal P\operatorname{Re}\operatorname{tr}Y.
$$

Using the same baseline in both measurements gives $17/13$. Using a transparent difference reference gives $(17/13)\mathcal P$ as in [Proof 35](https://github.com/fielddynamics/research/tree/main/proofs/hadamard-gravity). The statement concerns first derivatives. With mixing, the same normalized slope holds for $|\det[M(I+eY/2)]|^2$ for invertible $M$, by multiplicativity. That measurement needs a complete matrix or its equivalent. A single pulse through a mixing circuit need not measure a determinant.

For direct power summed over unit inputs, $\operatorname{tr}(R_0^*R_0)/\operatorname{tr}(S_0^*S_0)=17/21$. The static stiffness trace itself is $22/9$. Equating the interferometric slope ratio to a gravitational coupling is still a physical postulate.

**Discriminating predictions.** At finite frequency each stiff mode has reflected power $x^2/(x^2+\lambda^2)$ and transmitted power $\lambda^2/(x^2+\lambda^2)$. The two half-power frequencies have ratio $7/4$ with multiplicity two each, independent of the common scale. A different connected four-tile graph can give the same low-frequency trace ratio. The two frequencies probe the bond weights. Moving the link to face or finest contrasts changes its rank $r$ and the signed ratio to $(21-r)/(21-2r)$, giving $20/19$ or $-5/11$. The geometry alone does not force the middle choice.

## 4. Gains from the three-level overlap

Separately model the reflected area map as a real amplitude transfer $M=F^{\otimes3}$ on the invariant contrast space. This assumption includes three levels and a fixed central digit in each. The map contracts amplitudes, so it describes a selected output or coarse observation. The lossless junction above alone cannot attenuate the total power on both leads. Combining it with this read requires specifying what happens to the other outputs.

The Walsh contrast block of $F$ is $(2I_3+\mathbf1\mathbf1^T)/9$, with diagonal $3/9$ and off-diagonal $1/9$. Its square has diagonal $11/81$ and off-diagonal $7/81$. A station is the normalized sum over three frequencies differing by a common nonzero field multiplier. If $k$ digits are nonzero, equal frequencies contribute the diagonal factor to the $k$th power and each of the other two contributes the off-diagonal factor to the $k$th power. Hence for a unit station $u_i$,

$$
 p_i^{\rm matched}=|u_i^TMu_i|^2=\frac{(3^k+2)^2}{81^k},\qquad
 p_i^{\rm total}=\|Mu_i\|^2=\frac{11^k+2\cdot7^k}{81^k}.
$$

| Nonzero digits | Stations | Matched intensity | Total intensity |
|---|---|---|---|
| 1 | 0, 1, 2 | 25/81 | 25/81 |
| 2 | 4, 5, 7, 8, 11, 14, 15, 16, 17 | 121/6561 | 219/6561 |
| 3 | 3, 6, 9, 10, 12, 13, 18, 19, 20 | 841/531441 | 2017/531441 |

There are $\binom3k3^{k-1}$ stations in each row. Support size and grade are different. Station 2 belongs to the finest grade yet has just one occupied digit. With filtering onto the intended station at every step, the product is

$$
 \mathcal P_{\rm matched}=(25/81)^3(121/6561)^9(841/531441)^9
 =4.51618\times10^{-43}.
$$

Its 21st root is 0.00962854. With all outputs collected separately the geometric mean of column powers is 0.01806360. For coherent mixing the squared determinant is $(5^{18}2^{30}/9^{48})^2$, with 21st root 0.00496671. The determinant follows by counting six bright contrasts and ten circulating factors per digit across the invariant tensor modes. None of these three means equals $\alpha\simeq0.00729735$. Inserting the filtered product in the proposed gravitational formula would overshoot the $\alpha^{21}$ tree value by about 338. No correction factor has been fitted.

## 5. What to test next

The depth choice and how matter reads the output are independent questions. A two-port test can compare the common excitation with opposite excitation. Under an equal middle-tile displacement there is no transmitted signal. A zero-mean middle pattern gives complete transfer at low frequency. A difference internal to a tile with zero tile mean is invisible to the link. For an independent gain test, send stations 2 and 3 separately. They share a grade but predict different output intensities. These tests can reject the proposed resolution or readout without using measured gravity.

Run `python response.py` with SymPy to verify the algebra and generate `gains.csv`. The frequency triples use digits 0, 1, 2, 3 for the four field elements in the Chapter 6 convention.
