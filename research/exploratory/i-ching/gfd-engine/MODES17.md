# One soft mode and two different stability tests

**Both nonuniform carriers have a single static null direction at zero perturbation momentum, the common phase.** The staggered carrier amplifies transverse perturbations even at arbitrarily long wavelengths according to its calculated curvature. The circulating state passes the sampled axial stability tests.

## Staggered pair at power 6

Use the real gauge of [the staggered solution](PATTERN17.md) and measure momentum $k$ relative to the carrier. Apply [Study 16's stationary linearization](GEOMETRY.md) in that gauge. For real and imaginary perturbations $x,y$, the Bogoliubov–de Gennes equations are

$$
\dot x=B(k)y,\qquad \dot y=-A(k)x,\qquad
B=H_{\mathrm{gauged}}+F-\mu I,\qquad A=B+D.
$$

$F$ is the diagonal contact shift and $D$ is its radial derivative contribution. At zero momentum each block has one negative eigenvalue. The phase vector $u$ spans the kernel of $B(0)$, and $A(0)$ is invertible. Since these forms are indefinite, we diagonalize the general matrix $AB$ for $\omega^2$, retaining complex roots. The second smallest $|\omega|$ at zero momentum is 0.03556888. Negative static directions alone need not imply exponential growth.

Along unit vector $n$, write $j_n=\partial_n H_{\mathrm{gauged}}(0)u/i$, and let $G=B(0)^+$. Eliminate the first-order correction to the phase mode in $By=\omega^2 A^{-1}y$. Its quadratic coefficient is

$$
\lim_{s\to0}\frac{\omega^2(sn)}{s^2}=
\frac{u^T\partial_n^2H_{\mathrm{gauged}}(0)u/2-j_n^TGj_n}
{u^TA(0)^{-1}u}.
$$

On the $x,y,z$ axes this gives $0.15967087,-0.00152834,-0.00152834$. The transverse growth starts as $0.03909\,|k|$. The axial wave propagates at small momentum but develops a complex frequency pair at finite momentum. At $k=\pi/12$ the two low positive-real-part frequencies are $0.07730419\pm0.01351713i$. A direct 528-coordinate generator verifies the growth rate independently of the squared eigenproblem.

## Circulating pair at frequency 30

For the [complex circulating state](VORTEX17.md), form the coupled real-quadrature half-Hessian $T(0)$, with contact corrections spanning both quadratures. Hopping is real in real space, so

$$
T(k)=T(0)+\operatorname{diag}(\Delta H,\Delta H),\qquad
\Delta H=H(k)-H(0),\qquad
\partial_t\begin{pmatrix}x\\y\end{pmatrix}
=\begin{pmatrix}0&I\\-I&0\end{pmatrix}T(k)
\begin{pmatrix}x\\y\end{pmatrix}.
$$

The normalized phase vector $p=(-\operatorname{Im}z,\operatorname{Re}z)/\|z\|$ has residual about $3\times10^{-12}$. To avoid mistaking roundoff for an additional mode, project $T(0)$ on both sides with $I-pp^T$ before adding hopping. The nearest nonzero static eigenvalues have magnitude 0.000325106 in a doublet. The first nonzero dynamical frequency at zero momentum is much larger, 0.54798467. The phase and its generalized partner count as one dynamical branch. The zero-momentum growth read excludes this symmetry pair. Computed growth below $2\times10^{-5}$ is unresolved.

| Axial wave number | Staggered growth | Staggered transverse growth at same magnitude | Circulating axial soft frequency |
|---:|---:|---:|---:|
| 0.05 | unresolved | 0.001956 | 0.000504 |
| 0.10 | 0.010138 | 0.003916 | 0.001007 |
| 0.20 | 0.014034 | 0.007870 | 0.002004 |
| 0.50 | unresolved | 0.019868 | 0.004835 |

These are selected directions and momenta. They cannot exclude growth elsewhere or establish nonlinear stability. The two carriers have different powers and frequencies. This comparison tests for an extra soft mode on each state individually.

Run **OPENBLAS_NUM_THREADS=1 python -B modes17.py**.
