# Do the internal clocks share one metric?

**Two signed clocks on the same lowest periodic state change frequency in opposite directions as the background power increases.** Their frequency ratio is invariant under a common change of time coordinate. An acoustic metric can describe the phase wave, but a single lapse cannot account for both clock shifts.

## Geometry seen by the phase mode

On the real stationary branch at power $Q$ per primitive pair use the [phase and amplitude operators](COLLECTIVE.md) $B$ and $A$ in the carrier frame. Set $u=z/\sqrt Q$, let $b$ be the relaxed curvature of the lowest phase eigenvalue, and define

$$
\rho=2Qb,\qquad C=2Q u^T A(0)^{-1}u=\frac{dQ}{d\mu},\qquad c^2=\rho/C .
$$

A long, small phase fluctuation $\varphi$ has quadratic action density $(C\dot\varphi^2-\rho|\nabla\varphi|^2)/2$. The spatial coefficient includes relaxation of the internal tiles. With $J=-iB'(0)$ along the first axis and $W=-B''(0)$, the independent computation uses

$$
b=-u^TWu/2-(Ju)^T[B(0)+uu^T]^{-1}(Ju).
$$

In three space dimensions, matching this action to a minimally coupled massless scalar gives the zero-flow line element

$$
ds^2=\sqrt{\rho C}\,(-c^2dt^2+d\mathbf{x}^2).
$$

This choice fixes the field normalization. The lapse, or local time conversion, is $N=\rho^{3/4} C^{-1/4}$. A speed measurement alone leaves a conformal factor free. A constant metric on each uniform state has zero curvature. A slowly varying medium would require a local approximation and its own evolution law.

## A test independent of the conformal factor

Let $X$ put the alternating Yang Hui pattern on each of the four chambers ordered as $A_0,B_0,A_1,B_1$. The [six-line pattern](PHASE_ALGEBRA.md) has 24 nonzero entries, so $X^T X=24I$. At zero momentum the background entries within each contact are equal, and the pattern puts opposite signs on that pair. The derivative of each contact radius therefore vanishes on $X$. Both $A(0)$ and $B(0)$ act on these signed probes by the same real matrix. In each inversion sector $s=\pm1$, identify chamber coefficients $(a,b,sb,sa)$. The [closed exchange block](RECTIFY.md) then reduces to

$$
K_s=\begin{pmatrix}3+f_A+2s/3&-2\\-2&3+f_B\end{pmatrix}-\mu I,\qquad
\Delta_s=\sqrt{16+(f_A-f_B+2s/3)^2}.
$$

Here $f_A,f_B$ are the two contact shifts on site zero. The frequency gap $\Delta_s$ does not depend on the choice of carrier frame. Launch the signed disturbance on $A_0$ and $s B_1$ only. The fraction of that perturbation's power received on the signed projections of $B_0,A_1$ is $16\sin^2(\Delta_s t/2)/\Delta_s^2$ in linear response. This is a measurable beat clock, invariant under a common phase rotation.

| Power | Acoustic lapse | Even gap | Odd gap | Even / odd |
|---:|---:|---:|---:|---:|
| 1 | 0.107980 | 4.056306 | 4.054055 | 1.000555 |
| 6 | 0.347531 | 4.058569 | 4.051880 | 1.001651 |
| 12 | 0.555825 | 4.060762 | 4.049852 | 1.002694 |

If both frequencies simply acquired the same redshift with fixed intrinsic rates, their ratio would be constant. It changes by about 0.214% between powers 1 and 12. The probes interact with the medium and their internal rates depend on that medium. This tests the proposed universal identification within the engine. It does not model physical atomic clocks in a gravitational field.

## A separate propagation check

For gapped modes minimally coupled to this metric, with no further derivative couplings, $\omega_j^2(k)=\omega_j^2(0)+c^2|k|^2+o(|k|^2)$. Compare the four signed modes at $Q=6$ with the phase mode on the very same background.

| Frequency at zero momentum | Coefficient of $|k|^2$ in squared frequency |
|---:|---:|
| 0 | 0.0100505 |
| 10.403638 | 5.556925 |
| 11.066961 | −3.068648 |
| 14.455519 | −0.160911 |
| 15.125530 | 0.919275 |

The negative coefficients describe downward bending of positive squared frequencies near zero momentum. They do not imply exponential growth there.

To reproduce this table set $M(k)=A(k)B(k)$. For each unit signed eigenvector $v$ at $k=0$, both operators have the same eigenvalue $\omega$, so $v$ is also a left eigenvector of $M(0)$ at $\lambda=\omega^2$. The code checks spectral isolation. Write $M(k)=M(0)+ikP+k^2L+O(k^3)$ along the first axis. The curvature coefficient is

$$
v^T L v+v^T P[M(0)-\lambda I+vv^T]^{-1}Pv.
$$

The calculation includes all intermediate modes. Run **OPENBLAS_NUM_THREADS=1 python -B metric16.py**. The verifier compares these coefficients to extrapolated eigenvalues along two directions from the independent Hermitian pencil $B(k)y=\omega^2 A(k)^{-1}y$. It also propagates the two clocks through the nonlinear JavaScript engine at perturbation amplitude $10^{-5}$, checking received power at four times and three background powers.
