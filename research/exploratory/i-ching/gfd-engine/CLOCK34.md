# Does steady winding supply a common registration clock?

**The two prepared rotations bring the first receiving-chamber peak forward and delay the first core-transfer turn.** A single constant rescaling of the equal-phase run cannot produce these shifts. Even when current maintains its direction, transfer intervals vary.

## One orbit, three preparations

The three I Ching records Wind → Fire → Lake → Wind correspond to A012, A031 and A023. They lie on the signed Chinese Pascal shell, in one length-three orbit under R. Start the isolated corner model with those amplitudes equal to 0.75 exp(2πimj/3)/√3 in order j = 0,1,2. The sectors m = 0,+1,−1 denote successive phase steps, with no phase in the initially empty core or receiver. Initial occupancy is the same. Equal occupation does not fix energy or a common initial velocity. The Hamiltonian runs freely at unit contact strength. The octal π walk [first sees this orbit at step 41](WALK32.md). That integer specifies where to look in an external register scan. No digit or reinitialization enters the dynamics.

Use the two [registration events](REGISTRATION33.md). A positive-to-negative crossing of total current into B marks a local maximum of B power. The same crossing for the core contribution alone marks the end of a positive core-to-B pulse. Direct A–B links can carry current while that pulse is absent. These events define two observations, neither of which guarantees closure.

| Phase step | First B peak | First core turn | B peaks through 24 | Core turns through 24 | Gap variation B / core | Mean contact rate through 8 |
|---|---:|---:|---:|---:|---:|---:|
| 0° | 0.459580 | 0.867582 | 36 | 31 | 39% / 52% | 0.938520 |
| +120° | 0.423021 | 2.456838 | 34 | 28 | 34% / 53% | 0.944865 |
| −120° | 0.423013 | 1.246676 | 32 | 24 | 30% / 38% | 0.949331 |

Gap variation divides the population standard deviation of successive event intervals by their mean. Rates are averages of 400 fresh [instantaneous tangent measurements](CLOCKS33.md) at t = 0.02, …, 8. The disjoint reference rate stays exactly 1. With g = 0, m = +1, the mean contact rate also equals 1 and the first core turn remains late at 2.455678. The contact effect is not required for that delay. These local phase slopes do not by themselves measure proper time.

## Checking for an unobserved full return

An exact return up to common phase requires the normalized overlap |⟨z(0), z(t)⟩| / ‖z(0)‖² to equal one. Its maximum on the 0.02 grid between 0.5 and 24 was 0.497985, 0.487052 and 0.487275 respectively. The conserved norm is 0.75. Every contact radius is at most r* = 0.75/√2. The normalized speed is bounded by the maximum absolute row sum of the symmetric linear operator plus g r*/(1−r*), less than 17.32. The same bound applies to the rate of change of the overlap by Cauchy–Schwarz. The distance to the nearest sample is at most 0.01, adding less than 0.174 to each maximum. Thus grid spacing cannot plausibly conceal a full return within this interval. This is a numerical exclusion using sampled states with an analytic interpolation margin, without a rigorous solver error enclosure. A partial register can recur earlier than the full field. Later returns are open.

Run `node clock34.js`. The code bisects crossings 22 times on independent copies. Halving the observation interval to 0.01 gave the same event counts and changed the first two times, gap extrema and relative gap variation by less than 3 × 10⁻⁹. The maximum sampled norm or energy drift was below 10⁻⁹. Episodes briefer than both observation grids could still be missed.
