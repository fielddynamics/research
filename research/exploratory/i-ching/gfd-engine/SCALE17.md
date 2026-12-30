# A tunable isotropic phase response

**The circulating state has an adjustable preferred direction in its phase response.** At one numerically located frequency, the leading static curvature becomes isotropic even though all twelve TIME edges still carry directed current. The energy response remains finite there.

## From the three signed pairs to an axial tensor

The [vortex preparation](VORTEX17.md) uses three cyclic permutations of distinct digits on the signed Pascal shell. Cycling the three nonzero face labels rotates the field by a common phase and cycles the spatial axes. Its distinguished direction is $s=(1,1,1)/\sqrt{3}$, the TIME direction of the tetrahedral frame. A real symmetric second-rank response respecting that rotation has the form

$$
b=b_\perp I+(b_\parallel-b_\perp)ss^T.
$$

Let $Q=z^\dagger z$ be pair power, $u=(\mathrm{Re}\,z,\mathrm{Im}\,z)/\sqrt Q$ and $e=(-\mathrm{Im}\,z,\mathrm{Re}\,z)/\sqrt Q$. Use the real quadrature operator $M(0)$ of the [mode calculation](MODES17.md), with the roundoff residual along $e$ removed. The two quadratures carry identical Bloch hopping. Write $G$ for the inverse on $e^\perp$, $j_a=-i\partial_a M(0)e$ and define

$$
b_{ab}=\tfrac12 e^T\partial_a\partial_b M(0)e-j_a^TGj_b,
\quad w_a=j_a^TGu,\quad d=u^TGu .
$$

The derivatives use the signed tetrahedral port displacements directly. The phase stiffness for a physical phase angle is $2Qb$ per pair and $dQ/d\mu=2Qd$. The unit phase gradient used in [the energy audit](ENERGY17.md) gives $\lim_{k\to0}k^2\chi_e(kn)=1/(n^Tbn)$ for a unit direction $n$.

For time dependence $\exp(-i\omega t)$, solve $(M(kn)-i\omega J)v=0$ with $J(x,y)=(y,-x)$. Since $Je=u$, the first-order off-diagonal term connecting $e$ to its complement is $i(kj_n-\omega u)$. Eliminating the complement leaves $k^2 n^Tbn+2k\omega w^T n-\omega^2d$ to second order. The two frequency slopes are

$$
c_\pm(n)=v_n\pm\sqrt{v_n^2+n^Tbn/d},\qquad v_n=w^Tn/d .
$$

The drift term can survive even when $b$ is isotropic.

| Carrier frequency | $b_\parallel$ | $b_\perp$ | $b_\perp/b_\parallel$ | $c_+$ along x |
|---:|---:|---:|---:|---:|
| 10 | 1.050e−5 | 4.987e−6 | 0.475 | 0.024098 |
| 11.53361723 | 4.472e−6 | 4.472e−6 | 1.000 | 0.023830 |
| 12 | 3.558e−6 | 4.133e−6 | 1.162 | 0.023529 |
| 15 | 1.015e−6 | 2.206e−6 | 2.174 | 0.020660 |
| 20 | 2.069e−7 | 7.765e−7 | 3.753 | 0.015929 |
| 24 | 7.542e−8 | 3.737e−7 | 4.955 | 0.013093 |
| 30 | 2.175e−8 | 1.458e−7 | 6.704 | 0.010085 |

## What changes under a longer wavelength?

The signed contrast $b_{xy}$ changes sign between frequencies 10 and 12. A numerical root solve gives $\mu=11.53361723$, $Q=5.085595$, $b\simeq4.471685\times10^{-6} I$ and $v_x\simeq-1.476\times10^{-6}$. We tuned this additional point to test a hypothesis. Its selection by free dynamics remains open. It does not have the integer existence certificate of the six original samples.

At this point, doubling the wavelength along x changes $k^2\chi_e$ from 223,659 to 223,637, consistent with a constant. Over the same change from $k=0.02$ to $0.01$, the symmetric site energy gives $k^2\chi_E$ of 0.008522 and 0.002131. Its response $\chi_E$ stays close to 21.3053. The axial and transverse tests along $s$ and $(1,-1,0)/\sqrt2$ reproduce the same scaling. Isotropy of the pole accessible to a phase reference therefore leaves the gravitational source test unsatisfied. There is no basis here for assigning an absolute gravitational coupling.

Run **OPENBLAS_NUM_THREADS=1 python -B scale17.py**. The audit compares the compression coefficient with a centered power difference, the slopes with all 528 dynamical eigenvalues at finite wave number and the phase susceptibility with independent constrained solves at frequency 30. These are local response checks. They leave arbitrary-wave-vector stability and other branches open.
