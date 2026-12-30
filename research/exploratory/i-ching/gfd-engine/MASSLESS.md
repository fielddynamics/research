# Which modes have a static inverse-distance response?

**The unforced vacuum at unit hopping has no zero-frequency mode near zero momentum. A periodic signed Yang Hui background has a soft phase wave, but a phase-invariant energy perturbation cannot source its leading pole.** Adjusting the hopping or supplying an oscillating drive changes which modes can respond.

## A common test

Use the [periodic 264-amplitude lattice](SPECTRAL.md) and its physical-position Bloch convention. For a static response matrix $A(k)$ and identical input and output template $s$, measure

$$
R_s=\lim_{q\to0}q^2s^\dagger A(qn)^{-1}s,\qquad \|n\|=1.
$$

An isotropic nonzero $R_s$ is the coefficient of the inverse-square momentum pole associated with a $1/r$ continuum kernel. It says nothing by itself about who supplies the drive or how test bodies move. Three templates on site 0 are the scalar origin, the signed B tile density $\chi^2/24$ of unit sum and the signed B wave $\chi/\sqrt{24}$ of unit norm. Here $\chi$ is the alternating [six-line Yang Hui pattern](LINE_GATE.md). The density is a proposed forcing vector in these tests. The evolution has no instruction to inject it.

| Background and static operator | Scalar origin | B density | B wave |
|---|---:|---:|---:|
| Vacuum, $H(k)$ at unit hopping | 0 | 0 | 0 |
| Vacuum, $H(k)-E_0I$ at the imposed lowest edge | 0.195082 | 0.041628 | 0 |
| Vacuum, $H(k)$ at $\kappa=1.0605863492\ldots$ | 0.054818 | 0.116779 | 0 |
| Vacuum, $H(k)$ at $\kappa=5/2$ | 0 | 0 | −27.684309 |
| Signed stationary wave, amplitude operator | 0 | 0 | 0 |
| Signed stationary wave, phase operator | 0 | 0 | 0.877652 |

The negative sign is a band curvature effect. It does not establish attractive acceleration.

## Exact vacuum obstruction and two ways around it

At zero background the contact derivative is zero. Both the resolved and uniform matrices $36H(0)$ have integer entries and rank 264 modulo 1009. Thus both are invertible, excluding a zero flat band too. Their smallest absolute frequencies are about 0.01750135 and 0.19605641. Continuity suffices to exclude the static pole locally. In fact the intersite block has absolute row and column sums at most one, giving $\|H(k)-H(0)\|\le\sqrt3\,|k|$ at unit hopping. This test concerns the origin of the Brillouin zone. It does not classify every finite-momentum crossing.

One can impose the [oscillating band-edge drive](GRAVITY_POLE.md) at $E_0=-9.65251452\ldots$. Alternatively keep zero frequency and vary the hopping. At zero momentum use the five equality classes of the physical face, channel and subchannel digits in each chamber. Together with the scalar origin these give 11 coordinates per site. Combine the sites evenly under spatial inversion, which interchanges chambers. The restricted determinant vanishes at

$$
161\kappa^4+2244\kappa^3-126180\kappa^2+648000\kappa-548208=0.
$$

The script checks invariance on the two coefficient matrices and certifies the determinant up to a nonzero constant at 12 integer arguments, sufficient for degree at most 11. There is a root between 1.060 and 1.061, and the derivative is positive throughout this interval. In a separate alternating sector the vector with chamber multipliers $(3,2,-2,-3)$ times $\chi$ and empty origins is an exact null vector at $\kappa=5/2$. Neither coupling is selected by the native equations tested here.

## Signed stationary wave

Use the real [signed periodic background](METRIC_TEST.md) $z$ at $a=1/4$ in its own rotating frame, with $\mu=0.94730738035\ldots$. Split perturbations into real-space amplitude and phase quadratures before the Bloch transform. Their equations are $\dot x=L_-y$ and $\dot y=-L_+x$, with

$$
L_-(k)=H(k)+\operatorname{diag}(f-\mu),\qquad L_+(k)=L_-(k)+2B.
$$

Here $f_i=|z_i|/(1-|z_i|)$ on the opposite-sign contacts and zero elsewhere. $B$ is the real pairing block. Global phase symmetry enforces $L_-(0)t=0$ for $t=z/\|z\|$. The phase zero is numerically simple and $L_+(0)$ has minimum absolute eigenvalue 0.02239607. The phase curvature $\beta=0.2421079172$ and $\alpha=t^T L_+(0)^{-1}t=2.479854779$ yield a soft wave. Projecting $L_-(k)y=\omega^2 L_+(k)^{-1}y$ along $t$ gives

$$
\omega^2=\frac{\beta}{\alpha}|k|^2+o(|k|^2),\qquad
\sqrt{\beta/\alpha}=0.31245780.
$$

This speed describes one branch. Other modes of this background grow, as the stability test shows. A static inverse is a formal susceptibility here, without an assumption of relaxation.

The key restriction concerns the quadrature of the source. For a differentiable phase-invariant local energy $F$, differentiating $F(e^{i\theta}z)=F(z)$ at zero gives $\nabla F\cdot(iz)=0$ in real coordinates. Its phase force therefore has zero overlap with the phase zero mode at $k=0$. A local phase-invariant detector also has zero leading overlap. A diagonal density perturbation has only an amplitude force on this real background. To obtain the last entry in the table one must instead drive the signed **phase** direction explicitly. This distinction persists even though the carrier frequency is fixed by the chosen background.

## Verification

Run **OPENBLAS_NUM_THREADS=1 python -B massless.py**. The script reconstructs hopping blocks from the live JavaScript star and compares them to the independent area tables. For a simple zero $u$ it computes the quadratic coefficient by second-order perturbation theory, verifies an isotropic tensor and evaluates $R_s=|u^\dagger s|^2/\beta$. It compares the limits to direct solves at four directions and three momenta using Richardson extrapolation. It also checks the soft speed against the full squared frequency matrix at two small nonzero momenta.
