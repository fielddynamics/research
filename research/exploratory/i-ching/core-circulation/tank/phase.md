# Can a TIME drain generate a Newtonian clock field?

**Under the proposed calibration, a longitudinal sink phase would require a fractional lapse shift of −√2 times that phase.** This is a test of the model. A clock law and a source of the required size have yet to be obtained from the engine.

## Scalar calibration

Write A = Ja² > 0 for the positive band curvature coefficient and U = 3gn₀ for the uniform mean-field energy. These definitions assume an isotropic scalar band near a minimum and the proposed equation of state. A negative curvature at a band maximum would give a different stability problem. With the stated healing-length convention

    ξ² = A/U,      cₛ² = 2 A U/ℏ²,

so A = ℏ cₛ ξ/√2 and gn₀ = ℏ cₛ/(3√2 ξ). Inserting cₛ = c and ξ = ℏ/(mₑc) gives m* = ℏ²/(2A) = mₑ/√2. This fixes gn₀, not g alone unless n₀ is specified. The inverse match leaves a continuous family of a and J. The contact force of the present 134-coordinate model depends on r/(1−r) on pairs. The scalar band and equation of state are assumptions for comparison. Equating n₀ = 1 to the native contact radius 1 would put the latter at a singularity.

Using the uncorrected coefficient K = (17/13) α²¹, the numerical check in units.py yields

| Quantity | Result |
|---|---:|
| K | 1.749756 × 10⁻⁴⁵ |
| A | 8.632733 × 10⁻³⁹ J m² |
| gn₀ | 120.4436 keV |
| a = ξ, J | 361.3308 keV |
| a = ξ, J/(gn₀) | 3 |
| a = √K ξ, J/(mₑc²) | 4.041174 × 10⁴⁴ |
| a = √K ξ, J/(gn₀) | 1.714525 × 10⁴⁵ |
| Postulated volume flux per electron | 9.829716 × 10⁻⁶¹ m³/s |

For a = ξ a continuum core profile is unresolved at one lattice step. The other scale is much smaller than ξ and assumes a Planck-area normalization. Neither choice follows from the two matches. The bare value of G is 6.66647654 × 10⁻¹¹ SI, 1,172 ppm below the nominal 6.67430 × 10⁻¹¹. Multiplying by the proposed 1 + α/(2π) gives 6.67421905 × 10⁻¹¹, 12.13 ppm below nominal. This factor is a further hypothesis.

## What the continuum argument fixes

Let τₑ = ℏ/(mₑ c²). Assume an electron removes volume at 4πℏG/c² per second, and assume rates add in proportion to mass. Thus Γ(M) = 4πGMτₑ. These are independent physical inputs. Using measured G to set this rate calibrates the strength. Substitution of Paper 07 likewise transmits its assumptions.

Decompose the velocity into a longitudinal component v_L = (ℏ/m*)∇θ_L and divergence-free motion. Define θ_L by the divergence and the boundary condition θ_L → 0 at infinity. It is a single-valued velocity potential in phase units, distinct from a multivalued winding angle or an arbitrary global phase. For uniform carrier density and mass density ρ_M,

    ∇²θ_L = −(4πGm*τₑ/ℏ) ρ_M,
    θ_L(r) = GM/(√2 c² r)                 for a point mass,
    Φ_G = −√2 c² θ_L,
    N − 1 ≈ Φ_G/c² = −√2 θ_L,
    g_vector = −∇Φ_G = v_L/τₑ.

The Poisson source and boundary conditions fix θ_L. Requiring the Newtonian Poisson equation with the same sources and boundary conditions then fixes the proportional potential. The second requirement does not follow from the first. In particular an ordinary stationary condensate phase −μt/ℏ + θ_L(x) has the same local phase rate −μ/ℏ everywhere. A spatial phase offset alone does not slow a clock. A clock must be independently measured, insensitive to a common rephasing, and common to distinct probes. With a gauge connection, the longitudinal read must use the gauge-invariant velocity. A raw winding phase in a metric would be branch dependent.

At r = ξ the formal one-electron fractional shift is −K. The point-source exterior approximation is not controlled at that radius. Farther out it decreases as ξ/r. The scale of the inferred signal makes direct subtraction from 1 impractical in ordinary floating point. Report scaled response coefficients in a weak-source study.

## Limits on exactness

For v_r = −√(2GM/r), div v = −(3/2)√(2GM) r^(−3/2) outside the origin. A source-free exterior thus needs density proportional to r^(−3/2), which would make cₛ proportional to r^(−3/4) at fixed couplings. This excludes that flow under the stated assumptions. It is not a uniqueness proof over all emergent metrics.

For the radial point sink v_r = −Γ/(4πr²), the full steady GP phase equation includes m*|v|²/2. Exact constant density sets quantum pressure to zero, leaving an uncompensated r^(−4) term if the local interaction and external potential are constant. An external potential, more dynamics or a density response is needed. In the slow, far-field hydrodynamic approximation the relative density change is approximately −|v|²/(2cₛ²). Linear superposition is then a leading-order statement. The acoustic metric of long-wavelength excitations does not by itself supply the proposed linear lapse.

## A direct constraint from the closed engine

For a region Ω including every register and core coordinate of each cell in it, reciprocal hopping and the real local contact law give

    ∑ outward link currents = −dP_Ω/dt,
    mean outward current on [0,T] = [P_Ω(0)−P_Ω(T)]/T.

In a finite closed run full power is bounded, so the time-averaged divergence tends to zero. Any circulation or direct chamber bypass cancels from this total. On a connected finite graph with a fixed zero-mean reference the inverse Laplacian of that mean divergence also tends to zero. Thus a persistent monopole cannot come from the time-averaged total current under a fixed linear mapping of that current to velocity at uniform density. This does not rule out a different independently motivated source.

A focused test is to keep separate power budgets for the propagating gate sector and its complement. Measure whether conversion into other modes produces a reproducible quasi-steady sink in the observed sector with an identified supply or return route. Then solve for θ_L from those measured sources, hold the calibration fixed and predict clocks on cells excluded from the calibration. Compare the contact-sensitive and reference phase probes and two vacuum-matched accelerations. A failure of a common lapse, or loss of the source on extending the averaging window, rejects that source identification. A uniform common phase rotation must leave all predictions unchanged.
