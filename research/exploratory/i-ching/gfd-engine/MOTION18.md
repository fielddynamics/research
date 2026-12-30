# Can the clock difference predict motion from rest?

**On a single bond the proposed clock gradient points inward for both tested phases. Weak pulses starting at the same place and at rest have different initial accelerations. Some of this signal is a change of packet shape.** A separate current measurement also disagrees with a simple identification of the whole signal with gravitational acceleration.

## Use the clocks on the same background

Take the [stationary localized solution](PERSISTENT.md) at $\mu=48$, unit hopping and unit contact strength. Cells 1 and 5 lie at $(1,1,1)$ and $(0,2,2)$ in the open diamond cluster. The positive axis points along their bond from 1 to 5, away from the center. The [local signed clock](LAPSE18.md) gives rates $N_j$ relative to vacuum on both sites. For a candidate static lapse, the finite difference estimate for outward acceleration divided by $c^2$ is

$$
-\frac{\ln N_5-\ln N_1}{\sqrt{3}}.
$$

It is −0.00016608 at phase zero and −0.00017430 at phase $\pi/2$. Only the sign is tested. There is no calibration of a universal propagation speed here. One bond gives a finite difference with no guarantee of a smooth field within it.

## Rest launches on the TIME face

The two pulses put amplitude $1/2$ on four tiles. Pulse A uses A012 and A013 in cell 1 and B012 and B013 in cell 5. Pulse B interchanges the two chambers. These tiles belong to the 24 alternating Pascal words in the I Ching register. Swapping digits 2 and 3 leaves both launch sites fixed, interchanges the two words in each pair and reverses the carrier sign. Thus both pulses are orthogonal to the carrier. Each has unit power, vacuum linear energy 1, midpoint centroid and zero initial velocity. We also test multiplication of the whole probe by $i$ at fixed source phase.

Write $a,b$ for the perturbation quadratures in the rotating frame with $\dot a=Bb$, $\dot b=-Aa$. Here $A$ and $B$ are the amplitude and phase blocks from [Study 17](PROBE17.md). Let $D$ be the diagonal displacement from the midpoint along the outward axis. For initial real unit vector $w$, the second derivative of the normalized centroid is

$$
\ddot X=2(Aw)^T D(Aw)-2w^TD B A w.
$$

This follows by differentiating the first power moment twice in time, using that $X(0)=\dot X(0)=0$. For an imaginary launch interchange $A,B$. Subtract each corresponding vacuum result with $A=B=H$. Both TIME pulses have zero initial vacuum acceleration.

| Launch phase | Excess acceleration A | Excess acceleration B |
|---|---:|---:|
| 0 | +0.000757594 | −0.000000439196 |
| $\pi/2$ | −0.000757594 | +0.000000439197 |

The release values agree on 17, 41 and 83 cells. Changing relative phase reverses the response signs while the candidate clock gradient retains its sign.

## Separate flow from local exchange

The perturbation norm in the rotating carrier can change even though the full field conserves power. Its centroid can shift when one side gains weight locally. Using the actual intersite links, the vacuum-subtracted rate of change of the flux contribution to the first moment at release is

$$
2\left[(Dw')^THw-(Dw)^THw'\right],\qquad w'=(A-H+\mu I)w .
$$

This is obtained by differentiating the bond current, with $B$ in place of $A$ for an imaginary launch. Terms internal to the same site cancel. **The TIME pulses above have zero excess transport at the initial instant.** Their initial centroid difference comes entirely from local exchange.

A second pair places the near and far components directly on connected tiles. Use local zero-based indices $(100,116)$ near with $(6,7)$ far, and $(70,71)$ near with $(36,52)$ far. Each launch has unit power, linear energy $-2/3$, the same midpoint and zero velocity. Reflection orthogonality holds again. Their initial vacuum accelerations differ, so each is subtracted separately.

| Launch phase | Excess transport derivative I | Excess transport derivative II |
|---|---:|---:|
| 0 | $+1.22512\times10^{-6}$ | $+3.77315\times10^{-10}$ |
| $\pi/2$ | $+1.23761\times10^{-6}$ | $+3.76782\times10^{-10}$ |

Both initial excess transport derivatives are outward. These tests concern weak wave packets over one link. They do not rule out a smaller shared term, a long-wavelength limit, or a different clock observable. They supply no evidence that a universal inward force explains the whole response.

Run **OPENBLAS_NUM_THREADS=1 python -B motion18.py**. The script compares release derivatives to a direct moment calculation, changes the boundary and integrates the first 0.1 time units. The independent JavaScript engine evolves opposite perturbations of size $10^{-6}$ and forms their field difference before measuring the centroid. The vacuum-subtracted displacement for A at time 0.1 is approximately $-4.70\times10^{-6}$. The B displacement is below the absolute comparison tolerance $10^{-9}$, so that cross-check cannot resolve its magnitude.
