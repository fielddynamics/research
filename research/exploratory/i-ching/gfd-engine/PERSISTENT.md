# Can persistent nonuniform closure generate gravity?

**The native equations can trap power indefinitely under a specific symmetry. They also support persistent circulation. The tested states fail two gravitational tests.** Energy does not acquire an inverse-distance static interaction on the two periodic backgrounds. Different weak packets near a localized background acquire different accelerations, even after averaging over launch phase and complete cycles.

The strongest positive result requires only an initial state. Place the 24 signed Pascal words in the B chamber of a central cell with radius 0.98. On every finite, tetrahedrally symmetric open diamond ball with the resolved GFD couplings, **more than 59.95% of total power must remain in that chamber for all time**. No neighboring amplitudes or holding field need to be supplied. The proof is below. This is a symmetry-dependent statement about the conserved power of the model.

Open **GFD-Persistent.html** for the TIME loop, trapping bound, static response and cycle averages. In **Hadamard-Field-Lab.html** choose **Experiments → Persistent closure** for all 12 cases and CSV or JSON export. All quantities use dimensionless model units.

## Six linked investigations

| Question and chapter | Result | What remains open |
|---|---|---|
| [Can a vortex persist?](VORTEX17.md) | Six certified rotating solutions carry current of the same sign on all twelve B TIME edges. Winding is −5, or +5 on conjugation. | Spontaneous choice of orientation. |
| [Can a spatial contrast persist?](PATTERN17.md) | A real period-four field at pair power 6 has alternating site powers 4.78610 and 1.21390. | Formation from an unprepared launch. |
| [Does another soft mode emerge?](MODES17.md) | The periodic backgrounds each have one phase branch at zero momentum. Next frequencies are 0.035569 and 0.547985. The staggered solution is unstable. | Other backgrounds and a full stability map. |
| [Does energy couple to a long-range scalar?](ENERGY17.md) | Halving the wave number cuts the scaled energy response to about one quarter. A phase-sensitive control retains a pole. | Nonlinear sources beyond the small static perturbation. |
| [Do probes fall together?](PROBE17.md) | Two matched packets have opposite excess accelerations at time 0.5. A quarter-turn of launch phase reverses both signs. | Material bodies and longer propagation windows. |
| [Is a universal coupling selected?](SCALE17.md) | The phase stiffness is isotropic near a tuned frequency 11.53361723. The energy response there remains finite on the tested rays. | A mechanism selecting the frequency or an absolute gravitational coupling. |

## How the line and triangle structure enter

In the [I Ching and Yang Hui construction](UNIFICATION.md), combine the corresponding bits of the two trigrams to form three digits $i,j,k\in V_4$. Use $(i,j)$ for one of 16 subchannels and $f=i\oplus j\oplus k$ for one of four faces. Comparing the four reflected binomial coefficients modulo two counts absent digits. Exactly one absence singles out the 24 distinct triples. Their sign is $\chi=\operatorname{sgn}(i,j,k,f)$, with zero on the other 40 words. Every active contact contains two opposite signs. Three cyclic triples 123, 231 and 312 lie on TIME and seed the circulating solution.

Each chamber still has **64 addresses**. Two chambers and four Field Origin components give 132 complex coordinates per site. We keep the existing tetrahedral port geometry, unit resolved hopping, unit contact strength and zero depth penalty. These are GFD model assumptions. Using binary lines as a register makes no claim about the historical intent of the I Ching. The four preparations in this study must be distinguished.

* The **bare signed launch** starts with just one occupied chamber. It proves trapping.
* The **localized rotating field** includes self-consistent tails and supplies the stationary source for moving probes.
* The **periodic TIME vortex** repeats a circulating pair throughout space. It tests whether circulation changes the energy response.
* The **period-four standing wave** supplies an independent real, spatially staggered background for stability and energy tests.

## An all-time bound from a bare launch

Let $P=\|z\|^2$, $r_p^2=(|z_i|^2+|z_j|^2)/2$ on contact $p=(i,j)$ and $W(r)=-\log(1-r)-r-r^2/2$. The native dynamics conserve $P$ and

$$
E=z^\dagger H z+4\sum_p W(r_p),\qquad
i\dot z_i=(Hz)_i+\frac{r_p}{1-r_p}z_i
$$

on paired tiles, with linear evolution elsewhere. The logarithmic divergence and bounded linear energy at fixed $P$ keep finite-energy solutions away from capacity. Define the contact energy per power

$$
F(r)=\frac{2W(r)}{r^2}=2\sum_{j\ge 1}\frac{r^j}{j+2},\qquad F(0)=0.
$$

It increases strictly. The isolated linear matrix has spectrum in $[-10,6]$. The absolute row and column sums of all resolved intersite links are at most one. Thus the total linear energy is at most $7P$. The verifier checks the one-site bounds by integer characteristic polynomials of the shifted matrices. Nonnegative coefficients exclude positive eigenvalues of either shifted matrix. The port test uses integer weights in ninths.

