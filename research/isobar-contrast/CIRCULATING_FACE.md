# A circulating face selects a neighbor

The [axial response calculation](AXIAL_READ.md) links these lateral rates to the drive at the lower center and follows the signal to the opposite end of the cell.

**Conditional result in the 33-amplitude Stage VII cell.** Prepare a vortex with its axis normal to one tetrahedral face. Increase the amplitude on one of the three outer tiles, keep the other two fixed initially and scale the rest of the cell to conserve total occupation. **One neighbor initially grows and the other shrinks at exactly equal rates.** Reversing the circulation interchanges them. No additional bonds or fitted coefficients are needed.

![Initial split and subsequent response to a pulse on the first tile](circulating-face.png)

[Native cell](../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py) · [Python calculation](verify_circulating_face.py) · [Results](circulating-face.json) · [Scalar-state control and nuclear comparison](SIDE_COMPETITION.md)

## State and loading protocol

Use the existing circular branch at unit occupation, gain $g=1$ and frequency $11/10$. Let $i$ be the selected face and $j=1,2,3$ enumerate its three remaining labels in a chosen cyclic order. The sign below depends on this convention. For circulation sign $\sigma=\pm1$, take

$$
q_i=0,\qquad q_j=\frac{2}{\sqrt3}\exp\left(\sigma\frac{2\pi\mathrm i(j-1)}3\right).
$$

With the native tetrahedral sign matrix $S$, the circular axis vector is $S^\top q/4$. Its real and imaginary parts span the plane perpendicular to $S_i$. Insert this vector into the existing even embedding with the original mode $X=(1/3,1,-4/15)$ normalized by $\sqrt{X^\top G X}$. The three outer amplitudes have equal magnitudes and phases separated by 120°. The chosen central tile has zero amplitude. This is a prepared state, not a derivation of spontaneous circulation.

Change the three positive magnitudes from $r_0$ to $r_j=r_0+s_j$ while retaining their phases. Multiply all other amplitudes by $\sqrt{(1-\sum_j r_j^2)/(1-3r_0^2)}$. Require $\sum_j r_j^2<1$. The load is externally imposed. The cell then evolves under its original equations.

## Exact initial law

For a site $z_j=r_j e^{\mathrm i\theta_j}$ the native equation $\mathrm i\dot z=(H_0+gV)z$ gives

$$
\dot r_j=\operatorname{Im}\left[e^{-\mathrm i\theta_j}((H_0+gV)z)_j\right].
$$

The central term is zero at loading. The opposite-chamber input $(Vz)_j$ before loading equals $z_j/10$ on the chosen face. It remains parallel to that tile's phase when the other sites are scaled. Even a change of the real nonlinear gain therefore contributes zero to this initial radial rate. The two bonds to the other lateral tiles each have weight $-1$. Their imaginary parts give

$$
\boxed{\dot{\mathbf r}(0)=
\sigma\frac{\sqrt3}{2}
\begin{pmatrix}
0&-1&1\\
1&0&-1\\
-1&1&0
\end{pmatrix}\mathbf s.}
$$

The coefficient is $\sin(120^\circ)$ times the native lateral bond magnitude. The law holds for finite permitted loads at the instant of release. For $\mathbf s=(\epsilon,0,0)$ the rates are $(0,+\sigma\sqrt3\,\epsilon/2,-\sigma\sqrt3\,\epsilon/2)$. The rates of **occupation** $r_j^2$ are $2r_j\dot r_j$. The total lateral occupation has zero first derivative because the matrix is skew-symmetric and annihilates the uniform vector.

## What the third-order rotation retains

Let $R$ advance the three lateral labels by one, $Q_3=(I+R+R^2)/3$ and $C_\sigma=\sigma\sqrt3(R-R^2)/2$. Then

$$
Q_3C_\sigma=0,\qquad C_\sigma^\top C_\sigma=\frac94(I-Q_3).
$$

The rotational average keeps the common amplitude. The initial flow acts entirely on the two independent differences. The squared flow measures their size, yet cannot tell which neighbor was favored. For a three-address rotation orbit the same algebra applies to the averaging operator in the [three-sweep calculation](THREE_SWEEPS.md). A physical face's lateral tiles form such an orbit for the rotation fixing that face. The global address rotation also moves the other faces, so a local three-tile law cannot simply be assigned to all 21 orbits without specifying their dynamics.

There is no energy term $\mathbf s^\top C_\sigma\mathbf s$ that could be added to the earlier mass formula. It vanishes identically. The orientation is encoded in a signed response, and a binding prediction would require a mechanism coupling the subsequent dynamics to a stationary energy.

## Does the selection persist?

The initial equation is not a closed three-site evolution. The phases, center and rest of the chamber can all change. We propagated the full linearization around the rotating solution and independently differenced two full nonlinear trajectories with initial loads $\pm10^{-5}$. The entries below are changes in magnitude per unit initial pulse on side 1, with positive circulation.

| Model time | Side 1 | Side 2 | Side 3 |
|---:|---:|---:|---:|
| 0.1 | 0.96337 | 0.09120 | −0.05916 |
| 0.5 | 0.84357 | 0.25880 | −0.14056 |
| 1.0 | 0.52643 | 0.41116 | −0.05021 |
| 1.5 | 0.32349 | 0.16460 | 0.06805 |
| 2.0 | 0.18021 | 0.08280 | 0.32583 |

The suppressed side first returns to zero response near time 1.13111. The neighbors first cross after release near 1.66636. Both numbers are dimensionless. Reversing circulation exchanges the neighbors throughout the numerical interval $0\le t\le3$. A closure rule that samples the response after a delay needs an independently determined time scale. Reading it at different times can change which side appears favored.

The [matched scalar family](SIDE_COMPETITION.md) gives identical neighbor responses under the same loading protocol. That control distinguishes a circulating state's directional selection from a common gain change. The circular branch has a [negative fixed-norm energy curvature](PARITY_RESPONSE.md#a-separate-test-on-the-circulating-state). The pulse test establishes neither ground-state stability nor a discrete nucleon placement rule. The separate static nuclear trial was less accurate than the mass-only reference.

## Reproduction

~~~sh
cd research/isobar-contrast
OPENBLAS_NUM_THREADS=1 python verify_circulating_face.py --json circulating-face.json --figure circulating-face.png
~~~

The verifier checks the initial law for 53 load vectors per face, chamber and circulation sign, making 848 cases. It also verifies both propagation directions on face zero of TetA at 601 sample times, compares linear and nonlinear results to absolute tolerance $10^{-7}$ and checks norm conservation.
