# What survives in a phase-invariant read?

**The conserved power and energy have finite static responses. The bond current has a finite but direction-dependent response.** Its long-wave tensor contains a longitudinal projector. In three spatial dimensions this can mediate a dipolar response falling as inverse distance cubed. The invariant reads tested here have zero inverse-distance monopole.

## Operating point and normalization

Use the [periodic branch](COLLECTIVE.md) at power $Q=6$ per primitive pair, contact and port strength one, zero depth penalty. Let $z=\sqrt Q u$ with $u$ a real unit vector, $\mu$ the carrier frequency, and $x,y$ the real-space amplitude and phase quadratures in the carrier frame. Each quadrature can have complex Bloch coefficients. Set

$$
 B(k)=H(k)+F-\mu I,\qquad A(k)=B(k)+D,
 \qquad \dot x=By,\quad \dot y=-Ax .
$$

Here $F$ is the stationary diagonal contact potential, and $D$ is its extra radial derivative times the background. The phase operator $B(0)$ has simple null vector $u$. The amplitude operator $A(0)$ is positive definite. The response convention used below contracts the **full real derivative** of a record with the inverse of $A$ or $B$. This is a probe of the quadratic form. A source term $-\lambda O$ in the Hamiltonian would give half this coefficient for $dO/d\lambda$, since the real energy Hessian is twice the operator used here. No external force is used to create the background response data.

## Scalar records and continuity

Take the [symmetric energy assignment](REGISTRATION.md), which gives half the hopping energy to each endpoint. Use phase $e^{ik\cdot r}$ at each physical site. The gradients of the power, energy and carrier-subtracted energy with respect to $x$ are

$$
 p=2z,\qquad e=2\mu z+B(k)z,\qquad e-\mu p=B(k)z.
$$

Indeed, varying the hopping terms gives $H(0)z+H(k)z$ and the contact variation adds $2Fz$. Each scalar response $s^\dagger A^{-1}s$ stays finite at zero wave number. Power approaches $239.73747$ and energy approaches $\mu^2$ times that value. The latter depends on the energy origin. The carrier-subtracted response vanishes as $O(|k|^2)$.

The outward power-current divergence has gradient $d=-2B(k)z$ with respect to $y$ by continuity. Its contracted response obeys the exact identity

$$d^\dagger B^{-1}d=4z^\dagger Bz=4Q b_f |k|^2+O(|k|^4).$$

Here $b_f$ is the phase curvature with internal coordinates frozen. Writing $V$ for the intersite part of $H(0)$, tetrahedral symmetry gives $b_f=-u^TVu/2=0.20259566$. The relaxed curvature $b=0.10039511$ includes the response of the other modes. Taking a time derivative of the energy record similarly gives a divergence gradient $-Be$ and a vanishing contracted response.

## Current response and the direction-dependent limit

For each port of displacement $S_l$, sum the outward currents $-2H_{ij}\operatorname{Im}(\bar z_i z_j)$ from site zero to the adjacent site, weight by $S_{l,a}$ and place the current at the bond midpoint. The gradient column $C_a$ is defined by $\delta J_a=C_a^\dagger y$ in Bloch space. Differentiating the bond phases yields

$$C_a(k)=-2i\,\partial_a H(k/2)z,$$

where the derivative is taken with respect to the argument before evaluation. For a Cartesian axial wave, the discrete divergence gives $d=-2i\sin(k/2)C_x$. Since $z^\dagger B(k)z=2Q b_f(1-\cos k)$ on that axis, the longitudinal response is exactly $4Qb_f$ wherever the inverse exists there.

For a general unit direction $n$ let $P=nn^T$. With $G=B(0)^+$ the perturbation formula for the soft eigenvalue gives

$$
 u^\dagger H'_a G H'_b u=(b_f-b)\delta_{ab},
 \qquad H_a'=\partial_a H(0).
$$

The left side is real and symmetric because all the derivatives are purely imaginary Hermitian matrices in the real carrier basis. The regular part of $C^\dagger B^{-1}C$ hence tends to $4Q(b_f-b) I$. The soft eigenvector starts as $u(k)=u-G\sum_b k_bH'_b u+O(|k|^2)$. Substitution into the midpoint gradient gives $u(k)^\dagger C_a(k)=-2i\sqrt Q b k_a+O(|k|^2)$. Dividing its outer product by the soft eigenvalue $b|k|^2+O(|k|^4)$ yields the remaining projector,

$$
 \lim_{q\downarrow0} C(qn)^\dagger B(qn)^{-1} C(qn)
 =4Q\left[(b_f-b)I+bP\right].
$$

Placing all four currents at their common source site instead multiplies each port's gradient by $e^{-ik\cdot S_l/2}$. The displayed limit is unchanged because the uniform phase derivative vanishes separately on each bond.

| Wave number along x | Longitudinal | Transverse | Divergence |
|---:|---:|---:|---:|
| 0.4 | 4.862296 | 2.426192 | 0.767650 |
| 0.1 | 4.862296 | 2.451077 | 0.048582 |
| 0.005 | 4.862296 | 2.452809 | 0.000122 |
| Limit | 4.862296 | 2.452813 | 0 |

The jump between longitudinal and transverse limits is $4Qb$, twice the phase stiffness. The continuum inverse transform of the projector, with measure $d^3k/(2\pi)^3$ and away from the source, is

$$
 -\partial_a\partial_b\frac{1}{4\pi r}
 =\frac{\delta_{ab}-3\hat r_a\hat r_b}{4\pi r^3}.
$$

This describes the contribution near zero momentum. Its angular average vanishes. Absolute normalization depends on the transform measure and, on a lattice, primitive volume. A susceptibility to a hypothetical current coupling does not show that the signed pattern spontaneously produces that coupling. A gauge field introduced by changing bond phases could also have a direct second derivative in the measured current.

Run **OPENBLAS_NUM_THREADS=1 python -B invariant16.py**. The verification compares a finite difference of the actual site energy, power and flux in an eight-layer periodic slab with the Bloch gradients. It checks the divergence identity, both current placements and four small-wave-number directions. The state and the contact law are those of the existing engine.
