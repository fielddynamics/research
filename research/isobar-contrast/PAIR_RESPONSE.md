# What the odd elements reveal about the Sierpiński walk

**Research note · AME2020 · Exploratory model and conditional bounds**

Adding a proton pair after Sn-132 or Pb-208 usually reduces the measured two-neutron gap. How much of that change occurs when the first proton arrives? At seven of the first eight pair positions across the two regions, **the first proton accounts for less than three eighths of the drop**. This rules out an exact description of the tabulated values by a simple positive quadratic cost for opposite pulses on a four-child block. The result holds for any overall energy scale and any sequence of pair amplitudes.

A different rule using a separate odd-proton contribution describes those first steps to 43 keV mean absolute error. The data helped select that rule. Its accuracy deteriorates farther from the two starting nuclei.

![Measured gap losses and odd-proton offsets at heavy neutron closures](pair-response.png)

[Counting the walk](SIERPINSKI_COUNTS.md) · [Previous even-element comparison](WALK_TRANSFER.md) · [Python verifier](verify_pair_response.py) · [Numerical results](pair-response.json)

## Measuring the first proton separately

Use total binding $B$ and even neutron number $N$. Define

$$
D(Z,N)=2B(Z,N)-B(Z,N-2)-B(Z,N+2).
$$

This gap includes pairing and collective effects. Interpreting it as a single-particle spacing would require additional physics. For an odd proton count $Z$, abbreviate the three consecutive gaps at fixed $N$ by $D_-,D_0,D_+$. Let

$$
\Delta=D_--D_+,\qquad O=D_0-\frac{D_-+D_+}{2}.
$$

The two successive losses are $\Delta/2-O$ and $\Delta/2+O$. A positive $O$ means the second proton reduces the gap more than the first. For example, Te-134 has a gap 1.073104 MeV below Sn-132. The intervening Sb-133 accounts for only 0.351850 MeV of that loss. The other 0.721254 MeV comes with the second proton.

| Odd center | $N$ | Pair | $\Delta$ (MeV) | $O$ (MeV) | $O/\Delta$ | $O-\Delta/8$ (keV) |
|---|---:|---:|---:|---:|---:|---:|
| Sb-133 | 82 | 1 | 1.0731 | 0.1847 | 0.172 | +50.6 |
| I-135 | 82 | 2 | 0.6938 | 0.2376 | 0.343 | +150.9 |
| Cs-137 | 82 | 3 | 0.3916 | 0.2441 | 0.623 | +195.1 |
| La-139 | 82 | 4 | 0.3189 | 0.1649 | 0.517 | +125.0 |
| Bi-209 | 126 | 1 | 0.9156 | 0.0782 | 0.085 | −36.2 |
| At-211 | 126 | 2 | 0.6735 | 0.1003 | 0.149 | +16.1 |
| Fr-213 | 126 | 3 | 0.4868 | 0.1356 | 0.279 | +74.8 |
| Ac-215 | 126 | 4 | 0.4426 | 0.0963 | 0.218 | +41.0 |

## Three bounds independent of normalization

Assume each pair starts with zero incremental cost. Earlier pairs contribute the same background at all three positions. Identify the gap loss with the incremental cost, including a possible positive scale that can vary between pairs.

**1. Opposite pulses on a common four-child block.** Let $J_m$ be the all-ones matrix. On a 16-address face use the projectors $P_4=I_4\otimes J_4/4$ and $P_{16}=J_{16}/16$. Write a positive semidefinite cost with separate weights on within-block contrasts, between-block contrasts and the face mean,

$$
Q(x)=p\|(I-P_4)x\|^2+q\|(P_4-P_{16})x\|^2+t\|P_{16}x\|^2,\qquad p,q,t\ge0.
$$

A coordinate pulse $e_i$ has squared components $(12,3,1)/16$ by the projector diagonals. Take the first state to be $u e_i$ and the completed pair to be $u(e_i-e_l)$, with $i\ne l$ in the same block. The pair lies entirely in the first subspace. Thus

