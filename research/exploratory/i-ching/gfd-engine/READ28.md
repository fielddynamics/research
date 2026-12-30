# Can one scalar Origin recover all 21 inputs?

**Yes, with a suitable five-unit ring.** For the 64-tile chamber launch used in [Study 27](CHANNEL27.md), one scalar Origin resolves four complex amplitudes at Γ and at most twenty in a three-unit ring. A five-unit ring is minimal under the cyclic wiring rule below.

The [free-read study](https://github.com/fielddynamics/research/blob/main/research/gravity/free-read/README.md) equips each cell with 36 coordinates and distributes the input over four chambers. Its neighbor can see all 21 amplitudes in three units. Here each cell has 132 coordinates. We place the entire [Walsh frame](singer27.py) $Q$ in chamber B0 of unit zero. The change of placement matters because a permutation that flips a launch can leave the detector fixed.

## A hidden pair

Each unit contains two cells. Connect port $p$ of the first cell in unit $j$ to the second cell in unit $j+d_p$ modulo $N$, using the full reciprocal resolved bond at unit hopping. Use free linear evolution, zero contact strength and no intermediate interventions. Let $X$ embed $Q$ at the launch and $e$ select a single scalar Origin. The record for input $a$ is

$$y(t)=e^T\exp(-itH_N)Xa.$$

For $d=(0,0,1,-1)$ modulo three, swapping labels 0 and 1 leaves every scalar Origin and the Hamiltonian fixed. The signed launch $\chi$ changes sign. Since $\sqrt{192}(Q_9-Q_{18})=4\chi$ in zero-based order, the two finest-grade columns give identical scalar records everywhere, at every time.

Take all input entries equal to one except for entries 9 and 18. Set those to $(2,1)$ in one launch and $((3+i)/2,(3-i)/2)$ in another. Divide both vectors by $\sqrt{24}$. Their norms, grade powers and scalar histories agree. Their products $\prod_j |a_j|^2$ differ by a factor of $25/16$. Even a noiseless phase reference cannot distinguish these launches from those scalar records.

## Exact dimension of the record

For the first cell's scalar Origin the following ranks apply to continuous complex records. The last columns give numerical condition numbers on the visible subspace for 21 times $m\Delta$, $1\le m\le21$. A rank below 21 implies infinite condition number for full recovery.

| Units and offsets | Observed unit | Rank | Independent derivative orders | Δ = 1 | Δ = π/2 | Δ = π |
|---|---|---:|---|---:|---:|---:|
| Γ, all zero | 0 | 4 | 1–4 | 5.90 | 3.49 | 4.67 |
| 3, (0,0,1,−1) | 0 | 14 | 1–14 | 2212 | 1207 | 1174 |
| 3, (0,0,1,−1) | 1 | 20 | 5–24 | 4149 | 755 | 2362 |
| 5, (1,2,−2,−1) | 1 | 21 | 5–25 | 2108 | 1066 | 976 |

The second cell's scalar has the same continuous ranks. Both nonzero units in the three-unit example and all four nonzero units in the five-unit example attain the listed neighbor ranks.

The code verifies the action of all 24 label permutations on the local Hamiltonian and the four bond matrices, including the polar action on the Origin triplet. At Γ average the input over all 24 permutations. On the three-unit ring average over the swap $L=(0\,1)$. At the source the swap $R=(2\,3)$ combined with reflection $j\mapsto-j$ also fixes the detector. Integer elimination gives ranks 4, 20 and 14 for the three averages on $\sqrt{192}Q$. These give upper bounds since every observation factors through the corresponding average.

For lower bounds take the integer derivative rows $e^T(36H_N)^k\sqrt{192}X$ modulo 1009 and 1013. Both primes witness nonzero minors of the stated sizes. The ranks therefore hold exactly over the complex numbers. The Fourier calculation independently checks each block against [mass_audit.py](mass_audit.py) at wave vector $\ell\pi T^Td/(2N)$ for character $\ell$, using the displayed zero-sum representatives of $d$.

For the tabulated detectors, every positive **algebraic** spacing gives the exact rank in the table. Choose columns witnessing the derivative minor of rank $r$ and the first $r$ sample times. Near zero spacing the first nonzero determinant coefficient contains the derivative minor times a Vandermonde determinant on $1,\ldots,r$, multiplied by nonzero factors from the starting order and factorials. The derivative orders are consecutive. The sample minor is thus a nonzero exponential polynomial with algebraic coefficients and exponents since $H_N$ is rational symmetric. After grouping equal exponents, Lindemann–Weierstrass excludes a zero at any nonzero algebraic spacing. The two spacings involving π have numerical checks only.

## Why five is minimal

Any repeated offset allows an odd swap fixing all scalar detectors and hiding $\chi$. This covers every layout with fewer than four units. For four distinct offsets modulo four, identify each port with its residue $d$. For a first-cell detector the odd port cycle $d\mapsto d+1$ accompanied by shifting only the second cells forward by one fixes the launch cell and detector. For a second-cell detector at unit $j$, reflect first-cell indices $u\mapsto-u$, second-cell indices $v\mapsto2j-v$ and ports $d\mapsto2j-d$. The port action is a transposition, again hiding $\chi$. The five-unit example attains 21. This minimum assumes a single scalar detector, identical unit couplings and one offset per port.

## Which determinant?

The determinant of the 21 sampled rows measures sensitivity to the input amplitudes. Its squared magnitude is exactly zero in the first three examples. In the five-unit example its base-ten logarithm is −88.737, −83.196 and −75.363 in the three clock columns. Changing only the clock changes that value. The [simultaneous chamber transfer](TREE28.md) has a different determinant, already nonzero at Γ at time one. Recovering $a$ permits an external calculation of its power product. Neither the sampling volume nor that calculation demonstrates multiplication by the receiver itself. These results assume known dynamics, coherent complex sampling and negligible measurement disturbance.

Run `OPENBLAS_NUM_THREADS=1 python -B read28.py` for the exact checks and sample spectra.
