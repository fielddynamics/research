# Does the boundary dynamics realize the required ensemble?

[Main derivation](README.md) · [Dynamics checks](dynamics.py) · [Statistical checks](thermodynamics.py)

## A closed hexagon supplies a counterexample

Give the four active real modes a uniform distribution on the sphere of squared radius 4. The two dipole coordinates and two quadrupole coordinates then share exactly two energy units. This is the $N=2$ case of the state count. It is invariant under the same orthogonal $U$ and respects spatial relabelling. Each orbit samples only three points, so the distribution is an ensemble of preparations, not the time average of a single orbit.

The dipole energy $u$ is uniform on $[0,2]$. At a specified phase, tilt this ensemble by $e^{-tu}$. Then

$$
Z_2(t)=\frac{1-e^{-2t}}{2t},\qquad
b_2(t)=1+\partial_t\ln Z_2(t)=\coth t-\frac1t.
$$

Take the continuous limit at zero. Even rescaling $t$ to match the small-drive slope leaves $b_2(3x)=x-3x^3/5+O(x^5)$, whereas $x/(1+x)=x-x^2+O(x^3)$. There is no unit conversion that equates the two curves. If the full closed ensemble must also remain stationary and total energy stays fixed, the cycle average enforces mean dipole energy 1, so depletion cannot vary at all. A tilted preparation at a selected phase and a stationary ensemble are different experiments.

## Which cost is stationary?

In a large bath let the unloaded state have unit covariance on the four active coordinates. Use $P,Q,C$ from [the geometry](README.md). At a specified phase, minimum relative entropy at dipole mean $v$ gives covariance $vP+Q$. Under the two reflections the dipole means are

$$
v,\quad (v+3)/4,\quad (v+3)/4,\quad v .
$$

For $v\ne1$ this is not stationary. Repeated readings with the same depletion need phase selection, re-equilibration, or a different law.

There is an exact stationary version. An invariant distribution with mean dipole energy $v$ has mean total active energy $2v$ by the cycle-average identity. With baseline standard Gaussian measure on four active coordinates, the normalized average energy $s=\|Cy\|^2/4$ has density $4s e^{-2s}$. Its partition factor is $(1+t/2)^{-2}$. Minimizing at mean $v$ gives an isotropic Gaussian of covariance $vC$ on the active subspace, invariant under $U$. Since it minimizes over the larger class with the prescribed total mean, it also minimizes over the invariant class with the prescribed dipole mean. Its total relative entropy is

$$
I_{\rm stationary}(v)=2(v-1-\ln v).
$$

The result per real pair is again $W$. The coefficient matters when the state is coupled to field work. In general $d$ real independent Gaussian coordinates with the same variance ratio contribute $(d/2)W$. The number of independently constrained real coordinates must be established. The 24 labelled samples do not automatically supply 12 independent pairs.

A possible equilibration experiment mixes the active field with a fresh independent external field $\eta$ at every round:

$$
y'=\cos\theta\,Uy+\sin\theta\,\eta,\qquad
\eta'=-\sin\theta\,Uy+\cos\theta\,\eta .
$$

The joint map conserves squared norm. If $y$ and $\eta$ have covariances $wC$ and $vC$, the next local scale is $w\cos^2\theta+v\sin^2\theta$. For $\sin\theta\ne0$ and independent identical Gaussian bath draws, the initial component decays and the local distribution tends to the Gaussian with covariance $vC$. This constructs a bath model but takes the reservoir scale as input. The isolated permutation does not generate that bath.

## Counting blocked encounters

Suppose each attempted encounter samples a fresh site that is blocked independently with probability $b$. The expected number $m$ of failures before success obeys $m=b(1+m)$, hence $m=b/(1-b)$. Charging **marginal** work $m\,db$ gives the same cost by integration. The mean number of failures alone is not an energy.

The refresh and work assumptions are substantial. With independent site labels assigned once and frozen, the three-site orbit is permanently blocked with probability $b^3$. For positive $b$ the unconditional waiting time diverges. For a stationary binary record with long-run blocked fraction $b$ the ratio of counts per successful event is still $b/(1-b)$ when both counts grow, but that says nothing about the work per incremental change of the fraction. Ordinary mixing entropy for a binary occupancy has logarithmic odds as its derivative, a different constitutive law.

## What to measure

1. Extract the two first-harmonic coefficients in a fixed orthonormal frame and fix the reference variance once. Record $u$ at a specified phase. A broad bath predicts a unit-mean exponential at baseline and variance equal to the squared mean at each tilted load. A fixed total on four modes predicts a uniform baseline on $[0,2]$ with variance $1/3$.
2. Measure the rest of the orbit without refreshing it. The three-phase prediction above distinguishes phase-specific loading from a stationary bath. Check temporal correlations before treating measurements as independent.
3. Measure the mechanical work conjugate to the shared response separately. Verify the linear capacity relation $v=1-b$ without estimating $b$ from the same fluctuation power. For example $v=1-b^2$ would instead give force $2b^3/(1-b^2)$.
4. Check whether different faces share one capacity. An independently constrained capacity for each face generally gives an orientation-dependent nonlinear response. The single logarithm alone cannot choose a collective constraint.

These are tests of the microscopic proposal. A fitted static acceleration curve does not distinguish these mechanisms.
