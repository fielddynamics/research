# Can the oscillator use the 21 transmissions as a scalar source?

**An imposed phase drive reaches one long-range combination of the 21 contrasts. The alternating Yang Hui launch has zero overlap with it.** Neither a scalar matter charge nor its strength follows from the local oscillator gain.

## Measure the pole at the same two ports

Use the [real periodic carrier](GRAVITY24.md) of power six per pair with unit hopping and contact strength. Let X place the 21 orthonormal [Singer columns](singer27.py) on B0 and Y place them on A1. Impose a static force Xc in the phase equation and read Yᵀ times the displacement. This choice fixes the sign by solving Bδ = Xc. Write k for the magnitude of the Bloch vector.

The phase operator B has a simple zero at the unit vector u and curvature β = 0.1003951050. The amplitude operator A has a gap. The two limits follow from the spectral decomposition and the equality Xᵀu = Yᵀu = a by exchange symmetry.

    R = lim k² Yᵀ B(k)⁻¹ X = aaᵀ/β
        lim k² Yᵀ A(k)⁻¹ X = 0

The first limit has rank one and eigenvalue 0.88446342. A unit source and unit read along u itself yield 1/β = 9.960645. All numbers below include the k² factor and use the first coordinate axis.

| k | First phase singular value | Second | First amplitude singular value | Signed χ to χ, real part |
|---|---|---|---|---|
| 0.1 | 0.883463 | 7.576 × 10⁻⁴ | 7.819 × 10⁻³ | −1.054 × 10⁻⁶ |
| 0.01 | 0.884453 | 7.432 × 10⁻⁶ | 7.910 × 10⁻⁵ | −1.059 × 10⁻⁸ |
| 0.001 | 0.884463 | 7.430 × 10⁻⁸ | 7.911 × 10⁻⁷ | −1.059 × 10⁻¹⁰ |

## Which contrasts couple?

The carrier is invariant under simultaneously adding a common GF(4) element to all three address coordinates. Summing those four translations kills every Walsh character whose frequency coordinates do not sum to zero. The surviving projective lines number (4²−1)/3 = 5. In zero-based Singer order the signed overlaps are

| Index | 7 | 9 | 14 | 15 | 18 |
|---|---|---|---|---|---|
| a | −0.145735 | +0.040167 | +0.182634 | −0.175998 | +0.040167 |

The normalized alternating launch is exactly (q₉−q₁₈)/√2. Odd label exchange reverses χ while preserving u, forcing the cancellation. This excludes a monopole for that launch even though its [finite-time power](CHANNEL27.md) is nonzero. The adjacent overlaps at 14 and 15 have opposite signs. Their product divided by β gives −0.320167, the only nonzero entry along the cyclic shift in R. This is a signed susceptibility in the specified frame. Changing the relative phase of a source or read reverses its sign.

Weight the grade counts by the measured diagonal residues. The 17 positive directions sum to 0.552226 and the four negative directions to 0.332237. The positive trace divided by the signed trace gives **2.510248**. Equal weights would give 17/13. This test concerns a particular pole and grade assignment. A single mode can mediate scalar exchange but its rank alone says nothing about the microscopic origin of its coupling.

## What is missing from a gravity law?

The [contact identity](LAW24.md) gives μ(x) = x/(1+x) in a local conjugate drive. The [AQUAL construction](AQUAL23.md) also needs compatible gradients, collective work and an independent matter source. Its flux has zero derivative at zero drive, whereas the carrier phase has positive linear stiffness. The [trial phase stencil](AQUAL25.md) even gives opposite flux signs across consecutive cuts at time four for every positive drive scale. That test concerns a transient. The [free rotor balance](GRAVITY24.md) separately forces zero mean net phase source for bounded perturbation power under closed boundaries.

For example, in a dimensionless linear work convention with density κ|∇φ|²/(8π) + gρφ, a source and probe with the same coupling see strength g²/κ. Rescaling φ changes g and κ while preserving this ratio. Establishing it would require a normalized matter density, a source vertex and a reciprocal probe response. The imposed drives here supply none of these identifications.

If one assigns g²/κ = G mₑ²/(ℏc) = (17/13)α²¹ using the [serial intensity assumptions](GRAVITY_UNITS.md), the [Paper 07 value](ALPHA27.md) α = 28/3837 gives 1.74983236 × 10⁻⁴⁵ and G_tree = 6.66676759 × 10⁻¹¹ m³ kg⁻¹ s⁻². Using the CODATA 2022 α instead gives 6.66647654 × 10⁻¹¹ in those units. These conditional conversions enter only after the solves.

Run `OPENBLAS_NUM_THREADS=1 python -B source27.py`. The test checks the integer translation projection, the normalized signed launch, both gaps above the soft sector and the predicted residue along three axes and (1,2,3).
