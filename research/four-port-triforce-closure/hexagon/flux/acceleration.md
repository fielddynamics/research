# Does the port measure acceleration?

**The bare hexagon does not determine $P_{\rm in}/P_{\rm out}=g/a_0$.** It determines which amplitudes meet at each sample. A linear field drive can give every positive ratio at the same acceleration magnitude, and a complete ideal cycle has equal incoming and outgoing energy at each site. There is a conditional way to obtain the proposed law from independent signal increments, with predictions at the other two samples.

[Exact calculation](acceleration.py) · [Recorded output](acceleration.txt) · [30 port tests](test_port.py) · [Constitutive hypotheses](../../../../proofs/constitutive-law-tug-of-war/)

## 1. Keep two variables independent

Use $g=|\nabla\Phi|$ in the static field model and let $a_0>0$ be the acceleration at equal chamber sharing. Define

$$
x=g/a_0,\qquad r_P=P_{\rm in}/P_{\rm out},\qquad
b_P=\frac{P_{\rm in}}{P_{\rm in}+P_{\rm out}}.
$$

$P$ denotes power in a specified traveling wave. The signed coupling readout is $\mathcal P=13+8b_P$. It is defined at a pure incoming sample even though $r_P$ then diverges. A zero-power pair gives no reading.

The field share $\mu(x)=x/(1+x)$ gives $\mu/(1-\mu)=x$. The power share gives $b_P/(1-b_P)=r_P$. Identifying $b_P$ with $\mu(x)$ is mathematically equivalent to the proposed equality whenever both powers are positive. Inferring $x=(\mathcal P-13)/(21-\mathcal P)$ from the same instrument cannot test that identification.

The [vacancy cost](../../00-field-math.md) leads to the same distinction. Stationarity of $xb-[-b-\ln(1-b)]$ requires $x=b/(1-b)$. This constrains the measured powers only if the variational state variable is physically realized as the incoming fraction. The [characteristic scale](../../../../docs/01-foundations/07-characteristic-scale.md) requires acceleration units. Dimensionless overlaps and permutations supply no such units. Even after an external scale is supplied, the geometry leaves the shape of the power response open.

## 2. Exact scale and orientation counterexamples

Use the [incidence convention](../hex-boundary/), $D=A-B$, $S_B=BB^T-I$. At the outgoing phase $y=D(p,q,r)^T$, site zero has incident and outgoing amplitudes

$$
a=(S_By)_0=r-q,\qquad b=y_0=p-q.
$$

Therefore $r_P=|r-q|^2/|p-q|^2$. Multiplication of the entire drive by any nonzero scalar cancels from the ratio. This remains true after any fixed linear propagation, including frequency-dependent linear operators at fixed frequency. A fixed field direction with a drive proportional to $g$ cannot encode changing $g$ through this ratio.

Try a direct field coupling. Sample a locally affine potential on an equilateral triple of side $\ell$ at $(\ell,0),(0,0),(\ell/2,\sqrt3\ell/2)$ in the interface plane. Take the gradient in that plane, so its magnitude is the full $g$. This is a test input, not a prescribed field equation. With a common linear conversion factor $c$,

$$
\binom{a}{b}=c\ell
\underbrace{\begin{pmatrix}1/2&\sqrt3/2\\1&0\end{pmatrix}}_{H}
\binom{g_x}{g_y},\qquad
r_P=\frac{\cos^2(\theta-\pi/3)}{\cos^2\theta}.
$$

A change in direction from $0$ to $\pi/3$ at fixed $g$ changes the ratio from $1/4$ to $4$. More generally, for any $t>0$ take $d=H^{-1}(\sqrt t,1)^T$ and $\nabla\Phi=g\,d/\|d\|$. The same magnitude then gives $r_P=t$. An isotropic average of the two powers separately gives equal values, since both rows of $H$ have unit length. A gradient exactly normal to this plane produces no differences under planar sampling.

This example disproves a geometry-only implication. It does not exclude a boundary law that constrains the allowed incident states.

## 3. A complete cycle erases the proposed signal

For a fixed vertex $j$ write $e_j$ for its coordinate vector and $U=S_BS_A$. For the initial difference plane the exact quadratic forms satisfy

$$
\sum_{n=0}^2 D^T(U^n)^T S_B^T e_j e_j^T S_B U^nD
=\sum_{n=0}^2 D^T(U^n)^T e_j e_j^T U^nD
=\tfrac12D^TD.
$$

Each vertex visits all three positions of its alternating triple. Those positions contain one copy of each pair difference up to sign. Its partner visits the opposite triple with the same squared magnitudes. Hence for any nonconstant real or complex drive and equal sample durations,

$$
\frac{\sum_n P_{{\rm in},n}}{\sum_n P_{{\rm out},n}}=1.
$$

