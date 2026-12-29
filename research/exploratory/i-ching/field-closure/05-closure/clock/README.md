# Which clock could give a factor of two?

A clock based on a **measured TIME phase crossing** gives $\gamma(\tau_m-\tau_{m-1})\to\log 2$ for a dyadic sequence of preparations. The trigger uses no fitted duration or TetB triangle measurement. The phase is amplified by the same instability, so this is a conditional recovery protocol. It does not establish an autonomous dwell per layer.

## Independent candidate times

The earlier stability calculation used the [Study 22](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source/source.py) unit model on the signed orbit with radius $1/2$ and sensitivity one. The growing exponent is $\gamma=\sqrt{\sqrt3-1}$. A separately specified time $T$ gives a directional linear crossover at $\lambda_c=e^{-\gamma T}$. The target $\lambda_c=1/2$ requires $T_*=0.81013025023$.

| Event in common unit conventions | $T$ | $\lambda_c$ |
|---|---:|---:|
| One model time unit | $1$ | 0.425028 |
| Half transfer of a bare chamber triangle by power | $\pi/4$ | 0.510693 |
| Complete bare triangle transfer | $\pi/2$ | 0.260807 |
| First odd comparison return of Study 9 | $\pi$ | 0.068021 |
| Signed orbit period | $2\pi$ | 0.004627 |

The [native triangle](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/native-transfer) has transfer power $\sin^2\tau$ in isolation. [Study 9](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/clock-alignment/alignment.tex) requires an odd multiple $k\pi$ on the 15-site comparison. Its unfiltered path has shifted frequencies $a,b$ with $ab=1$. Both $ka,kb$ would have to be even integers, impossible for odd $k$. The next improvement over $k=9$ occurs at 333 for unit hopping and at 811 and 809 for hopping 0.999 and 1.001. The recurrence does not assign elapsed time to the 333 octal positions.

An exact obstruction is stronger than numerical mismatch. An algebraic $T>0$ makes $\exp(\gamma T)$ transcendental by Hermite–Lindemann. Any single nonzero algebraic gap $\omega$ at $T_*$ has phase $2^{i\omega/\gamma}$, transcendental by Gelfond–Schneider. This excludes exact algebraic phase targets, including every nonzero algebraic multiple of $\pi$ as a time. It leaves general multigap thresholds open.

The [TIME completion note](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/docs/06-engine-synthesis/08-time-face-completion-clock-and-causal-propagation.md) supplies first visits and ties. The [recursive boundary calculation](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/g_from_topology/updated-research/gravity-time-recursion-bbp/09-g-recursive-native-boundary/RECURSIVE_NATIVE_BOUNDARY.md) leaves energy multipliers free. A common lapse rescales all rates and durations reciprocally. A simple fixed-speed crossing of geometrically shortening cells gives a bounded sum of times and cannot sustain exponential gain per depth.

## A trigger that can be measured

Prepare a signed orbit at depths $m=0,1,\ldots$ in separate trials. Set the phase on the six incoming TIME incidences to $\epsilon q^m$ relative to the other 18. A possible independent origin for $q=1/2$ is an affine clock gradient along the chosen tip. At an extremal center $P_{ij}-2^{-(m+3)}v_\ell$, subtract the local reference at $P_{ij}$. The residual is proportional to $2^{-m}v_t\cdot v_\ell$. This dot product is 3 on TIME and $-1$ elsewhere. The read requires keeping the two incident phases separate, subtracting the reference and using the same short exposure. A common phase read directly at the contact produces no contrast. The [recursive centroid geometry](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/g_from_topology/updated-research/gravity-time-recursion-bbp/08-g-recursive-origin-clock/RECURSIVE_ORIGIN_CLOCK.md) instead suggests a test with $q=1/3$.

Divide out the sign of each record. Write $b_j$ for the amplitude with the marked tip in position $j$ of the completed four-symbol word. Position 4 means TIME incidence. Record the first positive crossing of

$$
\arg\frac{b_4}{(b_1+b_2+b_3)/3}=\epsilon.
$$

This observable rejects common phase. The two chamber amplitudes play no role in the stopping condition.

## Exact phase response

In the signed six-coordinate block let $H_6$ have diagonal $(-1,-2,-1,0,1,1)$ and symmetric off-diagonal entries $12,23,36,46,56$ of $1,1,-1,1,1$ respectively. The last two coordinates are the TetA and TetB triangle amplitudes. With $C$ projecting onto these last two and $M=(e_3-e_4)(e_3-e_4)^T/2$, set $B=H_6-C$ and $D=B+2(I-C-M)$. These are the two real linearization blocks in the carrier's rotating frame at $\eta=1,r=1/2$. For a unit infinitesimal phase kick, imaginary variations satisfy $y''=-DB y$, $y(0)=e_4/2$, $y'(0)=0$. The relative phase derivative is $g=f y$ with $f=2(-1/3,-1/3,-1/3,1,0,0)$. Exact elimination gives

$$
f(zI+DB)^{-1}e_4/2=
\frac{3z^4+23z^3+43z^2+8z-18}{3z(z^2+2z-2)(z^2+7z+9)}.
$$

Writing $a=\sqrt3$ and $\omega_\pm^2=(7\pm\sqrt{13})/2$, partial fractions give

