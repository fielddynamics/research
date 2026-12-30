# A standing nonuniform carrier without forcing

**The native nonlinear equation supports a stationary spatial contrast. A small perturbation grows.** At power 6 per primitive pair, successive axial layers carry 4.78610 and 1.21390 units of power. The prepared pattern survives free evolution in the carrier frame. Its persistence requires preparation and does not imply stability or spontaneous formation.

## How the four layers close

Use the same resolved ports and contact law as Study 16 with unit strengths and zero depth penalty. Each plane retains all 132 complex coordinates per site. The sign of a step along the first Cartesian axis is the first nonconstant Walsh character of the four port labels, namely $(1,1,-1,-1)$. Choose the zone edge $k_0=(\pi/2,0,0)$ so the four phases are $i$ times this character. The sublattice gauge $U=\operatorname{diag}(I,iI)$ makes $H_*=U^\dagger H(k_0)U$ real.

Write $z=(a,b)$ with each block real. For layers at integer positions $0,1,2,3$ and their translates by four, use

$$
\psi_\ell(t)= e^{-i\mu t}\,(a,-b,-a,b)_{\ell\bmod 4}.
$$

The amplitude changes sign after two layers, so power has period two. Contact shifts depend only on local magnitudes. This makes the construction an invariant subspace of the nonlinear lattice. The standing wave is stationary when

$$
(H_*+F(z)-\mu I)z=0,\qquad z^Tz=Q.
$$

Here $F$ puts $r/(1-r)$ on each contact of radius $r$. In the doubly degenerate lowest linear eigenspace we choose the unit vector with largest power on the first sublattice. A bordered Newton solve then adjusts the field and frequency at fixed total power.

| Pair power | Frequency | First layer fraction |
|---:|---:|---:|
| 1 | −9.38415246 | 0.798544 |
| 3 | −9.35063090 | 0.798226 |
| 6 | −9.31363338 | 0.797684 |
| 12 | −9.25293278 | 0.796478 |

At $Q=6$ the maximum radius is 0.22110. On the 24 extremal Pascal addresses in each chamber, summed over chambers, the successive layers carry 2.02875 and 0.56312 units of power. The alternating Yang Hui amplitude vanishes in each chamber to numerical tolerance. The positive support amplitude also vanishes on the dim layer despite nonzero power there. A read using only that overlap misses part of the spatial contrast.

## Nonlinear release and instability

The real-space test uses 24 periodic planes, or 3,168 amplitudes. It integrates the full equation in the frame rotating at the solved $\mu$. Removing this phase does not impose any force. The independently assembled plane Hamiltonian reproduces both the stationary equation and the action on a modulated field.

At wave number $k=\pi/12$ along the first axis, take the real and imaginary quadratures of a growing linear mode with frequency $0.07730419+0.01351713i$. For complex Fourier amplitudes $x,y$, solve $BAx=\omega^2 x$ and $y=Ax/(i\omega)$ using the phase and amplitude operators in the carrier gauge. Form the two real-space quadratures from the real parts of $e^{ik\ell}x$ and $e^{ik\ell}y$ with the four carrier signs. Normalize this perturbation to relative norm $10^{-4}$ and restore the total power. The linear prediction for relative field deviation is $10^{-4}\exp(0.01351713t)$.

| Model time | Nonlinear deviation | Linear prediction |
|---:|---:|---:|
| 0 | 0.0001000000 | 0.0001000000 |
| 40 | 0.0001717183 | 0.0001717183 |
| 80 | 0.0002948717 | 0.0002948717 |
| 100 | 0.0003864038 | 0.0003864038 |

The unperturbed control stays within relative error $10^{-8}$ throughout the sampled interval. The growing solution confirms an instability on this branch. The four-layer carrier exhibits spatial order but supplies no evidence that such order generically forms or attracts distant bodies.

Run **OPENBLAS_NUM_THREADS=1 python -B pattern17.py** to reproduce the stationary profiles and both integrations.
