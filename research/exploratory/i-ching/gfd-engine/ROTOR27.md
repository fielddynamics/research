# What does a circulating background change?

At one model time unit the [standing vortex](VORTEX17.md) more than doubles the mean projected power gain. **The channels become even less alike.** Their normalized volume falls by over six orders of magnitude relative to vacuum. The signed launch also loses its role as an isolated channel.

## A symmetry that filters phase mixing

Use the resolved periodic primitive pair at zero momentum, unit coupling and contact strength one. Perturb the rotating solution at μ = 10 in its co-rotating frame. Take the full 528-dimensional real Jacobian of the stationary equation and multiply it on the left by the map (x,y) ↦ (y,−x). Exponentiate this generator on all 42 quadratures of the [21 contrasts](singer27.py) in B₀, with no intermediate projection. In A₁ the raw 64-complex-coordinate response to a complex input u has the form

    A u + B conjugate(u).

For the digit permutation g sending (0,1,2,3) to (0,3,1,2), extend the action to both sites and the corresponding Origin triplets. The Hamiltonian and contact law respect g. Let ω = exp(2πi/3). Whenever gz = ωz, the combined operation g/ω fixes the background. The tangent flow therefore commutes with this operation. Both contrast frames are fixed by g, so the projected response must commute with multiplication by 1/ω. Since ω is nonreal, **QᵀB vanishes**. The argument also works for the conjugate character. This cyclic symmetry permits mixing *among* the 21 contrasts.

The computed carrier is within 1.14 × 10⁻¹¹ of its projection onto the ω character. We use that projection, whose stationary residual is below 2.5 × 10⁻¹³. At time one the unprojected carrier changes the full tangent result by less than 8 × 10⁻¹² in relative Frobenius norm.

## Power and volume

Let K be the projected 42 × 42 real map and p its squared singular values. We report their mean m and the [normalized volume](GRAVITY_UNITS.md) R = |det K| / m²¹. Its base-ten logarithm is half the sum of log₁₀(p/m). This equals zero for equal gains. For a complex-linear map |det K| equals the squared modulus of the complex determinant. No time or gain was fitted. The first time is one carrier period and the next two match the [vacuum test](channel27.py).

| Background | Time | m | log₁₀ R | Conjugate share in A₁ | Signed power outside χ |
|---|---:|---:|---:|---:|---:|
| Vacuum | π/5 | 0.016365 | −46.845 | 0 | 0 |
| Vortex | π/5 | 0.020383 | −48.402 | 14.54% | 99.67% |
| Vacuum | π/4 | 0.023615 | −38.705 | 0 | 0 |
| Vortex | π/4 | 0.035633 | −42.147 | 19.78% | 95.20% |
| Vacuum | 1 | 0.030289 | −30.730 | 0 | 0 |
| Vortex | 1 | 0.062611 | −37.083 | 20.54% | 65.88% |
| Reversed vortex | 1 | 0.062627 | −37.086 | 19.39% | 65.89% |

The conjugate share is ‖B‖² / (‖A‖² + ‖B‖²) in Frobenius norm before projection. After projection ‖QᵀB‖ stays below 5 × 10⁻¹⁵. The last column measures the fraction of projected power orthogonal to χ for a unit signed launch, averaged over its two quadratures. At time one that launch delivers 0.148637 total projected power on the vortex, versus 0.080507 in vacuum.

These finite-time perturbation gains depend on the background and detector. The tested vortex supplies no equal-gain explanation of α²¹. This experiment does not determine a stiffness ratio or a static gravitational response.

Run `OPENBLAS_NUM_THREADS=1 python -B rotor27.py`. The script checks time reversal at the generator, compares log volumes from singular values and LU, and at time one compares the sparse exponential action to a dense exponential. Their absolute Frobenius difference stays below 5 × 10⁻¹².
