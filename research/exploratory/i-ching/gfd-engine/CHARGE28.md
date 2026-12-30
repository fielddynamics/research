# What happens to a mechanical response when one direction is blocked?

**A change in contact strength produces a reciprocal energy response across the two ports. Its static phase charge is exactly zero, including with the full frame open.** An externally imposed phase force does reach the pole. Its residue survives every single pin with positive long-wave curvature.

The [atomic reconstruction note, sections 6 and 7](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/ATOMIC_INVERSE_RECONSTRUCTION.md) asks whether an actual source needs the entire frame. We vary a term of the oscillator energy and allow all unconstrained amplitudes to settle. The variation is a material probe. Identifying it with rest mass would require a separate physical argument.

## Recompute the carrier

Use the [Study 27 ports](SOURCE27.md) X on B0 and Y on A1. Block a unit direction v = Xc by requiring vᵀz = 0 in every cell, on both quadratures. Write V for an orthonormal basis of the allowed space. For each pin solve the stationary equations again at Q = 6, using the full contact radii of the lifted carrier z = √6 u. The common phase remains a symmetry. The carrier frequency μ and profile can both change. Simply projecting the old Hessian could erase the phase zero whenever vᵀu was nonzero.

In reduced coordinates let b = Vᵀu. Write B and A for the phase and amplitude Hessians of E − μQ divided by two, as in [Study 24](GRAVITY24.md), compressed with V. Each B(0)b vanishes to numerical precision. The amplitude gap and the second phase eigenvalue are positive at zero momentum. We compute the full curvature tensor by second-order perturbation and check its smallest eigenvalue against a direct Bloch solve at |k| = 0.003 along the corresponding principal axis. Positive curvature addresses local long-wave stability only.

## Two independent energy probes

Change the coefficient g of the native contact energy on either port, starting at unity. Each port contains twelve pairs. For a pair e with r = ‖zₑ‖/√2,

    Eₑ = 4g [−log(1−r) − r − r²/2]
    ∂g (∇z Eₑ / 2) = zₑ r/(1−r).

Collect those forces in the real reduced vectors Fₓ and Fᵧ. Both phase derivatives vanish on the real carrier. More generally any differentiable perturbing energy invariant under common phase obeys dE(exp(iθ)z)/dθ = 0. Differentiating this identity in its coefficient gives zero force overlap with the common phase mode. A phase torque would require additional physics or an external reference.

For a static spatial modulation at nonzero k the mixed derivative in the limit k → 0 follows by eliminating the amplitude displacement. A strictly uniform perturbation at fixed power also needs a frequency shift enforcing bᵀδz = 0. With M = A(0)⁻¹,

    mixed = −2 Fᵧᵀ M Fₓ
    fixedQ = −2 Fᵧᵀ [M − (Mb)(Mb)ᵀ/(bᵀMb)] Fₓ.

Each derivative is symmetric under exchanging the two controls. The sign change below comes from the power constraint. A centered difference of the settled Y contact energy after changing gₓ by ±0.0001 reproduces fixedQ within 2 × 10⁻⁹ for the full carrier and pins 0, 7 and 14.

As a separate control, add coefficients multiplying ‖Xᵀz‖² and ‖Yᵀz‖². Their forces VᵀXXᵀz and VᵀYYᵀz directly select the contrast spaces. The corresponding mixed derivative is called contrast below. For the external phase drive the axial pole norm is ‖Yᵀu‖ ‖Xᵀu‖ / |βₓₓ|. This is the leading singular value after multiplication by k². The two overlaps can differ under a pin.

| Configuration | mixed | fixedQ | contrast | Phase pole norm |
|---|---:|---:|---:|---:|
| Open | −0.033741 | 0.005324 | −0.842225 | 0.884463 |
| 20 Singer pins with positive curvature | −0.033741 to −0.010122 | 0.001543 to 0.005324 | −0.842225 to −0.364668 | 0.815887 to 1.833336 |
| 21 pins in a rotated frame | −0.036620 to −0.027849 | 0.004211 to 0.008179 | −0.842115 to −0.659583 | 0.832872 to 2.062935 |
| 21 cosine pins | −0.036895 to −0.025783 | 0.004247 to 0.006566 | −0.849347 to −0.551083 | 0.828596 to 1.170139 |
| Singer pin 14, unstable | −0.024928 | 0.004522 | −0.214717 | 4.604186 |

Indices start at zero. The viewer uses the same cosine basis for the vacuum and carrier tests. A further rotated frame uses QR of a Gaussian matrix with seed 28. Rewriting the same pin in a new basis preserves its physical projector. These rotated pins change the blocked directions themselves. Pin 14 has minimum curvature −0.0110793, so the last row describes a saddle. Pin 7 retains positive curvature and changes μ from −9.566928 to −9.372437. For pin 7 halving axial k from 0.002 to 0.001 changes k² times the contact derivative magnitude from 4.049 × 10⁻⁸ to 1.012 × 10⁻⁸. The scaled phase response stays near 1.833336.

## Common suppression and its limit

Add (1/t − 1)‖Xᵀz‖² to the energy. This tests a common penalty with t = 1 open. It gives no calibration of t as a transmitted amplitude. All sampled t from 0.1 down to 0.00005 have negative curvature in at least one direction. Their uniform solutions describe only a stationary branch. Halving t from 0.0001 to 0.00005 multiplies the phase pole norm by 0.49962 and the contrast derivative magnitude by 0.25003. The contact derivative approaches −0.00103281 when all 21 contrasts are removed. Other coordinates of B0 still carry contact energy.

The single-pin tests already exclude an all-directions requirement for the measured nonzero responses. The contact phase charge vanishes even at full rank and cannot provide a nonzero determinant calibration. These experiments leave a source tied to some additional registration mechanism open. No strength for gravity follows from the penalty sweep.

Run `OPENBLAS_NUM_THREADS=1 python -B charge28.py` to write `../scratch/det28/charge28.json`.
