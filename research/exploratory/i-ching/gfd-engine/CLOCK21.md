# Do local clocks agree during registration?

**Two clocks that tick together in vacuum split when a record reaches them.** In one run, one speeds up and the other slows down. Later, while all three cells can read agreement, both clocks slow down by different amounts. A single change of time coordinate cannot account for these measurements on its own.

## Experiment

Keep the native 17-cell lattice intact after synchronized launches. At cell 13, initially empty, probe the evolving background at simulation time 10. This site is on the outer boundary. It has received field by the time of measurement. There is no clearing, reset, lapse or gravitational potential. The observation time is an experimental choice.

The six binary lines of the I Ching labeling give three two-bit digits $c,u,k$, with $f=c\oplus u\oplus k$. Use the signed Yang Hui shell $v=\chi/\sqrt{24}$ on the 64 tiles of one chamber, then two variants that reverse the two signs at one ordered contact $(c,u)=(0,1)$ or $(1,0)$. Each variant keeps the same norm and support. For each clock, inject quadratures $v$ and $iv$ into B as infinitesimal perturbations. Read the matching A amplitude of each tangent response. Average their squared magnitudes and find the first maximum. Real linearity makes this the uniform probe-phase average. Sender phases stay synchronized.

The tangent calculation in `observer19.py` evolves the background during the tick. The vacuum peak times are 0.778073508 for the signed clock and 0.777881528 for each reversal. Report $d_i=10^6(1-T_i^{\mathrm{vac}}/T_i)$ in ppm. Positive values mean a slower tick. A constant common deficit $d$ has minimum possible worst error $\min_d\max_i|d_i-d|=(\max_i d_i-\min_i d_i)/2$, attained at the midrange.

| Launch | Start | Signed | Flip (0,1) | Flip (1,0) | Min. worst error |
|---|---:|---:|---:|---:|---:|
| 00 | 10 | 27.42 | 179.18 | 179.18 | 75.88 |
| 01 | 10 | 21.75 | −136.19 | 342.95 | 239.57 |
| 10 | 10 | 21.75 | 342.95 | −136.19 | 239.57 |
| 11 | 10 | 21.19 | 54.26 | 54.26 | 16.54 |
| 01 | 10.35 | 16.67 | 76.63 | 184.42 | 83.88 |
| 0000 | 10 | 127.76 | 554.36 | 554.36 | 213.30 |
| 0001 | 10 | 61.03 | −452.68 | 990.96 | 721.82 |

The rightmost bit marks the first sender. Two-bit launches use sites 1 and 2. Four-bit launches use 11, 12, 14 and 15. Initial energy and power match across messages within each preparation. Differences between preparations cannot isolate a cost per bit.

At time 10 the [fixed-tile amplitude](REGISTRATION21.md) at site 13 is 0.00969 for 01, just below the 0.010 criterion. For the repeat at 10.35 the read passes at sites 0, 3 and 13 on every 0.05 sample through 11.15, covering the measured peaks. This is a sampled interval.

## Why the split matters

Reflection exchanging labels 0 and 1 fixes the observer and interchanges the reversed probes up to sign. Their entire vacuum power curves coincide. Any shared strictly increasing reparametrization of those curves must preserve coincident peaks, even with a time-dependent rate. The unequal launches split those peaks. Swapping 01 and 10 exchanges the reversed readings and preserves the signed reading, as predicted by reflection. Averaging the two reversed deficits removes this exchange dependence but gives 103.38 ppm for 01 at time 10, far from the signed 21.75 ppm.

This tests specific clocks in an interacting field. The data allow a smaller shared contribution alongside orientation-dependent effects. They do not identify a separate proper time, a distant field law or a gravitational constant.

## Reproduction and checks

Run `OPENBLAS_NUM_THREADS=1 python -B clock21.py`. The audit checks reflection, a global phase rotation with tighter tolerance and a zero-contact control during the tick on the same relay background. With the contact force removed the tangent evolves independently of the background and the deficit vanishes within 0.001 ppm. For 01 and 0001 independent nonlinear runs use opposite pulses of magnitude $10^{-5}$ in each quadrature. Their centered differences reproduce the predicted peak powers within $10^{-7}$ and give smaller powers on both sides at offsets $10^{-5}$.
