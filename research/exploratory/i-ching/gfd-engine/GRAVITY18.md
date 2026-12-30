# Can a clock shift transmit a gravitational potential?

**On the periodic real background the two signed clocks shift in opposite directions in response to the same weak static energy perturbation.** Neither shift contains an inverse-distance term. The test differentiates the measured time of a local power maximum. It keeps the change of the internal field during the whole measurement.

## What would a gravitational clock need?

The [GFD coupled TIME-face note](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/gravity-time-recursion-bbp/02-g-time-face-lapse/G_TIME_FACE_LAPSE.md) identifies $\Phi=c^2\ln N$ for a static zero-shift metric. A common lapse would make the change of $\ln\nu$ the same for two clocks of fixed intrinsic frequencies. In a three-dimensional weak Newtonian limit, a local scalar source with nonzero total strength needs a static response proportional to $1/|k|^2$ at small spatial wave number. In particular $k^2\delta\ln\nu$ per unit source should have a nonzero limit. Only a spatially varying lapse can produce a relative acceleration in this test.

## Perturb the field before timing the exchange

Use the [two beat clocks](METRIC16.md) of the lowest real carrier $z=\sqrt{6}\,u$ per periodic pair. With unit resolved hopping, contact strength one and zero depth penalty, let $A(k)$ and $B(k)$ be its [amplitude and phase operators](GEOMETRY.md). Take the symmetric energy read which assigns half the shared bond energy to each endpoint. Its real gradient at the reference state is $s_E(k)=2\mu z+B(k)z$.

Hold a weak sinusoidal drive proportional to this gradient. In the rotating-frame energy the added term is linear in the real perturbation with coefficient $-2\lambda s_E$ in Fourier notation. The first-order change of the stationary real field per unit drive is

$$
d(k)=A(k)^{-1}s_E(k).
$$

The actual spatial displacement is $\lambda\operatorname{Re}[e^{ik\cdot r}d(k)]$ using the coordinate of each physical site. The drive is a susceptibility diagnostic. It has no second derivative and applies no direct clock multiplier. We leave the carrier frame fixed, take $k\ne0$ and then take the long-wave limit. This differs from changing the global energy at fixed total power. The absolute sign convention depends on the energy origin and the normalization of the drive.

Write $V$ for four normalized columns, one signed 24-word Yang Hui pattern in each chamber ordered $A_0,B_0,A_1,B_1$. The two probes start as $V(1,0,0,s)^T$ in the real quadrature, $s=\pm1$. The initial imaginary quadrature vanishes. At zero drive the signed receiver power in chamber $B_0$ is

$$
P_s(t)=16\sin^2(\Delta_s t/2)/\Delta_s^2,\qquad
\Delta_s^2=16+(f_A-f_B+2s/3)^2.
$$

Here $f_A,f_B$ are the two stationary contact shifts on the first site. The receiver is the signed projection of the infinitesimal probe, with the stationary background removed. The first nontrivial peak occurs at $T_s=\pi/\Delta_s$ and has curvature $P_s''(T_s)=-8$. We measure rate $\nu_s=1/T_s$. A peak is a defined clock event even if transfer is incomplete.

## Differentiate the event

The unperturbed probe $Y$ obeys the real quadrature equation with generator

$$
M(k)=\begin{pmatrix}0&B(k)\\-A(k)&0\end{pmatrix}.
$$

At zero drive $Y$ stays on eight real signed coordinates. A spatial perturbation $d(k)$ creates a first-order harmonic $Y_1$ with $\dot Y_1=M(k)Y_1+\delta M[d(k)]Y$ and $Y_1(0)=0$. The derivative of the local contact shift and of its radial Jacobian enters $\delta M$. We exponentiate the combined triangular matrix. For the receiver at the spatial origin, implicit differentiation of $\dot P_s(T_s)=0$ gives

$$
C_s(k)=\partial_\lambda\ln\nu_s
=\frac{\partial_\lambda\dot P_s(T_s)}{T_s P_s''(T_s)}.
$$

| Axial $k$ | $C_+$ | $C_-$ | $k^2 C_+$ | $k^2 C_-$ |
|---:|---:|---:|---:|---:|
| 0.1 | −0.208903 | 0.197516 | −0.002089 | 0.001975 |
| 0.01 | −0.216720 | 0.204562 | −0.00002167 | 0.00002046 |
| 0.002 | −0.216796 | 0.204631 | −0.0000008672 | 0.0000008185 |
| 0.001 | −0.216799 | 0.204633 | −0.0000002168 | 0.0000002046 |

The contrasting control $k^2 u^TB(k)^{-1}u$ approaches 9.96065. This control deliberately supplies a common phase reference. The two actual clock shifts remain finite and the ratio of measured rates changes with the drive. At $k=0.001$ the slope of $\ln(\nu_+/\nu_-)$ is about −0.42143. Even a common time rescaling could not remove the relative shift.

There is a general reason for the missing pole on this branch. The real energy template excites the amplitude sector, whose inverse is bounded near zero. The contact derivative is regular on the occupied background. A finite-time matrix exponential and its first derivative are analytic functions of the matrix entries, including at a zero phase frequency. Finally the curvature at each peak is nonzero. These facts bound the timing response of any such regular finite-time event with a smooth local read. An infinite waiting time at a threshold would invalidate the argument. Other backgrounds and additional physical fields require separate tests.

## Independent checks

At zero momentum $A(0)\partial_\mu z=z$. The limit of the event response must equal $2\mu\partial_\mu\ln\Delta_s$ on the uniform family. A power sweep and the independently computed compressibility give −0.21679938 and 0.20463361. The code checks four directions. Its static local-gap estimate agrees in the limit and differs at finite wavelength.

A separate 16-layer real-space solver recomputes the stationary fields at opposite drives of magnitude $10^{-6}$ and detects the first receiver peaks in time. At $k=2\pi/16$ its two slopes are −0.11105993 and 0.10907231, within $10^{-6}$ of the Fourier prediction. Run **OPENBLAS_NUM_THREADS=1 python -B gravity18.py**.

This rules out a universal interpretation of the complete measured shift on the tested branch. It does not exclude a smaller shared contribution in a different theory. There is no gravitational constant to infer from this response.
