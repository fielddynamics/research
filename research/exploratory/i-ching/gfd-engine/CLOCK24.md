# Does the rotating state give every clock the same shift?

**The signed probe peaks earlier and all twelve marked probes peak later.** On the [resolved rotating state](STATE24.md), even the best common shift misses at least one peak by 327.80 parts per million. Reversing the current leaves the entire measured transfer curve unchanged. The clocks respond strongly even on an equal-power state with zero current.

## Compare one site at fixed power

Use the isolated 132-coordinate cell at power 0.52681762110043. Launch the [Study 22 probes](CLOCK22.md) in chamber B, reading the matching projection in A. The signed probe is the alternating 24-address shell divided by $\sqrt{24}$. Each mark flips the signs of one contact pair. Integrate the background and the real tangent equations together for probe quadratures $v$ and $iv$. Find the first maximum $T$ of their mean projected power. Each probe has its own vacuum reference $T_0$. The reported deficit is $10^6(1-T_0/T)$ in ppm, positive for a later peak.

| Background | Signed | Mark minimum | Mark mean | Mark maximum | Half the full range |
|---|---:|---:|---:|---:|---:|
| Resolved rotor | −115.97 | 213.74 | 431.00 | 539.63 | 327.80 |
| Reversed rotor | −115.97 | 213.74 | 431.00 | 539.63 | 327.80 |
| Circular archive launch | −22.25 | 242.55 | 417.01 | 580.38 | 301.32 |
| Standing alternating shell | 1198.73 | 2133.67 | 2133.67 | 2133.67 | 467.47 |

On the rotor, ordered marks 01, 10, 23 and 32 give the smaller marked deficit. The other eight give the larger value. A common prediction must miss an endpoint by at least half the full range. The midpoint attains this bound. Thus even the twelve marks alone require a worst error of at least 162.95 ppm.

The [archive launch](AQUAL23.md) is the uniform lower branch at unit drive, evolved freely in the resolved equations. The standing shell has $x=(a\chi,a\chi,0)$ with $a=\sqrt{P/48}$. By the [two-amplitude reduction](LAW24.md) its frequency is $1/(1-a)$. All records have a common phase up to sign, so every link current vanishes. Power matching leaves energy and contact populations free to differ.

## Why the winding sign disappears

For a relative equilibrium $e^{-i\omega t}x$, rotate the tangent equations into the same frame. Output phase rotations preserve power. In real coordinates the generator is $A=JK$, with $J$ multiplication by $-i$ and $K$ the symmetric derivative of the force minus $\omega I$. Write $E(t)=\exp(tA)$ and use the two-column embedding $B_s$ for $v,iv$ in chamber $s$. The observed power is $\|M(t)\|_F^2/2$ for $M=B_A^T E B_B$.

Complex conjugation reverses time. At the conjugate state it gives the same power as $E(-t)$ at the original state, since conjugation acts orthogonally on each probe plane. Symplecticity gives $E(-t)=-J E(t)^T J$. The two factors of $J$ act within the probe planes, so the backward power equals the forward power with A and B interchanged. Finally, swapping chambers and reversing the three vector Origin coordinates preserves the isolated equations and fixes the rotor. Hence both transfer directions give the same power, proving winding invariance for these probes at all times. This argument uses equal chambers and a stationary rotating frame.

## What a time change would require

The [initial quadratic coefficients](CLOCK22.md) still equal 4 and 16/9 for signed and marked transfer. The nonlinear derivative acts inside each chamber, leaving the initial cross-chamber amplitude slope fixed by the hopping. If one increasing differentiable time map alone explained the vacuum curves at every start, each coefficient would be multiplied by its squared local rate. The rate would have to be one everywhere, inconsistent with the displaced peaks. These data leave open a shared component mixed with probe interactions. They give no spatial acceleration measurement.

Run `OPENBLAS_NUM_THREADS=1 python -B clock24.py` to emit all peak times, powers and deficits. A rotating-frame matrix exponential independently checks power, zero slope and negative second derivative at all thirteen rotor peaks. The maximum absolute power or slope residual was below $3\times10^{-12}$. Reversing the current, combining a phase rotation with tighter tolerances, and disabling the nonlinear term against vacuum each gave the expected result within 0.001 ppm.