$$
\Delta=2pu^2,\quad D_--D_0=u^2(12p+3q+t)/16,\quad
O=\Delta/8-u^2(3q+t)/16\le\Delta/8.
$$

This bound is sharp at $q=t=0$. The measured central values exceed it in **7 of 8** cases. Even allowing a uniform absolute error $\epsilon$ on each of the three gaps changes $O-\Delta/8=D_0-5D_-/8-3D_+/8$ by at most $2\epsilon$. Cs-137 alone requires at least 97.55 keV tolerance on the gaps, up to rounding.

**2. Arbitrary directions of equal cost.** For any positive semidefinite quadratic form, let the two pulses be $u,v$ with $Q(u)=Q(v)$ and completed cost $\Delta=Q(u+v)$. The parallelogram identity gives

$$
\Delta/4-O=Q(u)-Q(u+v)/4=Q(u-v)/4\ge0.
$$

Even without the address restriction, **4 of 8** exceed this bound.

**3. Any nonnegative first cost.** If $D_--D_0\ge0$, then $O\le\Delta/2$. The gap actually rises at Cs-137 (+48.238 keV) and La-139 (+5.425 keV). These are comparisons to tabulated central values. No mass covariance or uncertainty test is implied.

The limitation is specific to assigning an isolated pair cost directly to a change in the gap. For example, an occupied background $b$ changes the first increment to $Q(b+u)-Q(b)=Q(u)+2\langle b,u\rangle_Q$. This cross term can have either sign. Also, even if a correction to binding were positive everywhere, its neutron second difference could have either sign. Both mechanisms require a rule for the state or energy across nuclei.

## A test that does not require the walk

For odd $Z$ define the proton odd-even mass indicator $P(Z,N)=[B(Z-1,N)+B(Z+1,N)]/2-B(Z,N)$. Applying the two finite differences in either order gives

$$
O(Z,N)=P(Z,N-2)+P(Z,N+2)-2P(Z,N).
$$

So a positive offset means the proton odd-even indicator at the neutron closure is below the average on the adjacent neutron rows. This identity was checked on every complete nine-mass neighborhood in the sample.

| Odd centers | Positive | Median $O$ (MeV) |
|---|---:|---:|
| First four pairs after each of Sn and Pb | 8/8 | +0.1502 |
| All $N=50,82,126$ | 21/22 | +0.1546 |
| Same closures excluding the first eight | 13/14 | +0.1546 |
| Other even $N\ge50$ | 157/318 | −0.0044 |
| All available magic neutron rows | 30/35 | +0.1600 |

Tb-147 is the heavy exception at −0.4015 MeV. For the 18 heavy closure centers with both neighboring values of $O$ available at the same $Z$, 17 exceed their neighbors' mean. This suggests a shell-dependent effect. These neighborhoods share masses, so the counts cannot be treated as independent trials. Ordinary pairing and shell evolution also affect the indicator.

## How close does a separate odd-proton term get?

Start each walk at the measured gap of Sn-132 (6.527132 MeV) or Pb-208 (4.983103 MeV). For $k=2m+r$ added protons, $r\in\{0,1\}$, try the cumulative loss

$$
L_k=C\left[a\left(\sum_{j=1}^m v_j+\frac r2 v_{m+1}\right)-hr\right],
\quad v_j=\frac{2}{1+\sqrt{1+4j^2}},\qquad
D_{\rm trial}=D_{\rm start}-L_k.
$$

[Paper XIII](../../papers/13-nuclear-binding-bidirectional-sst/letter.tex) supplies the vacancy equation $j^2v_j^2+v_j=1$. [Paper XI](../../papers/11-nuclear-shells-tetrahedral-packing/letter.tex) supplies $C=f(4,0)m_ec^2/4=2.17174554$ MeV with $f(K,s)=1+sK+K^2$. Taking one step per pair, restarting at closure and assigning this cost to a gap loss are hypotheses.

The original $a=1,h=0$ predicts a four-pair loss of 3.282579 MeV. The observed fractions are 0.754724 and 0.767231. They motivated trying both $a=3/4$ and $a=f(4,-1)/f(4,0)=13/17$. The individual pair fractions range from 0.639 to 0.923.