Start with $z_B=R\chi$ at the center and zero elsewhere. Then $P=24R^2$ and $E/P=3+F(R)$. Simultaneous tetrahedral relabeling and spatial rotation or reflection preserves the resolved graph and its contacts. The launch transforms by the permutation sign. Equivariance and uniqueness preserve that property at every regular time. A contact is labeled by an ordered pair of distinct digits. Any orbit of contacts contains at least twelve because projecting the orbit to those labels is onto. All radii on one orbit are equal. The original twelve central B contacts form one orbit. Its complement in that chamber has zero amplitude because a repeated-digit word is fixed by an odd relabeling.

Let $q$ be the share of all power on this original orbit. Its radius is $R\sqrt q$. Every other contact has radius at most $R\sqrt{1-q}$, since at least twelve copies share the remaining power. Unpaired coordinates contribute no contact cost. Consequently

$$
3+F(R)\le 7+qF(R\sqrt q)+(1-q)F(R\sqrt{1-q}).
$$

If $F(R)-F(R/\sqrt2)>4$, equality of the shares at $q=1/2$ is impossible. Continuity from $q(0)=1$ keeps $q$ on the upper branch. The power series shows that the right side increases strictly for $q>1/2$ and that the radius criterion has one crossing. Inverting the upper branch gives the lower bounds below.

| Initial radius | Launch energy / power | Ceiling at half share | Guaranteed central B share |
|---:|---:|---:|---:|
| 0.970 | 7.39177 | 8.00714 | Inconclusive |
| 0.980 | 8.10584 | 8.03177 | 59.95% |
| 0.985 | 8.62672 | 8.04437 | 75.99% |
| 0.990 | 9.37715 | 8.05716 | 85.58% |

The sufficient threshold is approximately 0.9791290242. It need not be the onset of trapping. At $R=49/50$, **trapping17.py** additionally verifies $q>0.5995$ using rational upper bounds for both radicals, the first 1,000 series terms and a geometric tail bound.

**Independent release.** In 17 cells over 41 samples from time 0 to 1 the minimum B share was 0.9920254 at initial radius 0.98. At radius 0.50 it fell as low as 0.00000543. The independent JavaScript and Python high-radius releases agree within $10^{-9}$ in the sampled power fractions. Deliberately increasing just B012 by 0.01%, 0.1% or 1% and restoring initial power also kept the sampled share above 0.992 through time 1. The all-time symmetry proof does not cover those altered launches.

## A localized source with no holding term

For the probe test we need a source of fixed shape in a rotating frame. At rotation frequency $\mu\ge24$, seek real $x$ with $Hx+N(x)=\mu x$. In the alternating sector the central A and B chambers are $a\chi,b\chi$. The central B word has no external hopping on its signed support and its linear component is $(3b-2a)\chi$. Solve by iteration

$$
b_{\mathrm{new}}=1-\frac1{\mu-2+2a/b},\qquad
x_{\mathrm{new,rest}}=\frac{(Hx+N(x))_{\mathrm{rest}}}{\mu}.
$$

Here “rest” excludes central B. On $0.9\le b\le1$, with every other coordinate bounded by $1/2$ in magnitude, the first update stays in the interval. It uses the solved scalar formula even at the endpoint. The absolute row sum is at most 17. Central B contributes at most 2 to any other row on this signed state. The contact force elsewhere has magnitude at most $1/2$. Hence the remaining coordinates are bounded by $(17/2+2+1/2)/24<1/2$. Their Lipschitz constant is at most $(17+4)/24<1$ in maximum norm. The 4 bounds the contact Jacobian row sum by $1+2\sqrt2$. The scalar map has derivative row sum below 0.01 on the box. This gives a contraction on the symmetric box, with uniqueness there. In code the eliminated B equation is also checked directly at the final fixed point.

For the field on shells of bond distance at least $d\ge1$, the one-site operator plus contact shift has norm at most 11. Hopping has norm at most one and can only connect to shells at distance at least $d-1$. Thus

$$
\|x_{\ge d}\|_2\le\frac{\|x_{\ge d-1}\|_2}{\mu-11}
\le\frac{\|x\|_2}{(\mu-11)^d}.
$$

At $\mu=48$, a six-shell calculation gives shell norms 4.7970, 0.0031762, $7.5842\times10^{-8}$ and $2.5882\times10^{-12}$ at distances 0 to 3. The carrier is highly localized. A carrier tail and a susceptibility are different measurements.

This fixed-point contraction describes a solver. Physical-time stability is a separate question. On the five-cell ball, the full squared linearized spectrum reveals oscillatory growth rates near 4.10 and 3.20 at frequencies 24 and 30. At 36 and 48 the same test found no growth above $10^{-4}$. These small-ball tests cannot certify stability at larger sizes.

## The gravity test and the exceptional directions

A static inverse-distance scalar interaction in three dimensions requires a nonzero limit of $k^2\chi_E(k)$ on long wavelengths, where $\chi_E$ is the response to the local energy gradient. A common long-range field should also act consistently on matched probes. Neither condition follows from persistence. We keep the hopping Hamiltonian and the original contact potential unchanged.

