# Can repeated settlement equalize 21 channels?

**There is an obstruction for every sequence of lossless intermediate operations that respects trigram exchange.** The seven odd and fourteen even contrasts have different geometric mean power gains per recorded step. Repetition increases that mismatch. An externally calibrated cycle can equalize the gains if it mixes the two sectors.

## What counts as a step?

Use the [orientation frame](GRAVITY_UNITS.md) $Q$ of 21 orthonormal contrasts in the threefold-invariant I Ching register. Use the resolved periodic Hamiltonian $H$ at unit coupling and zero crystal momentum. This calculation uses the linear response about vacuum. One recorded step takes one time unit,

$$K=Q^T[e^{-iH}]_{A_1,B_0}Q.$$

For the repeated test, retain only those output amplitudes, act on them by a unitary $U_j$, and relaunch in the original input coordinates. This operation discards power outside the registration. The resulting map is $M_n=KU_{n-1}K\cdots U_1K$. These repeated identical steps are a candidate settlement rule. The engine's unobserved, lossless evolution for the same duration gives the distinct map $Q^T[e^{-inH}]_{A_1,B_0}Q$ at the final read. Neither model describes a new self-similar Hamiltonian at every depth.

For any nonzero transfer $M$, let $m=\|M\|_F^2/21$ and $R=|\det M|^2/m^{21}$. Equal singular gains require $R=1$. The determinant of a repeated transfer has squared magnitude $|\det K|^{2n}$ independent of all intervening unitaries. The audit uses this product rather than directly computing determinants of very ill-conditioned matrix powers.

## Exchange and the alternating line

Exchanging lower and upper trigrams swaps tetrahedral labels 1 and 2. This exchange $J$ commutes with the Hamiltonian when also applied to the polar coordinates. The threefold-invariant register has seven dependent triples and one singleton fixed by exchange, plus seven pairs of exchanged triples. Removing the common even direction leaves 14 even and seven odd dimensions. Thus $K=K_+\oplus K_-$ in exchange coordinates. The [orientation gates and symplectic Walsh transform](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/ORIENTATION_CHARACTER_AND_SEED_DUAL.md) preserve this split.

For $d_+=14$ and $d_-=7$, write $p_\pm=|\det K_\pm|^{2/d_\pm}$. The geometric mean power in each sector after $n$ steps is $p_\pm^n$. Applying the arithmetic–geometric mean inequality separately yields

$$
R(M_n)\le
\frac{(p_-^7p_+^{14})^n}
{\left[(7p_-^n+14p_+^n)/21\right]^{21}} .
$$

The measured gains are $p_-=0.0013097912$ and $p_+=0.0008245511$. Unequal values force the bound strictly below one at every positive depth, tending to zero. This conclusion holds even with different exchange-preserving unitaries chosen at each step.

There is a stronger bound for any sequence preserving the signed Yang Hui line $s=Q^T\chi/\sqrt{24}$, whether or not it preserves exchange. The full Hamiltonian closes on four copies of $\chi$, one per chamber. Hermiticity then makes $s$ a reducing line of $K$, with gain $p_s=|s^TKs|^2=0.0805073991$. Replace the sector dimensions by 1 and 20 and the gains by $p_s$ and $(|\det K|^2/p_s)^{1/20}$ in the same bound.

## How large is the mismatch?

All entries below are $\log_{10}R$. Equal transmission would give zero. The orientation cycle applies marks 1 through 7 between successive steps. The Walsh test uses the same symplectic Walsh transform each time.

| Steps | Repeated | Orientation cycle | Walsh | Exchange bound | Signed-line bound | Free motion |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | −30.47 | −30.47 | −30.47 | −0.23 | −14.21 | −30.47 |
| 2 | −68.20 | −65.32 | −62.73 | −0.93 | −53.00 | −18.32 |
| 4 | −146.86 | −140.46 | −132.24 | −3.73 | −133.73 | −12.23 |
| 8 | −306.47 | −295.83 | −280.44 | −12.93 | −295.23 | −10.95 |

Free motion permits returns from discarded directions and is outside the hypotheses of both bounds. The free-motion column is a sample, with no all-time exclusion inferred.

## A positive control and the gravitational interpretation

For $K=L\Sigma V^\dagger$, choose $U=VPL^\dagger$ where $P$ cycles the 21 singular axes. Then $(UK)^{21}=V(P\Sigma)^{21}V^\dagger=(\prod_i\Sigma_{ii})I$. Each direction receives equal power $|\det K|^2$, about $4.44\times10^{-64}$, after 21 steps. Omitting the final unitary preserves those gains. This switch uses the measured singular axes and breaks exchange symmetry. No native law deriving this control or setting its gain to the electromagnetic reference has been identified. This test provides no absolute Newton constant.

## Certificate

Run **OPENBLAS_NUM_THREADS=1 python -B equalize16.py**. The code checks exchange, all mark operations, the signed invariant block, direct exponentiation, the two bounds and the calibrated control. The three gain intervals are certified with integer arithmetic.

Use unnormalized integer frames $D$ for each sector and the signed line. For $D^T[e^{-iH}]_{A_1,B_0}D$ the degree-84 Taylor sum has a common denominator $36^{84}84!$. Its tail in operator norm is below $10^{-16}$ since $\|H\|\le17$ and $\|D\|^2\le24$. Round its real representation to entries in multiples of $10^{-13}$, giving total operator error below $3\times10^{-12}$. An approximate inverse with norm below $10^7$ and residual below $10^{-6}$ is checked in integers. The relative change in each singular value is bounded by $10^{-4}$. The real determinant gives the squared complex determinant, with the squared Gram determinant divided out for normalization. Allowing for the error proves $0.001309<p_-<0.001311$, $0.000824<p_+<0.000826$ and $0.08048<p_s<0.08053$.