$$
g(\tau)=\frac13+\frac{9-a}{39}\cosh(\gamma\tau)
+\frac{9+a}{39}\cos(\sqrt{1+a}\,\tau)
+\frac4{39}\sum_{\pm}\cos(\omega_\pm\tau).
$$

The derivative is positive beyond 2.742 because the hyperbolic slope exceeds the sum of the oscillatory slope bounds. Before then $g<1.796$. Thus $g(\tau_m)=q^{-m}$ has a unique positive crossing for $m\ge1$ at the two proposed ratios. With $C=(9-a)/78$,

$$
\tau_m=\frac{m\log(1/q)-\log C}{\gamma}+O(q^m).
$$

Changing the fixed threshold by a constant factor shifts the intercept. A distinct diagnostic uses the TetB signed triangle coefficient. Its growing linear coefficient is $0.01122144618$, yielding

$$
\lim_{m\to\infty}\lim_{\epsilon\to0}
\frac{|c_B(\tau_m)|}{|\epsilon|}=
\frac{3^{1/4}}{4(1+\sqrt3)}=0.12042913\ldots
$$

Here the numerator uses the response to the applied phase $\epsilon q^m$. This independent output tests the dynamics beyond the imposed geometric ratio.

## Checks and scope

| Dyadic trial | Interval ending at $m=10$ | Interval ending at $m=30$ | $\lvert c_B\rvert/\epsilon$ at 30 |
|---|---:|---:|---:|
| Linear limit | 0.80993156 | 0.81013025 | 0.12042913 |
| Nonlinear, $\epsilon=10^{-4}$ | 0.80993159 | 0.81013025 | 0.12041941 |
| Nonlinear, $\epsilon=10^{-2}$ | 0.80993488 | 0.81013025 | 0.11945677 |

For $q=1/3$ the linear interval at depth 30 is 1.28402607. The finite-phase runs solve the exact six-coordinate invariant equations and detect the phase event directly. Arbitrary noise or leakage outside this symmetry can dominate the smallest preparations.

A detector using attenuation $\lambda^m$ in an independent trial timed by this clock has gain proportional to $(\lambda/q)^m$ at large depth in linear response. Using the same attenuation to set the clock and test it makes cancellation automatic. A stronger physical claim needs a real registration event linked to this threshold with preparation, timing and triangle measurement varied independently.

From the project root run **python -B clock/verify.py** with NumPy, SciPy and SymPy. The [results](results.txt) include the exact resolvent, block exponential comparison, timing controls and finite-phase integrations with a smaller-step repeat.

## Which Pascal record sets the clock?

The dyadic result uses a single extremal center for each orientation. The alternative is to sample the mean phase over **all multiplicity-weighted descendants** of that signed prefix. These preparations are different even in a perfectly affine lapse field. They give a test of the clock using the same six-coordinate dynamics.

Let $h=2^m$ and order bins by $ijk\ell$. Subtract the reference phase of the contact $P_{ij}$. With a gradient along the designated tip, the four input phases in units of the depth-three contrast can be written, up to a common phase and a fixed sign convention, as

$$
d_m=\frac1h\big[(4h,2h,h,h)-\mathbb E(e_i,e_j,e_k,e_\ell)\big].
$$

This follows from the tip dot products $4\delta_{ab}-1$. For the extremal word alone, $d_m=(0,0,0,1/h)$. The full profile behaves differently.

### Why the rate changes

Write $e_i=4h+u,\ e_j=2h+v,\ N=2h-1-u-v$ and $e_k=x,\ e_\ell=N-x$. At each fixed bit-disjoint $u,v$, the remaining multiplicity is proportional to a symmetric binomial mass in $x$ with the bits of $u+v$ excluded and $x\ge h$. The standardized variable $(2x-N)/\sqrt N$ therefore tends to a positive half-normal. To see this, every fixed allowed residue modulo a power of two has the same central Gaussian limit by the local binomial estimate. The third prefix bit keeps the upper half. The relative factorial factor before the binomial is bounded by $4^{-u}2^{-v}$, so the tail in $u,v$ is summable even with first moments. Dropping the bit restriction bounds the scaled second moment by the unrestricted binomial second moment plus the squared centering correction. The $u=v=0$ stratum gives a positive lower bound on the normalization. This justifies convergence of the scaled means. Hence

$$
\mathbb E(e_k-e_\ell)\sim2\sqrt{h/\pi},\qquad
d_m=\frac{(0,0,-1,1)}{\sqrt{\pi h}}+o(h^{-1/2}).
$$

For a general phase vector $d_m$, the relative phase response is $f y$ as above with $y(0)=(d_m,0,0)^T/2$. The growing coefficient on $(0,0,-1,1)$ is $(1-3\sqrt3)/26$, nonzero and opposite in sign to the extremal case. Use the **absolute** relative phase crossing for both protocols. The oscillatory terms are bounded times $\|d_m\|$. The first crossing at large depth thus has

$$
\boxed{\gamma(\tau_m-\tau_{m-1})\ \longrightarrow\ \tfrac12\log2}
\qquad\text{for the full weighted branches.}
$$

In the linearized calculation the interval at $m=21$ is about 0.40349, approaching 0.405065. The extremal clock instead approaches 0.810130. The [calculation](profile.py) verifies finite sums exactly through $m=7$ before converting ratios to floating point. Larger depths use a truncated binomial sum with two cutoffs. Those estimates illustrate the asymptotic argument. The full-profile clock is a proposed measurement of a conditioned distribution, without a claim that the native recursion prepares it.
