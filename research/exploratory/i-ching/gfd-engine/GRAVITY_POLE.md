# A conditional long-range response in the periodic lattice

The resolved lattice has a quadratic band. Driving it at its edge produces a long-wave response with the same spatial power law as the Newtonian potential. **The drive frequency, source and detector have to be specified.** The signed exchange and the prepared TIME vortex have zero direct overlap with this mode at zero momentum. Using their tile densities as sources opens the response, with different strengths.

## What the engine measures

Use the [periodic 264-coordinate Hamiltonian](SPECTRAL.md) from the engine's four ports, with unit coupling and zero contact and depth terms. Denote the lowest eigenvalue at zero momentum by $E_0$ and the corresponding unit eigenvector by $u$. Its band has the [measured curvature](INERTIA.md) $b$ in $E(k)=E_0+b|k|^2+O(|k|^4)$. Inversion removes odd terms and tetrahedral symmetry forces the quadratic term to be isotropic.

Introduce a harmonic source at frequency $E_0-\delta$. A stationary response in that rotating frame solves

$$
[H(k)-E_0 I+\delta I]w=s.
$$

Take the source and detector to be the same vector $s$ on site 0 of the primitive pair. For small momentum the lowest band contributes $|u(k)^\dagger s|^2/[E(k)-E_0+\delta]$ to $s^\dagger w$. The other bands stay separated locally. The measured coefficient is

$$
R_s=\lim_{k\to0}|k|^2 s^\dagger [H(k)-E_0 I]^{-1}s
=\frac{|u^\dagger s|^2}{b}.
$$

This limit approaches the pole from nonzero momentum. It is not a bounded solution at exactly zero momentum. At fixed positive detuning the scaled limit is zero. In a continuum envelope with inverse Fourier measure $d^3k/(2\pi)^3$, the leading kernel is $R_s\exp(-r\sqrt{\delta/b})/(4\pi r)$. At resonance its gradient magnitude falls as $1/r^2$. This describes the contribution near zero momentum. Physical units, source normalization per volume, boundary conditions, a test-body coupling, and the sign of any force remain unspecified. A drive at the band edge is time dependent in the original frame.

## Which sources see it?

Compare the field amplitude $s=z/\|z\|$ with a hypothesized density drive $s_j=|z_j|^2/\|z\|^2$ whose entries sum to one. Each column uses its own normalization. The source and detector both change between columns.

| Site 0 source | Resolved amplitude | Resolved density | Uniform amplitude | Uniform density |
|---|---:|---:|---:|---:|
| Scalar origin | 0.195082 | 0.195082 | 0.234284 | 0.234284 |
| Real word 102 | 0.041628 | 0.041628 | 0.048739 | 0.048739 |
| Signed B launch | 0 | 0.041628 | 0 | 0.048739 |
| TIME vortex, either hand | 0 | 0.009213 | 0 | 0.010599 |

The simple lowest mode is invariant under tetrahedral relabeling. The [signed Pascal profile](TRANSFER_OPT.md) reverses under a transposition. The [vortex](SWIRL.md) sums to zero under the three rotations fixing TIME. Orthogonality removes both direct poles. Their densities lose those cancellations. Reversing circulation preserves the density exactly. A source proportional to density must be justified by a coupling law.

## Does the pole reward squared swing?

Write $a$ for the chamber A power fraction in the signed two-mode family. The normalized density on site 0 projects to

$$
q=u^\dagger s=q_B+(q_A-q_B)a.
$$

The resolved values are $q_A=0.07059927$ and $q_B=0.06455997$ in the engine orientation. By the [variance result](SWING.md), the mean is $(q_A+q_B)/2$ and the variance is $(q_A-q_B)^2D^2/8$. The mean is independent of swing. Applying the same densities simultaneously on both sites cancels even the fluctuating part because the two chamber coefficients swap. Furthermore, a linear frequency-resolved response cannot turn the varying component into a zero-frequency source. Treating variance as a static charge would add a rectification mechanism.

## Reproduction and scope

Run `OPENBLAS_NUM_THREADS=1 python -B gravity_pole.py`. The verifier compares [gravity_pole.js](gravity_pole.js) with independent diagonalization and full linear solves at three directions, three momenta and two interface laws. It checks symmetry, source overlap, density projection, positive detuning and the curvature from energy differences. The resolved run gives $E_0=-9.65251452$, $b=0.10012429$. Along $(1,2,3)/\sqrt{14}$ the scalar scaled responses at momentum magnitudes 0.05, 0.01 and 0.002 are 0.19541529, 0.19509537 and 0.19508258.

The [existing normalization bridge](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/G_NORMALIZATION_BRIDGE.md) requires a universal matter coupling and calibrated microscopic stiffness to test the proposed dimensionless combination $(17/13)\alpha^{21}$. The coefficient above varies with source and interface and supplies neither requirement. The [open-cluster probe](RESPONSE_LAW.md) tests a separate transient question.
