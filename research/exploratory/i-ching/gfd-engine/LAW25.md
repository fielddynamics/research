# What sustains a local phase source?

**A positive mean source in a region of bounded perturbation power requires a net inward flux of that power.** A compensating sink elsewhere is compatible with this balance. A static phase tail alone cannot sustain a net source out to infinity.

## Keeping the boundary term

Use the real carrier $z$ and contact law of [Study 24](GRAVITY24.md). In its rotating frame write the perturbation as $v$ and set $d=f(z+v)-f(z)$ with the real contact multiplier repeated on both entries of each pair and zero elsewhere. The free equation is

$$
i\dot v=(h-\mu+\operatorname{diag}f(z))v+d\odot(z+v).
$$

For any finite set $R$ of whole sites, define perturbation power $Q_R=v_R^\dagger v_R$, the projected phase source $S_R=\sum_{a\in R} z_a d_a\,\mathrm{Im}\,v_a$ and outward perturbation flux

$$
J_R=-2\,\mathrm{Im}\,(v_R^\dagger h_{R,R^c}v_{R^c}).
$$

Here $a$ indexes components. The source projects the imaginary nonlinear remainder because the derivative of the contact multiplier times $z$ is real. In $\dot Q_R=2\,\mathrm{Im}\,(v_R^\dagger i\dot v_R)$ the internal Hermitian block and all real multiples of $v$ drop out. The surviving contact term is $-2S_R$. Thus on **every** window of length $T$,

$$
\overline S_R=-\frac{Q_R(t+T)-Q_R(t)}{2T}-\frac{\overline J_R}{2}.
$$

A finite transient can draw on storage. For fixed $R$ with sublinear change in $Q_R$, the flux alone determines the long-time mean if it exists. On a whole finite ball with zero exterior perturbation $J_R=0$, so bounded power permits sustained local sources only with compensation elsewhere. A drive added directly to $i\dot v_R$ contributes its own term $2\,\mathrm{Im}\,(v_R^\dagger F_R)$ to $\dot Q_R$.

## A condition at infinity

Suppose $\mathrm{Im}\,v=O(1/r)$ and $\mathrm{Re}\,v=O(1/r^2)$ uniformly in time at large distance $r$. This includes a pure phase shift $v=z(\exp(i\theta)-1)$ with $\theta=O(1/r)$. For real hopping, each crossing term involves one real and one imaginary factor and is $O(1/r^3)$. Only $O(r^2)$ terms cross a sphere since hopping is bounded and of finite range. Hence $|J_R|=O(1/r)$, even though the global perturbation power can diverge. With bounded power on every fixed ball, taking long-time means first and then increasing the radius forces the limiting net source to zero. Inferring a vanishing Fourier monopole also requires a regular zero-momentum limit, for example an absolutely summable mean source.

A bound on the **mean field** alone does not suffice. Correlated fluctuations can carry flux. Radiation, remote forcing and means taken on expanding regions require their own estimates. The identity by itself gives no acceleration law.

## Independent checks

[law25.py](law25.py) computes the time derivative from the difference of two native [engine forces](records19.py), sums directed hopping entries across each cut and evaluates contact projections separately. On a complex random state the largest instantaneous balance error is below $3\times10^{-15}$. The test also checks ordinary power continuity for $z+v$ on interior cuts.

**Steady control.** Clamp all four neighbors at $v=(0.1+0.2i)z$ and solve all 264 real stationary equations of the unforced center. The residual norm is $4.3\times10^{-14}$ or less. The center has $S=+0.00549585217$ and $J=-0.01099170434$. Conjugating the boundary and solution reverses both. The full-field flux is below $10^{-13}$ in magnitude because interference with the carrier cancels the perturbation flux. The clamps supply the boundary condition, so this demonstrates a driven local source.

**Free release.** Launch [the cropped seed](throat25.py) at the origin on a depth-two ball with zero exterior perturbation. DOP853 integrates $S$ and $J$ separately. At time 3 the measured quantities are

| Included layers | $\Delta Q$ | $\int S\,dt$ | $\int J\,dt$ |
|---|---:|---:|---:|
| 0 | −0.056193714 | −0.002028049 | +0.060249812 |
| 0–1 | +0.002635879 | −0.002072263 | +0.001508648 |
| 0–2 | +0.004144160 | −0.002072080 | 0 |

Across times 0.5, 1, 2 and 3 the largest absolute residual in $\Delta Q+2\int S\,dt+\int J\,dt$ is below $5\times10^{-12}$. This small ball tests the balance only.

Run `OPENBLAS_NUM_THREADS=1 python -B law25.py` for all values in increasing cut radius.
