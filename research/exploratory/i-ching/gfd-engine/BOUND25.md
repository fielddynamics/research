# Stationary circulation on the open diamond

**An isolated core can sustain both winding and through-flow.** At frequency 30 the infinite vacuum lattice has a localized solution with all twelve TIME currents negative, winding −5 and equal positive A → Origin → B currents. The direct A → B current is negative. Conjugating the spatial profile reverses all currents at unchanged power.

The [cropped release](THROAT25.md) discards the neighboring amplitudes and rescales the core. Here frequency is the input. All cell amplitudes, including the tail, solve the unforced equations. The power differs from the matched rotor power. Existence does not establish formation or dynamical stability.

## Open balls

Run `OPENBLAS_NUM_THREADS=1 python -B bound25.py` with assertions enabled. The script starts each solve from site zero of the [periodic carrier](VORTEX17.md) surrounded by zeros. It evaluates the full complex stationary residual, including the three phase equations omitted during iteration. At depths 1, 3 and 5 the Euclidean residual is below $10^{-11}$. These are depth-5 measurements in engine units.

| Quantity | μ = 10 | μ = 30 |
|---|---:|---:|
| Total power | 4.93838471 | 5.63055390 |
| Central power | 4.93593267 | 5.63053153 |
| Shell 1 power | 0.00245202 | 0.0000223718 |
| Shell 5 power | 1.62e−24 | 3.71e−37 |
| A → O and O → B each | 2.79300748e−5 | 5.96823635e−8 |
| Direct A → B | 3.27817229e−4 | −7.67431859e−6 |
| A → neighbors | −3.55747304e−4 | 7.61463622e−6 |
| B → neighbors | 3.55747304e−4 | −7.61463622e−6 |
| TIME sum | −0.08891088 | −0.00304981 |

The total power, inlet, direct current and TIME sum each change by less than $10^{-11}$ between depths 3 and 5. At every interior shell cut the signed sum of crossing currents has magnitude below $10^{-13}$. The chambers exchange current with neighbors even when their **combined** outward flux vanishes.

At stationarity all densities are constant. Every region has zero net full-field flux by continuity. The [projected source](LAW25.md) concerns perturbations of a nonzero real carrier. On vacuum the reference field is zero, so that projection vanishes identically. Adding this profile to a real carrier would change the contact forces. These currents alone imply no projected source there and no acceleration law.

## Fixed point

Write the three active pairs (70,118), (75,91), (77,109) as $x_{j,±}=u_j±b_j e_j$ with $e_j=ω^j$, $ω=\exp(2πi/3)$ and real positive $b_j$. Call the remaining coordinates $w$. For each pair the internal hopping block has diagonal 1 and off-diagonal −2. Let $C_+$ and $C_-$ be the half sum and half difference of the two rows acting **only** on $w$. The updates for one pair are

$$
f=μ-3-\operatorname{Re}(\bar e C_-)/b,\quad
r=f/(1+f),\quad
u'=C_+/(μ+1-f),\quad b'=\sqrt{r^2-|u'|^2}.
$$

On ordinary coordinates use $w'=[Hx+f(x)x]_w/μ$ with the native contact shift. At a fixed point these equations enforce the entire symmetric equation and the real part of the antisymmetric equation along $e$. Cyclically permute labels 1,2,3 and rotate the spatial axes and polar Origin coordinates in the same order. The native matrices and pairs are invariant. The script checks this on a ball containing every local bond type. Restrict to $x_{g i}=ωx_i$ under this permutation. Then $u_j=e_j u_0$ and all $b_j$ agree. The three missing imaginary residuals in the local phases coincide. Their weighted sum vanishes since $\operatorname{Im} x^† F(x)=0$ for the stationary residual $F$ on a square-summable field. Hence all vanish.

## Infinite-volume check at μ = 30

The certificate uses an exactly cyclic center supported through depth 5, zero outside. Each coordinate is $(c+dω)/M$ with integer coefficients and $M=10^{20}$. Floating point proposes the center. The checks use integers and rational arithmetic with $36H$ integral from the native tables. Depth 6 includes every nonzero updated coordinate.

Use the maximum of $|w_i|, |u_j|/2.75, 10|b_j|$ as norm. Take the closed ball of radius $10^{-12}$ about the center in the cyclic bounded sequences. The following estimates apply throughout.

* At the center $|w_i|<0.07$, $|u|<10^{-4}$, $0.963<b<0.965$ and $26.5<f<27$ for active pairs. On ordinary pairs floor $Mr$ by integer square root. Each coefficient of $w'-w$ with this radius has magnitude below $10^{-14}$. The radius rounding changes the update by less than $1/M$ since $r<0.071$. Exact fractions verify $|u'-u|<10^{-14}$ and $|(b')^2-b^2|<10^{-15}$. Thus the center moves by less than $3×10^{-14}$ in the weighted norm.
* A unit input variation moves any active entry by at most 2.85. The absolute row sum of $H$ with weight 3 on active columns is at most 24. Outside the checked neighborhood the ordinary bound is 17. The ordinary contact force has Lipschitz constant below 0.25 because $r<0.071$, $|x_i|<0.071$ and $|δr|≤1$. Thus the ordinary update has bound $24.25/30$.
* Each $C_±$ has row sum at most 7. With $b>0.96$, $|C_-|≤7×0.071$ and $|δb|≤0.1$, the bound for $|δf|$ is 7.4. Hence $26<f<27.5$ and $|δr|≤7.4/27^2$. The denominator of $u'$ exceeds 3.5. The center check and the bound on $δC_+$ imply $|u'|<0.001$, giving $|δu'|≤(7+0.001×7.4)/3.5<2.01$. Then $b'>0.96$ and $|δb'|≤(7.4/27^2+0.001×2.01)/0.96<0.014$.
* The weighted Lipschitz constant is below 0.88. With the center defect this maps the ball into itself. Each iteration from the center adds at most one shell of support and the error decays geometrically. Shell counts grow at most polynomially, so the unique fixed point in this ball decays exponentially and is square summable. This justifies the phase identity above. The same bounds apply to open truncations at depths at least 5.

For the current checks $\operatorname{Im}(\bar x_i x_j)=\sqrt{3}(c_i d_j-d_i c_j)/(2M^2)$. At the center both throat currents exceed $\sqrt3×10^{-8}$ and the direct one is below $-\sqrt3×10^{-6}$. Coordinates move by less than $3×10^{-12}$ and remain below one in modulus. A current changes by at most $12×10^{-12}$ times the absolute sum of its hopping block, 32 for either throat and at most $64×17$ for the direct links. Hence the exact inlet and outlet exceed $10^{-8}$ and the direct current is below $-10^{-6}$. All twelve TIME hopping entries and imaginary products are strictly negative with the latter below $-\sqrt3×10^{-5}/2$ at the center. The imaginary coordinates stay off zero. Five positive-to-negative crossings along the clockwise principal increments give winding −5. This certificate covers μ = 30 only. The μ = 10 results are numerical.