For the torsion seed, the three instantaneous ratios at site zero are $0,1,\infty$. A static external acceleration cannot have those three values in succession. The mean of the normalized readings is 17 when all three are defined under the ideal difference preparation. The ratio of sums above is a separate identity that also covers an isolated dark sample. Any proposed field comparison needs an independently defined time window and a direction convention. The signed response of an individual pulse and the coarse static field cannot be interchanged without a model.

## 4. What the drive must supply

At one fixed phase the family $(p,q,r)=(1,0,x^{n/2})$ yields $r_P=x^n$ for every $n>0$. Each member shares the same geometry, reciprocal exchange under $x\mapsto1/x$, endpoint limits and equal sharing at one. For $x=2$, the $n=1$ and $n=2$ power fractions are respectively $2/3$ and $4/5$. Their slopes $db_P/d\ln x$ at balance are $1/4$ and $1/2$.

There is a stronger restriction on a single coherent preparation. Suppose the two amplitudes have ordinary convergent power series at $g=0$ with nonzero leading terms $a_m g^m$ and $b_n g^n$ and a fixed power normalization. Then

$$
r_P\sim |a_m/b_n|^2g^{2(m-n)}.
$$

The leading exponent is even. Linear odds down to arbitrarily small positive $g$ require leaving this class, for example through a square-root amplitude, a field-dependent normalization, or ensemble powers. A smooth linear signal against a constant reference gives quadratic odds. This restriction concerns coherent amplitudes analytic at zero, not all nonlinear, stochastic or biased field theories.

## 5. Conditional mechanism from independent increments

A separate possibility is to compare mean powers in repeated preparations at a fixed phase, with independently measured $g$. Suppose a zero-mean signal $X(g)$ has finite second moment, $X(0)=0$, and stationary uncorrelated increments in the **acceleration parameter**. For $u,v\ge0$ the increment from $u$ to $u+v$ is uncorrelated with $X(u)$ and has the variance of $X(v)$. Thus

$$
V(u+v)=V(u)+V(v),\qquad V(g)=\mathbb E|X(g)|^2.
$$

Nonnegativity gives monotonicity. Rational approximation then gives $V(g)=\gamma g$. This argument supplies the first power from additivity. Independent increments in time alone would not suffice.

Take an uncorrelated reference signal with constant variance $V_0>0$ and an incident signal with variance $\gamma g$. Inject them along $v_a=D(0,0,1)^T$ and $v_b=D(1,0,0)^T$. These are the two unit responses at site zero, since the incident and outgoing rows of that site extract $(1,0)$ and $(0,1)$ from these two vectors. The boundary covariance is

$$
\Sigma=\gamma g\,v_a v_a^T+V_0\,v_b v_b^T.
$$

Let $g_* =V_0/\gamma$. The geometry now propagates these independent preparations with no switch between steps. Multiplication of the covariance by $U^n$ and its transpose gives

| Sample | Mean incident power | Mean outgoing power | Ratio of means |
|---|---:|---:|---:|
| 0 | $\gamma g$ | $V_0$ | $g/g_*$ |
| 1 | $\gamma g+V_0$ | $\gamma g+V_0$ | 1 |
| 2 | $V_0$ | $\gamma g$ | $g_*/g$ |

These are ratios of expectations. They need not equal expectations of individual ratios. The two outer responses sum to 34. Matching the independently measured field crossover requires **$g_*=a_0$**. The algebra cannot determine $V_0$ or $\gamma$, guarantee independent increments, choose these inputs, or prove that the sample-zero share is the field share. The code keeps the reference variance and the gain independent of the field scale.

For any two-channel linear mixing of these uncorrelated inputs, the measured ratio has the form $(at+b)/(ct+d)$ with nonnegative coefficients and $t=g/g_*$. Equality to $t$ throughout an interval requires $b=c=0$ and $a=d>0$ by coefficient comparison. A change in relative throughput shifts the crossover. Leakage between channels generally changes the shape. Thus even independent increments require a calibrated measurement.

## 6. A test that can distinguish the cases

1. Set $g$ from a field measurement independent of the port. Fix the phase gate before collecting data and use an external calibration of $a_0$. If the balance point is fitted, reserve other points for validation.
2. Vary magnitude at fixed orientation and orientation at fixed magnitude. The direct affine drive predicts an angular ratio and no amplitude dependence. Linear power odds predict proportionality to $g$.
3. Estimate incident and outgoing powers separately, including background and cross-talk. Test the slope at balance, the twofold-field reading and the other two phase gates. Retain zero-power events as undefined normalized samples.
4. Check phase-summed energies. A reproducible nonunit cycle ratio would falsify the ideal closed difference preparation or the equal-duration readout. It would not by itself identify a new field law.

The independent-increment construction is one falsifiable addition to the port model. The exact port-only result is the non-identifiability demonstrated in Sections 2–4.
