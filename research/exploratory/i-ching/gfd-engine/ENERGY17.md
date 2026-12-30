# Does energy source a long-range scalar field?

**For both nonuniform fields the static energy response stays finite along the tested rays.** The circulating field also carries a small directed flow between sites. Its energy relative to the carrier has a direction-dependent long-wave response, even after subtracting the local power contribution.

## Measure the pole directly

Use the [circulating pair](VORTEX17.md) at $\mu=30$ and the [staggered pattern](PATTERN17.md) at $Q=6$. Let $w=(\Re z,\Im z)$ be the two real quadratures, $Q=w^Tw$ per primitive pair and $e=(-\Im z,\Re z)/\sqrt Q$ the unit common phase. For the staggered pattern take the real carrier in its sign-adjusted basis. With the [quadrature Hessian](MODES17.md) $M(k)$ equal to half the real second derivative of $E-\mu Q$, set

$$
D(k)=M(k)-M(0),\qquad
p=2w,\qquad h=D(k)w,\qquad s_E=\mu p+h .
$$

These are the gradients of power, energy relative to the carrier and energy, respectively. Assign half the bond energy to each endpoint as in [Study 16](INVARIANT16.md). The derivative with respect to each real quadrature contains the hopping at zero and at $k$, plus twice the local contact shift. Stationarity then gives the displayed $s_E$. The formula includes both quadratures even when the standing field is complex. Changing the arbitrary energy zero by $cQ$ changes $\mu$ by $c$ and leaves $h$ invariant.

For any gradient $s$ measure $\chi_s=s^\dagger M(k)^{-1}s$. This is twice the static response coefficient to a hypothetical linear source and can have either sign at a saddle. The quantity $k^2\chi_s$ would approach a nonzero constant for an inverse-distance scalar response in three dimensions. Here $k$ in the table is the magnitude of an axial wave vector.

| Carrier | $k$ | $\chi_p$ | $\chi_E$ | $k^2\chi_E$ | $k^2\chi_e$ |
|---|---:|---:|---:|---:|---:|
| Circulating | 0.002 | 0.0231364 | 20.822791 | 0.0000832912 | 9,571,354 |
| Circulating | 0.001 | 0.0231364 | 20.822791 | 0.0000208228 | 9,571,344 |
| Staggered | 0.002 | 178.9739 | 15,524.84 | 0.0620994 | 0.839738 |
| Staggered | 0.001 | 178.9895 | 15,526.22 | 0.0155262 | 0.839740 |

Halving the wave number reduces $k^2\chi_E$ by a factor of about four. The phase-sensitive control $k^2\chi_e$ stays nearly constant. The energy test holds on five sampled rays. The staggered state is unstable and its phase stiffness changes sign with direction. A static inverse there is a diagnostic of the operator. It does not imply that a held source would relax to that response. The energy record on the zero-stiffness cone can be checked directly in the amplitude sector, as shown in the [overview](PERSISTENT.md).

## Isolate the small phase eigenvalue

Set $P=I-ee^T$ and let $G_k$ invert $PM(k)P$ on the perpendicular subspace. Put $d=D(k)e$. The Schur complement gives

$$
L=e^Td-d^\dagger G_k d,\qquad
\chi_s=s^\dagger G_k s+
\frac{|e^Ts-d^\dagger G_k s|^2}{L},\qquad \chi_e=1/L .
$$

Where the phase is the sole zero direction, $G_k$ is bounded. On a ray with $L=b(n)k^2+o(k^2)$ and $b(n)\ne0$, a local phase-invariant gradient has $e^Ts(0)=0$. The numerator then vanishes at least quadratically. Both power and energy obey this condition. This cancellation applies even if the phase direction is strongly mixed with other coordinates.

The computation removes the tiny numerical phase residual by replacing $M(0)$ with $PM(0)P$, preserving its full perpendicular block. The four port differences are evaluated using $\exp(i k\cdot S_j)-1$ with the numerical function **expm1**. A bordered solve imposes the orthogonality constraint on $G_k$. This avoids trying to resolve a phase eigenvalue of order $10^{-19}$ by direct diagonalization.

## The directed contribution that survives

For the circulating solution the four port currents, in order, are approximately

$$
10^{-9}(-11.25090,\ 3.75030,\ 3.75030,\ 3.75030).
$$

Their sum vanishes. The vector $J=\sum_j S_j J_j$ is approximately $-1.50012\times10^{-8}(1,1,1)$. Each $J_j=-2\Im(z_0^\dagger C_j z_1)$ uses the resolved hopping block $C_j$. Because $h=D(k)w$ is itself first order, only its direct phase overlap contributes to the limit. Differentiating the hopping phases gives $e^Th=-ik(n\cdot J)/\sqrt Q+O(k^2)$ and therefore

$$
\lim_{k\to0}\chi_h(kn)=\frac{(n\cdot J)^2}{Q\,b(n)} .
$$

At $k=10^{-6}$ the computed responses along $(1,1,1)$ and $(1,-1,0)$ are $5.51184\times10^{-9}$ and $-4.53\times10^{-16}$, respectively. The latter tends to zero. The inverse stiffness agrees with the [independent scale test](SCALE17.md). This directional term is finite, with no scalar monopole. The statement uses the specified local energy assignment. Different partitions can change the gradient at first order.

Run **OPENBLAS_NUM_THREADS=1 python -B energy17.py**. The audit checks energy and power derivatives by finite differences in eight physical layers, compares the constrained and direct inverses at $k=0.1$, verifies five directional pole tests, and checks the flow formula independently against the four port currents.
