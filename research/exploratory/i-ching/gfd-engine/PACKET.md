# A moving probe near a signed source

In the 17-cell open cluster the probe launched inward **moves less far inward** in the presence of the central Yang Hui pattern. Its instantaneous acceleration relative to vacuum changes sign. At a fixed time it depends on the probe phase and direction.

## Preparation and measurement

The central B chamber carries $\chi/2$, the alternating 24-tile pattern of the [six-line register](LINE_GATE.md), with power 6. The contact strength and resolved port coupling are both one. No force term has been added.

The probe occupies two adjacent cells at $x_1=S_0$ and $x_5=S_0-S_1$. Take the lowest periodic linear mode at zero momentum, normalize its two sublattice halves separately and place them on their respective sites as $u_1,u_5$. Use the unit perturbation

$$
w(0)=e^{i\phi}(u_1-i d u_5)/\sqrt2,\qquad d=\pm1 .
$$

The axis $a=x_5/\sqrt8$ points outward from the source. The initial projected position is $3/\sqrt2$ and velocity is $-0.143858808\,d$ from the intercell probability current. Thus $d=1$ launches an inward packet and $d=-1$ an outward one. A common phase rotation preserves the initial density and velocity. This compact packet spans a range of momenta.

Let $F_t$ be the full native evolution, $z$ the source and $\epsilon=10^{-5}$. The differential probe and matched vacuum control are

$$
w_z(t)=\frac{F_t(z+\epsilon w(0))-F_t(z-\epsilon w(0))}{2\epsilon},
\qquad w_0(t)=F_t(\epsilon w(0))/\epsilon.
$$

The second equality follows from oddness. Both runs include the contact term. For each differential field $w$, compute the normalized centroid

$$
X[w]=\frac{\sum_i(a\cdot x_i)\|w_i\|^2}{\sum_i\|w_i\|^2},\qquad
\Delta X=X[w_z]-X[w_0].
$$

The sign refers to position projected on the launch axis. Positive values point outward. The [analytic derivative routines](probe.js) differentiate the native vector field and the quotient twice, retaining changes in perturbation norm. This matters because the full nonlinear flow preserves power while its derivative can change the norm of a perturbation.

## Results at model time one

| Launch | Relative phase | $\Delta X$ | $\Delta\dot X$ | $\Delta\ddot X$ |
|---|---:|---:|---:|---:|
| Inward | 0 | +0.00132170 | +0.00135552 | −0.00517842 |
| Outward | 0 | +0.00133119 | +0.00154043 | +0.00044488 |
| Inward | $\pi/2$ | +0.00142643 | +0.00121606 | −0.02938120 |

At time 0.5 the inward, zero-phase acceleration difference is **+0.01195564**. The negative value at time one coexists with a positive displacement accumulated over the earlier trajectory. Estimating the endpoint acceleration from a coarse plot can even give the wrong sign.

**Checks.** Run **node packet_test.js**. Either setting $g=0$ or removing the source drives all three differences below $10^{-8}$ through time one. Changing the probe amplitude to $10^{-4}$ or $10^{-6}$ changes the default displacement by less than $3\times10^{-8}$ and the acceleration by less than $5\times10^{-7}$. An independent second difference of the centroid samples with steps 0.01 and 0.005, extrapolated to zero spacing, agrees with the analytic acceleration within $2\times10^{-6}$.

The measured signal describes interference and contact dynamics in a finite cluster. The outer launch cell sits on its boundary. The source itself evolves. These measurements do not establish a static potential, universal attraction or an inverse-square law.