The projector split suggests testing $a=12/16$ for the within-block component and $h=1/16$ for a lone proton. This treats successive contributions independently and raises the odd gap by a fixed $Ch=0.135734$ MeV. The sign, the omission of the $3/16$ component and the choice to leave $h$ independent of $v_j$ are additional assumptions. Unlike the isolated positive cost above, this response permits negative first increments. The squared norms of one pulse are identical at every address, so this agreement cannot identify the order in which the Sierpiński walk fills.

| Cumulative gap loss, MeV | Pair 1 | Pair 2 | Pair 3 | Pair 4 |
|---|---:|---:|---:|---:|
| After Sn-132 | 1.0731 | 1.7669 | 2.1585 | 2.4774 |
| After Pb-208 | 0.9156 | 1.5891 | 2.0759 | 2.5185 |
| Trial with $a=3/4$ | 1.0067 | 1.6425 | 2.1025 | 2.4619 |

The [valence-shell calculation](../matter/research/gfd_valence_shells_synthesis.md) uses $(3/4)^g$ where $g$ counts digits equal to 3 in the three-digit base-four address. As a control, attenuate each added proton's cost $C v_{1+\lfloor i/2\rfloor}/2$ by this factor at address $(s+i)\bmod64$ starting with $i=0$. The choice of start $s$ matters. Applying this address rule to a gap loss is itself an extension.

| Rule | Even MAE (keV) | Odd MAE (keV) | All 16 MAE (keV) |
|---|---:|---:|---:|
| Original vacancy | 582.7 | 639.8 | 611.2 |
| Address depth, $s=0$ or $A_0$ | 488.2 | 586.8 | 537.5 |
| Address depth, $s=Z_0$ | 321.9 | 277.2 | 299.6 |
| Uniform $3/4$ | 61.2 | 141.2 | 101.2 |
| Uniform $13/17$ | 57.4 | 170.6 | 114.0 |
| $3/4$ plus odd term | 61.2 | 23.8 | **42.5** |
| $13/17$ plus odd term | 57.4 | 37.8 | 47.6 |

For comparison, fit a scale and an odd shift on one region by least squares, then use them in the other, reversing roles and pooling errors. The vacancy shape gives 50.9 keV MAE, $\log(1+k/2)$ gives 58.8, the bound fill $1-v_{k/2}$ gives 124.9 and a straight line gives 165.7. Copying the other region's losses gives 73.3. Similar results for a logarithm and the alternative polynomial ratio weaken any claim of a unique mechanism. The early data informed model selection, and losses in one region share an anchor.

### Range of validity

* Across 17 even starts on magic neutron rows with nine consecutive gaps, the two best starts are Sn-132 (38.7 keV MAE) and Pb-208 (46.3 keV). The next is Te-134 (594.3 keV). This scan includes overlapping windows.
* Repeating the consecutive-shell test at $N=8,20,28,50$ gives MAEs of 9.731, 2.088, 1.125 and 1.149 MeV. Where data are missing the comparison subtracts the earliest available observation and the corresponding model value.
* After 14 added protons at $N=82$ the observed loss is 2.3844 MeV against 3.2232 MeV predicted. The trial first increment $C(3v_j/8-1/16)$ turns negative at $j^2>30$, first at pair six. The tin series already rises at pair three.

## What would distinguish the extrapolations?

