# Test 08 · How different can exchanged particle and hole responses be?

**Completed · Conditional mathematical bound, motivated by Test 07**

[Figure PDF](exchange.pdf) · [Five neighborhoods](bounds.csv) · [Tin calculation](exchange.json) · [Python](verify_exchange.py)

## Hypothesis

Perhaps the near agreement of the two tin totals in [Test 07](../test-07-particle-hole/) masks a poor choice of which states contribute. Can **any** common, bounded and exchange-symmetric quadratic readout of the same two occupation amplitudes reproduce both opposite corners?

## Method

Use the same nine masses, charge baseline and scale as Test 07. For filling fraction $f$ take the normalized input $\psi(f)=(\sqrt{1-f},e^{i\phi(f)}\sqrt f)$. Let $S$ swap the two species. Assume a fixed Hermitian operator $0\le E\le I$ with $SES=E$, acting on the product of two inputs. Its expectation multiplies $C H(u,v)$, where $H=uv/(u+v)$, $u=Lf(1-f)$ and $v$ is the other shell load. An empty or closed shell gives no contribution. This includes all ordinary probabilities assigned independently to the four occupation outcomes when the two mixed outcomes have equal weights. It also allows coherent off-diagonal terms. It is an assumed representation, with no assertion that a nucleus measures a two-qubit state.

Use the residual binding $r=B_{\rm AME}-B_{\rm Test\,02}$. At $Z=50,N=82$, a corner is the oriented difference $r(Z+i,N+j)-r(Z+i,N)-r(Z,N+j)+r(Z,N)$ for $i,j=\pm2$. Separate proton and neutron terms cancel. The interaction vanishes on both axes, so each corner is a direct test of one expectation. The two observations are selected after inspecting Test 07.

## Observations

| Corner | Proton and neutron fill | Residual (MeV) | Scale $CH$ (MeV) | Required weight |
|---|---|---:|---:|---:|
| A · proton hole, neutron particle | $10/11,\ 1/22$ | 1.005603 | 1.011234 | 0.994431 |
| B · proton particle, neutron hole | $1/16,\ 15/16$ | 0.637270 | 1.018006 | 0.625999 |

The required difference is **0.368433**. Replacing the smooth baseline with the fixed liquid-drop model plus the same equal-count bonus gives 0.367759. This second calculation checks sensitivity to one baseline choice.

![Exchange limit and phase sensitivity](exchange.png)

## Findings

### 1. Fixed phases on each side of the shell

Exchange symmetry lets us compare A with the swapped B. In this order the two normalized states are

$$x=\psi(10/11)\otimes\psi(1/22),\qquad y=\psi(15/16)\otimes\psi(1/16).$$

Suppose phases are common across species and constant within each half of a shell. The hole phase may differ arbitrarily from the particle phase. Corresponding factors of $x,y$ then have equal phases and the product overlap is $|\langle x,y\rangle|=0.997850$.

**Proposition.** Every such response obeys

$$|x^\dagger E x-y^\dagger E y|\le\sqrt{1-|\langle x,y\rangle|^2}=0.065546.$$

**Proof.** The difference $\Delta=xx^\dagger-yy^\dagger$ has trace zero, rank at most two and $\operatorname{tr}\Delta^2=2(1-|\langle x,y\rangle|^2)$. Its nonzero eigenvalues are opposite numbers of the displayed magnitude. In their eigenbasis the corresponding diagonal entries of $E$ both lie in $[0,1]$. Thus $|\operatorname{tr}(E\Delta)|$ cannot exceed the positive eigenvalue. This is the standard trace-distance inequality applied to the shell inputs.

For real amplitudes an even tighter bound follows by replacing $\Delta$ by $(\Delta+S\Delta S)/2$ without changing its trace against $E$. The positive eigenvalues sum to **0.054809**. The projector onto the positive eigenspace commutes with the swap and attains this difference. The verifier checks that construction.

At central values, the general 0.065546 bound leaves at least 0.302887 of unexplained normalized difference. Multiplying by the smaller of the two scales and dividing by two yields a lower bound of **0.153145 MeV** on mean absolute error over these two corners. This concerns different observables and a different model class from Test 06's two-height bound.

If only exchange symmetry is relaxed, the triangle inequality requires $\|E-SES\|_{\rm op}\ge0.302887$ for an exact fit at the fixed phases. If the energy scale, inputs or coupling law change, this restriction must be recalculated.

### 2. How much variation in phase could evade the limit?

Let $a,b$ denote the required weights above. For exact agreement, applying Cauchy–Schwarz to the accepted and rejected components separately requires

$$|\langle x,y\rangle|\le \sqrt{ab}+\sqrt{(1-a)(1-b)}=0.834631.$$

Allow the phases to vary with filling. If both wrapped phase differences between corresponding factors are at most $\theta\in[0,\pi]$, the product overlap is bounded below by

$$\prod_{(r,s)\in\{(10/11,15/16),(1/22,1/16)\}}
\sqrt{rs+(1-r)(1-s)+2\sqrt{rs(1-r)(1-s)}\cos\theta}.$$

This decreases with $\theta$. Solving for equality gives **110.885°**. At least one of the two within-side phase differences must reach that magnitude to fit both central values in this representation. A common fixed angle between particles and holes cancels. This necessary condition neither determines a physical angle nor guarantees a fit.

### 3. Uncertainties and scope

The two opposite rectangles share one central mass. Combine its coefficients before propagating the [AME2020 uncertainties](../data/ame2020-tin-uncertainties.csv). For the dimensionless A minus B contrast, the independent-mass standard deviation is 0.063635 and the arbitrary-correlation upper bound on standard deviation is 0.092615. The [numerical record](exchange.json) includes all seven coefficients. These are mass uncertainties only. They exclude model error, baseline choices and selection effects.

Cadmium-132 alone has a reported mass-excess uncertainty of 60.068 keV. Increasing its mass excess by this amount reduces the required A weight to 0.935031 and the phase threshold to **68.902°**. The opposite shift takes the required weight above one. This is a one-input sensitivity check, not a confidence interval. The precise phase threshold is fragile.

The [other four complete neighborhoods](bounds.csv) are reported for context. Each requires at least one weight outside the assumed $[0,1]$ interval at central values. Those cases already challenge the sign or scale of the starting interaction. The column for the minimum exchange defect is a necessary lower bound and does not imply that relaxing swap symmetry suffices.

## Summary

**A common fixed-phase occupation response cannot explain the two tin corners at the adopted scale.** The underlying issue is the near coincidence of the exchanged inputs. A next model needs a reason why the responses should differ, such as shell-specific structure, a species-dependent term or changes in the smooth baseline. None of those explanations has been selected by this test.

## Reproduction

From the lab root run **python test-08-exchange-bound/verify_exchange.py --plot**. The calculation reconstructs the opposite rectangles from [Test 03 masses](../test-03-shell-occupancy/fill-masses.csv), checks them against [Test 07](../test-07-particle-hole/closure-rectangles.csv) and verifies the bounds by eigendecomposition.
