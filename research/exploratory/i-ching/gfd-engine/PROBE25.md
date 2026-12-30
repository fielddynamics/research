# Do matched packets accelerate together?

**The localized vortex changes the centroid acceleration in opposite directions for two packets with identical carrier-only motion.** At time 0.4, flipping channel 3 gives an outward excess of about 0.00242. Flipping channel 2 gives an inward excess of about 0.00198. Rotating both launches by 90° reverses both signs.

## Preparation and controls

Release the [localized vortex](THROAT25.md) of power 0.5268176211 at site zero on the [Study 24 carrier](GRAVITY24.md). On an 83-site diamond ball set the exterior perturbation to zero. Let $v$ denote the departure from the periodic carrier $z$ in its rotating frame. Evolve the background and each infinitesimal packet $w$ by

$$
i\dot v=(H-\mu)v+N(z+v)-N(z),\qquad
i\dot w=(H-\mu)w+DN(z+v)w .
$$

Use the real derivative of the pair force $N(a)=ra/(1-r)$, with $r=\|a\|/\sqrt2$. For every launch repeat the test on the same carrier with $v(0)=0$. Subtract this control to isolate the core's effect.

Use the [moving probe](EQUIVALENCE.md) sites 1 and 5. In B of site 1 put the signed Pascal word $\chi/\sqrt{48}$. In A of site 5 put $i\chi/\sqrt{48}$. A flip multiplies both copies by $1-2\mathbf{1}_{c=j}$ for channel $j$. Apply the quarter turn to the entire probe. Each packet has norm one, linear energy 3, equal power on both sites and zero overlap with the carrier on every contact. Along the outward unit axis $(0,2,2)/\sqrt8$ the initial centroid and velocity are $3/\sqrt2$ and $-\sqrt2/6$.

The unflipped word and flip 2 have different subsequent carrier-only dispersion. A stronger control exchanges tetrahedral labels 2 and 3, leaving both launch sites and the measurement axis fixed. It maps flip 2 to flip 3 up to a global sign, which drops out of the tangent power. The carrier respects the reflection. The control trajectories agree to within $10^{-10}$ in axial position, velocity, acceleration and power at the sampled times.

## Reading the acceleration

For the repeated axial coordinate $x$ use $q=|w|^2$, $n=\sum q$, $m=\sum xq$, $X=m/n$. Differentiate the tangent equation, including the change of $DN$ with $v$. Use $\ddot q=2(|\dot w|^2+\operatorname{Re}(\bar w\ddot w))$ and

$$
\ddot X=(\ddot m-X\ddot n-2\dot X\dot n)/n .
$$

The norm corrections matter because the packet exchanges power with its background. At time 0.4 the raw accelerations for signed and flip 2 are both positive. Only the change from each carrier-only run has opposite signs. Positive means outward in model units.

| Packet at 0.4 | With core | Carrier alone | Excess | Excess after quarter turn |
|---|---:|---:|---:|---:|
| Signed | 0.50280667 | 0.50244221 | +0.00036445 | −0.00002259 |
| Flip 2 | 0.71888520 | 0.72086766 | −0.00198245 | +0.00073100 |
| Flip 3 | 0.72328860 | 0.72086766 | +0.00242094 | −0.00381030 |

By time 0.5 the signed and flip 2 excesses are −0.00001794 and +0.00197809. This response depends on time, internal state and phase. The packets are short and can change shape. The result rules out one common instantaneous excess acceleration for these probes. It leaves open long-time averages and a possible common law in a restricted band.

## Numerical checks

Run `OPENBLAS_NUM_THREADS=1 python -B probe25.py`. For signed and flip 2 at both phases, sampled every 0.1 through time 1, the largest change in excess acceleration falls from $4.84\times10^{-5}$ or less between 17 and 41 cells to below $1.45\times10^{-7}$ between 41 and 83. A five-point derivative of velocity at spacing 0.002 agrees with the analytic result within $1.16\times10^{-8}$ on 83 cells. On 17 cells tightening DOP853 relative tolerance from $10^{-10}$ to $2\times10^{-12}$ changes the analytic result by less than $2\times10^{-10}$. At the tighter tolerance and half spacing the velocity check agrees within $4\times10^{-10}$.

An independent calculation on 17 cells evolves the nonlinear equations from opposite increments $\pm 10^{-4}w$. Divide the field difference by $2\times10^{-4}$ before taking the normalized centroid. Differentiating its velocity gives excess accelerations within $2.7\times10^{-8}$ of the tangent result through time 0.5.
