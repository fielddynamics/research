# When a complete transfer stops ticking

A minimal operational clock can tick whenever a signed pattern arrives intact in the other chamber. At unit contact strength its tick slows with increasing launch radius. At a finite radius the tick interval diverges. Beyond that radius the clock stops registering transfers even as the underlying dynamics continue. This provides an example of load-dependent timing without identifying the readout with proper time.

## Operational definition

Use a single resolved cell at zero depth penalty. Pair the I Ching trigram bits into digits $i,j,k$ and take face $f=i\oplus j\oplus k$. The 24 distinct triples give the signed Yang Hui pattern $\chi=\operatorname{sgn}(i,j,k,f)$ with zero elsewhere. On each active contact the two signs are opposite. Set the initial B field to $R\chi$ with $0<R<1$, leaving A and all four Origin coordinates empty. Total power is $24R^2$.

For this experiment READ means recording the departure pattern, SETTLE is free propagation, and REGISTER requires full arrival up to global phase. The destination then becomes the next source. This definition can be tested on every coordinate. It is a proposed clock for one specific pattern. The native equations do not prescribe a unique rule for when the observer should register a snapshot.

The [signed exchange reduction](NATIVE_CLOCK.md) preserves fields $A\chi,B\chi$. After removing a common frequency 3, their equations at unit contact strength are

$$
i\dot A=-2B+\frac{|A|A}{1-|A|},\qquad
i\dot B=-2A+\frac{|B|B}{1-|B|}.
$$

Write $r=|A|=R\sin\theta$, $s=|B|=R\cos\theta$ and $F(x)=-\ln(1-x)-x-x^2/2$. Energy conservation gives

$$
q=\frac{F(R)-F(r)-F(s)}{2rs}=-\frac{\operatorname{Re}(\bar A B)}{rs},
\qquad
\dot\theta^2=4(1-q^2).
$$

The limiting endpoint value of $q$ is zero. A complete tick takes

$$
T(R)=\int_0^{\pi/2}\frac{d\theta}{2\sqrt{1-q^2}}.
$$

Swapping the chambers repeats the interval, giving a return up to common phase at $2T$. The rate column below is the completed-transfer frequency divided by its zero-amplitude limit, $\pi/(4T)$. A zero rate means no complete transfer.

## Why the first obstruction is at equal power

For any interior angle the power series for $q$ has strictly positive coefficients multiplying $R^{n-2}$, since $1-\sin^n\theta-\cos^n\theta>0$ for each $n\ge3$. Thus $q$ grows strictly with $R$ and $T$ increases wherever full transfers occur. Solve

$$
F(R_c)-2F(R_c/\sqrt2)=R_c^2.
$$

The unique root is about **0.9256699611623**. To check that no off-center obstruction occurs earlier, put $h=r+s$ and $D=F(R)-F(r)-F(s)-2rs$. On $0<\theta<\pi/4$,

$$
\partial_\theta D=\frac{s-r}{(1-r)(1-s)}P(h),\qquad
P(h)=-h^3+\tfrac52 h^2+(R^2-2)h-\tfrac12R^2 .
$$

For $R_c\le R<1$, $P$ is strictly concave on $[R,\sqrt2R]$ because $5-6h<0$. At the lower endpoint it is $-2R(1-R)<0$. At the upper endpoint, writing $u=R/\sqrt2$, it is $u^2-4u(1-u)^2>0$. Therefore $D$ decreases and then increases. At $R_c$ both endpoint values of $D$ vanish and its interior values are negative. Reflection and monotonicity of $q$ prove full transfer below $R_c$. Above it there is a simple turning point before equal power, so the A share peaks below one half and returns to zero. This return is a separate observable.

At the root, $q=1-a(\theta-\pi/4)^2+O((\theta-\pi/4)^4)$, with $u=R_c/\sqrt2$ and $a=u[u^2/(1-u)^2-4u]/R_c^2\simeq0.74242345$. The trajectory approaches equal powers only asymptotically. As $R$ increases toward the root from below, the nonzero radial derivative of $q$ and this angular expansion give $T(R)=[1/(2\sqrt{2a})]\ln(1/(R_c-R))+O(1)$. The logarithm has coefficient about 0.410326.

## Measurements in model units

| Launch radius | First A peak time | A power share | Projective return time | Relative tick rate |
|---:|---:|---:|---:|---:|
| 0.50000 | 0.787906 | 1 | 1.575812 | 0.996817 |
| 0.90000 | 1.047376 | 1 | 2.094751 | 0.749872 |
| 0.92566 | 3.945899 | 1 | 7.891799 | 0.199042 |
| 0.92568 | 1.970714 | 0.488820 | 3.941428 | 0 |
| 0.93000 | 0.682226 | 0.280530 | 1.364451 | 0 |
| 0.98000 | 0.073670 | 0.007979 | 0.147341 | 0 |

A common change of time unit would preserve the product of a time and a frequency. The normalized imbalance $I=(r^2-s^2)/R^2$ has $\sqrt{-I''(0)/I(0)}=4$ for every $R$, because the initially empty chamber has $\dot A(0)=2iR$. The product $4T(R)$ changes. Even on this single pattern the initial curvature and the completion time respond differently to load. All 24 signs, the register support and the normalized initial information pattern are fixed throughout the sweep. Increasing $R$ changes occupancy. It does not add independent records.

Run **OPENBLAS_NUM_THREADS=1 python -B ticks18.py**. The script verifies the two-column reduction and compares first-integral quadrature to DOP853 integration and the native JavaScript 132-amplitude solver. Both event detectors find the first two extrema from flux zeros without receiving the predicted period. At the six radii shown, all event times and normalized powers agree within $10^{-8}$. This result concerns the isolated cell. Resolved neighboring cells can leak power and spoil exact registration.
