# Local phase rate and the first two shells

The signed Yang Hui preparation has no scalar origin amplitude in the open 17-cell model. It does change what a local probe measures. At the first arrival on the outer shell, two phases of the same probe respond in the ratio **3 to 2**. A single phase-independent potential cannot reproduce this measurement.

## An operational definition

Use 17 resolved cells at unit port strength with no depth penalty. Start on central B with the alternating 24 entries $\chi/2$ of the [six-line register](LINE_GATE.md), power six. At a chosen time insert an infinitesimal probe $w=e^{i\phi}v$ on one site. The real vector $v$ is the restriction of the lowest periodic mode at zero momentum to that site's sublattice, normalized again on that site. The first shell uses the other sublattice from the center and outer shell.

Measure the initial projected frequency relative to a probe in vacuum, by differencing opposite insertions into identical copies of the background $z$. The linear generator cancels. For the contact force $N$ define

$$
u_\phi(x,t)=\operatorname{Re}\langle w,DN(z)w\rangle.
$$

For each local pair let $a$ be its complex background, $b$ its probe template, $r=\|a\|/\sqrt2$, $D=b^\dagger a$, and $W=g/[4r(1-r)^2]$. Empty pairs contribute zero. Differentiating the radius gives $\delta r=\operatorname{Re}(e^{-i\phi}D)/(2r)$. Hence

$$
u_\phi=U+\operatorname{Re}(e^{-2i\phi}C),\qquad
U=\sum\left(\frac{gr}{1-r}\|b\|^2+W|D|^2\right),\qquad C=\sum WD^2 .
$$

The mean over probe phases is $U$. Its extrema are $U\pm|C|$. At the center, opposite contact entries cancel in $D$ by the alternating symmetry. Away from the center this cancellation can fail. Every site in one shell gives the same result because relabeling the four faces preserves $v$ up to relocation and changes the background at most by a common sign.

## Exact onset

Write $b_*$ for the common template amplitude on the receiving contacts, about 0.0998424. The two receiving chambers have the same weight by sublattice exchange. With fixed $g>0$, as $t\to0^+$,

$$
u_\phi(\sqrt3,t)=2g b_*^2 t^2+O(t^3),\qquad
u_\phi(\sqrt8,t)=\frac{\sqrt2 g b_*^2}{135}(5-\cos 2\phi)t^5+O(t^6).
$$

The ratio of the phase means starts as $\sqrt2 t^3/54$. The ratio of the outer rates at phases $\pi/2$ and 0 tends to $6/4$.

The integer matrix $36H$ gives the following coefficients of $(-itH)^k z(0)/k!$ at every site. All entries on each shell vanish through the order immediately preceding the one listed.

| Shell | Order | Nonzero contact entries per site |
|---|---:|---|
| First | 2 | Three opposite pairs with magnitude $1/3$ in B |
| Outer | 5 | Two pairs in A, each with one imaginary entry of magnitude $2/135$ |

These leading terms survive the nonlinearity. By [alternating symmetry](SPATIAL_SOURCE.md) the central contact force stays in the two signed chamber directions. The B direction reaches the shells at orders two and five. A reaches them one order earlier because $H\chi_B=3\chi_B-2\chi_A$. The central A amplitude starts at zero. Integrating either central force against the propagator therefore adds at least one order beyond first arrival.

Off center the field starts at order two or higher. Its contact force is quadratic in amplitude near zero, so first-shell forcing starts at order four. Reaching the outer shell adds one hop and the time integration, giving order six or later. Outer amplitudes start at least at order three since the first derivative is confined to the center. Their own force enters at order seven or later. Substitution of the listed coefficients into the differential read gives the two formulas.

## Numerical checks

The table gives the mean over probe phases for $g=1$ and the outer modulation amplitude. Units are radians per model time.

| Time | Center | First shell | Outer shell | Outer modulation |
|---:|---:|---:|---:|---:|
| 0 | 0.20006349 | 0 | 0 | 0 |
| 1 | 0.21805120 | 0.02201329 | 0.00027970 | 0.00002770 |
| 2 | 0.19290526 | 0.02766624 | 0.00165489 | 0.00009547 |
| 4 | 0.11605426 | 0.05453373 | 0.00451287 | 0.00021425 |

Run **python -B potential.py**. It checks the integer path sums, integrates 2,244 amplitudes with SciPy, and independently differences the actual JavaScript solver's vector field at probe amplitudes $\pm10^{-6}$. Across three times, three phases and three sites the maximum discrepancy was below $10^{-9}$.

Each measurement uses a fresh probe. Integrating this rate over time would describe repeated local insertions. Following a moving packet additionally requires transport, mode mixing and any change of probe norm. The local rate alone cannot establish attraction or a stationary gravitational field.
