# Does closure determine a clock?

**A stationary ray supplies no tick to a phase-invariant observer.** For $F(z)=\mu z$ the autonomous solution is $e^{-i\mu t}z$. Every power, current and relative phase is constant, even when a circulating current is nonzero. A reference could track the common phase, but adding $\delta I$ to $H$ shifts $\mu$ by $\delta$ and leaves all those observables unchanged. This follows by substituting $e^{-i\delta t}z(t)$ in the equation and uses the phase covariance of the contact force. See [TIME28](TIME28.md) for an example with a separate probe.

## Two measurable rates in one cell

Use the isolated [resolved cell](MODEL.md) with unit contact strength and zero depth term. Take $X,Y$ from [DUAL29](DUAL29.md) and $W=(a,-a,0_4)$ from [READ29](READ29.md), where

$$
a=[f=c]([f\oplus u=1]-[f\oplus u=2]).
$$

Their Gram matrix is $\operatorname{diag}(48,96,16)$ and their linear eigenvalues are $1,2,5$. Only $X$ touches the contact pairs. Thus for real $0<r<1$ and real $b,d$ the exact motion is

$$
z(t)=rXe^{-i\omega t}+bYe^{-2it}+dWe^{-5it},\qquad \omega=1/(1-r).
$$

Two local measurements suffice to see the beats. Using zero-based tile indices in A, $H_{6,3}=-2$, $z_6=-r e^{-i\omega t}$, $z_3=b e^{-2it}$ and $z_1=b e^{-2it}+d e^{-5it}$. Consequently

$$
J_{6\to3}=4rb\sin((2-\omega)t),\qquad |z_1|^2=b^2+d^2+2bd\cos(3t).
$$

A directed crossing or a peak defines an event when its oscillation is present. For a full ray return every populated frequency difference times the elapsed interval must be an integer multiple of $2\pi$. This follows from independence of the modes. The 46-component read of [READ29](READ29.md) retains both chambers' Singer contrasts and all Origin components. Its projected Gram matrix is $\operatorname{diag}(48,78,0)$. It loses $W$ for the entire trajectory.

| Amplitudes $(r,b,d)$ at power six | Projected ray | Full ray |
| --- | --- | --- |
| $(1/4,\sqrt2/8,0)$ | Period $3\pi$ | Period $3\pi$ despite constant tile powers |
| $(1/4,0,\sqrt3/4)$ | Constant | Period $6\pi/11$, orthogonal to launch halfway through |
| $(1/\sqrt{24},1/\sqrt{48},1/\sqrt8)$ | Period $2\pi/(2-\omega)$ | No exact positive return |

In the third case $\omega=1+1/(2\sqrt6-1)$ is irrational. The rates $2-\omega$ and $3$ are incommensurate. The projected ray and oriented edge current repeat after 8.450564 model units. At that time the sine of the angle between full rays is 0.103008. Arbitrarily close returns remain possible. In the second case the hidden motion can be measured by $\overline{X^Tz}\,W^Tz$ if the full field is available.

## Coverage is a property of the read sequence

Take the first row. The fractional power on the two copies of address $i$ is $(2X_i^2+Y_i^2)/96$ at **every** time. Only 40 addresses carry power. Independently [decode the octal digits of π](NATIVE.md) from vertex 3, adding each digit modulo eight and reading the resulting ordered pair. The same 332 digits give the following scores for any choice of sampling times.

| Digit order | Distinct addresses | First full coverage | Zero-power targets | Mean target share |
| --- | --- | --- | --- | --- |
| Original | 64 | 332 | 121 | 511/31872 |
| Reversed | 64 | 330 | 139 | 13/996 |
| Sorted | 43 | Never in this prefix | 102 | 137/10624 |

All three end at vertex 2. The decoder supplies the digit index and running vertex. A fixed instantaneous phase-invariant read sampled once per full ray period would give the same result each time. This experiment tests one preparation and imposes no bound on other moving fields.

Run `OPENBLAS_NUM_THREADS=1 python -B clock29.py` to write `../scratch/close29/clock29.json`. Integer products check the modes and read. Direct DOP853 integration of all 132 coordinates, with and without a shift $-\omega I$, agrees with the predicted fields after undoing the phase to within $3.1\times10^{-11}$ in norm on the sample grid. The script brackets the octal prefix by rational arctangent sums from [clock_audit.py](clock_audit.py).