The exact identity $D_+=2D_0-D_--2O$ lets us update the [even-only extrapolation](WALK_TRANSFER.md#a-test-beyond-the-matched-window). At $N=126$, Th-216 and Ac-217 have gaps of 2.464605 and 2.278264 MeV, respectively. Therefore, in MeV,

$$
D(\mathrm{U}\text{-}218)=2.091923-2O(\mathrm{Ac}\text{-}217).
$$

| Assumption | U-218 gap (MeV) | Required Ac-217 offset (MeV) |
|---|---:|---:|
| Positive odd offset continues | below 2.091923 | positive |
| Use $O=C/16$ with measured Th and Ac | 1.820455 | +0.135734 |
| Continue cumulative rule from Pb | 2.226358 | −0.067218 |
| Transfer even gaps from tin region | 2.426177 | −0.167127 |

The cumulative rule enforces a positive offset **among its own three predictions**. Its errors at Th and Ac are large enough to reverse that implication when their measured values are used. At the corresponding fifth pair after tin, the local rule gives Nd-142 at 3.943269 MeV, the cumulative rule gives 3.770387 and the measured gap is 3.894836.

Across all 22 heavy closure centers, the local rule estimates the next even gap with 0.200 MeV MAE. Outside the original eight, the errors are 0.254 MeV for the local rule, 0.256 for carrying forward the last odd gap, 0.247 using the median offset at the other two closures and 0.484 assuming zero offset. **The sign is more transferable than the precise size.** U-220 is missing from this non-extrapolated sample. A reliable mass there would test the sign directly. These alternatives are conditional estimates, with no confidence interval assigned.

The next microscopic test is to specify a binding contribution for the occupied core and one added proton at $N-2,N,N+2$, then take its neutron second difference. A proposed interaction should predict both the Cs-137 reversal and the smaller Bi-209 offset with the same normalization before extending the walk.

## Reproduction

Use NumPy, SciPy, SymPy and Matplotlib with the [2,548 checked AME2020 entries](ALPHA_ISOBARS.md#reproduction-and-data). From the repository root run

~~~sh
cd research/isobar-contrast
OPENBLAS_NUM_THREADS=1 python verify_pair_response.py --json pair-response.json --figure pair-response.png
~~~

The script checks the projectors and bounds symbolically, verifies the mixed difference numerically at 455 centers and records every center, the eight pair tests, control errors and extrapolations in the JSON.

## Do the errors mirror each other?

![Incremental errors with lead reflected, and paired cumulative errors on equal scales](pair-mirror.png)

Let $x_k,y_k$ be the observed cumulative losses after tin and lead minus the same trial loss, in keV. Perfect reflection about the trial curve means $y_k=-x_k$. In panel A we reverse the sign of the lead increments to make agreement visible. In panel B both axes measure energy, so reflection about zero gives a line at $-45^\circ$ regardless of the energy unit. The slope in the original energy-versus-proton chart would depend on its axis scales.

* **Changes per proton.** Six of the first eight increments have opposite signs, as does the ninth. At step 2 the changes are +82.2 and −103.1 keV. At step 5 they are −142.5 and +13.6 keV. The signs agree with reflection more often than the sizes do.
* **Cumulative errors.** Only four of the first eight signs oppose. The correlation is −0.472 overall, −0.687 at even positions and +0.694 at odd positions. Each parity has only four points. The orthogonal least-squares line through zero has direction $\theta=\tfrac12\operatorname{atan2}(2x^\top y,x^\top x-y^\top y)$. It moves from −41.7° to −63.1° with step 9 included. Substituting the alternative $13/17$ scale also shifts the eight-point direction to −66.6°.
* **Drifting midpoint.** A separate test fits $(x_k+y_k)/2=a+bk$ at fixed proton count. This allows a vertical shift of the mirror at each step. Least squares gives $a=-21.60$ keV and $b=6.24$ keV per proton. The intercept means this fit no longer passes through the exact starting point. Predicting the lead error as $2(a+bk)-x_k$ gives 30.86 keV mean absolute error on the eight fitted positions. Refitting after withholding each consecutive pair $(1,2),\ldots,(7,8)$ in turn gives 48.40 keV across the omitted positions. Simple reversal gives 45.40 keV, and retaining the original trial unchanged gives 46.34 keV. Only the midpoint coefficients were withheld. The original trial was selected using these data.

The decomposition $x_k=m_k+d_k$, $y_k=m_k-d_k$ is always possible. The difference $d_k$ is independent of any common trial curve, whereas the midpoint $m_k$ depends directly on that curve. Choosing a curve near the average makes the errors look reflected. Evidence for a physical angle would require predicting it independently and recovering it on additional nuclei.

Run [the mirror check](verify_pair_mirror.py) in this directory with `python verify_pair_mirror.py --figure pair-mirror.png`.