At $\mu=30$ the periodic TIME vortex gives $k^2\chi_E=0.0000832912$ at $k=0.002$ and $0.0000208228$ at $0.001$. The phase-sensitive control instead stays near $9.57\times10^6$. The control demonstrates that the calculation resolves a pole when supplied with a phase reference. The small directed intersite current leaves a finite anisotropic contribution, derived in the energy chapter.

At the tuned frequency $\mu\simeq11.53361723$ the phase curvature becomes proportional to the identity to numerical precision. The phase control then gives $k^2\chi_{\mathrm{phase}}\simeq223640$, while $\chi_E$ itself stays near 21.3053 on three rays. Tuning the angular response has not produced the required coupling to energy.

**Why the phase pole disappears.** When the only soft direction is a global phase, a local phase-invariant energy record has zero projection on it at zero momentum. Along a ray of nonzero quadratic phase stiffness the two overlaps in the energy response supply two powers of $k$ that cancel the inverse quadratic denominator. The conclusion concerns the static linearized interaction around this background.

**Check at zero phase stiffness.** For the real staggered branch, the longitudinal and transverse phase curvatures have opposite signs. A direct numerical root of the quadratic coefficient lies about 0.0975253 radians from the transverse axis in the first quadrant of the $xy$ plane. The preceding division by a nonzero coefficient would be invalid there. However, in the real staggered gauge the static operator splits into amplitude and phase blocks $A(k),B(k)$. The energy and power gradients have exactly zero phase component for all $k$. The smallest absolute amplitude eigenvalue at zero is about 0.0195091. The perturbation norm is bounded by $\sqrt3 |k|$ from the port row and column sums and the bond length. Therefore the amplitude inverse stays bounded in a neighborhood of zero for every direction. The energy gradient reads only this block, even if the homogeneous phase equation is nonunique. **directions17.py** checks the cone and both sides of it. The common limit is approximately 15526.68. This resolves the static energy question for the real branch while its dynamical instability remains.

## Motion after phase and cycle averaging

The two travelling packets start with identical power, centroid, velocity and vacuum energy. Their internal addresses differ. The probe chapter compares instantaneous accelerations against each packet's own vacuum control. To check whether a universal signal is hidden underneath rapid phase oscillations, repeat in the linearized dynamics of the localized source at $\mu=48$. Reconstruct a launch at angle $\theta$ from initial quadratures $w$ and $iw$. Normalize the centroid separately for every phase before averaging. For $T_m=2\pi m/48$, measure

$$
\bar a_m=\frac{1}{32T_m}\sum_{j=0}^{31}
\left[\dot X_{\mathrm{source}}(T_m,\theta_j)-
\dot X_{\mathrm{vacuum}}(T_m,\theta_j)\right],
\qquad \theta_j=j\pi/32 .
$$

The initial velocity difference is zero, so this equals the average excess acceleration over the complete interval. Opposite launch amplitudes give identical centroids, making a half-turn sufficient. Doubling the phase count from 16 to 32 changes the numbers by less than $10^{-9}$.

| Cells | Cycles | Probe A | Probe B |
|---:|---:|---:|---:|
| 17 | 4 | −0.05143673 | −0.00071155 |
| 17 | 8 | +0.01675495 | −0.00098104 |
| 41 | 8 | +0.01673261 | −0.00097973 |
| 83 | 8 | +0.01673257 | −0.00097973 |

Positive means outward relative to vacuum. The inward shifts through four cycles differ by a factor of about 72. Over eight cycles the signs differ. This finite-window check excludes a universal explanation of the whole measured signal. Shape changes and exchange with the source also move a field centroid. The data cannot exclude a smaller common contribution or establish a law of motion for material bodies.

## What would advance the question?

The most discriminating next test would put a localized persistent source **on a populated propagating background**. The localized state here decays into vacuum. The energy tests use periodic media. No calculation in this study joins them into one stationary solution. Start with a defect continued from a finite box, check that it survives removal of boundary support, and measure excess energy and phase current at increasing distances and system sizes. A second soft direction with nonzero invariant energy overlap would change the pole test. Any force inferred from a residual must survive changes of packet composition, phase, width and direction. An absolute $G$ also requires an independent conversion to physical units. No such calibration was assumed.

## Reproduction

The archive includes the source, offline applications, all twelve CSV exports and audit logs. Run the following in its root with Python assertions enabled. These commands cover the checks added in Study 17.

    export OPENBLAS_NUM_THREADS=1
    python -B bundle.py
    node persistent_test.js
    node experiments.js --check
    python -B trapping17.py
    python -B localized17.py
    python -B vortex17.py
    python -B pattern17.py
    python -B modes17.py
    python -B energy17.py
    python -B directions17.py
    python -B probe17.py
    python -B cycles17.py
    python -B scale17.py
    python -B persistent_data.py
    python -B persistent_browser_test.py
    python -B research_browser_test.py

The data script recomputes the saved arrays and compares them with the embedded data. Add **--write** and rebuild the bundles to refresh them. The browser checks require Chromium and Python Playwright. The general project runner **verify.py** includes the new tests. Browser and command-line cross-checks use independent implementations where specified. Agreement between two implementations tests the model calculation and supplies no empirical validation of gravity.
