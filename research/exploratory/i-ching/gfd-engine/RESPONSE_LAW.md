# Two local response curves and a gravity check

Interpreting “u(x)” as the interpolation function $\mu(x)$ in the [GFD unified closure research](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/unified-closure-action/unification/UNIFIED_CLOSURE_ACTION.md), the engine has an exact algebraic connection. The two research curves appear when **inverting two different measurements of the optional vacancy response**. This is a consequence of the inserted local nonlinearity. Translating either measurement into gravity would require an independent relation to field gradient, acceleration and source mass.

## From phase and imbalance to occupancy

Take the [signed Pascal pair](NATIVE_CLOCK.md) in one resolved cell with depth penalty zero. The I Ching word signs $\chi$ have unit magnitude at all 24 occupied positions. Put $A\chi$ and $B\chi$ in the chambers. At $A=m$, $B=sm$, $s=\pm1$, $0<m<1$, both contact radii equal $m$. All 48 occupied amplitudes rotate by one common phase with frequency

$$\nu=3-2s+g f(m),\qquad f(m)=\frac{m}{1-m}.$$

A phase comparison to the linear reference gives $x_0=(\nu-\nu_{\mathrm{linear}})/g$ for $g>0$. A small imbalance probes a second response. In the rotating frame use $A=m+u$, $B=s(m-u)$. The linearized equation on this perturbation is

$$i\dot u=\Delta u+g m f'(m)\operatorname{Re}u,\qquad \Delta=4s.$$

The real part controls the first-order power imbalance and satisfies $\ddot y+\Omega^2 y=0$ with $\Omega^2=\Delta(\Delta+g m f'(m))$. Thus a second measurable quantity is $x_1=(\Omega^2/\Delta-\Delta)/g$. Both are dimensionless in engine units.

| Measurement | Expression in $m$ | Inferred occupancy |
|---|---|---|
| Common frequency shift $x_0$ | $m/(1-m)$ | $\mu_d(x)=x/(1+x)$ |
| Imbalance curvature shift $x_1$ | $m/(1-m)^2$ | $\mu_b(x)=2x/(1+2x+\sqrt{1+4x})$ |

Indeed $x_1=x_0(1+x_0)$. The two inverse curves reproduce the drained and internal bound forms in the research. The common frequency requires a phase reference. The imbalance signal uses only chamber powers. At $g=0$ both shifts vanish and the normalized inversions are undefined.

**A stability prediction.** The equal background is oscillatory in this sector. On the opposite background the perturbation grows exponentially at linear order if $g m/(1-m)^2>4$. At $g=1$ the boundary is $m=(9-\sqrt{17})/8\approx0.609612$. Curvature changes from $+1$ at $m=0.6$ to $-5.22449$ at $m=0.65$. These preparations exceed the standard power 6. At power 6, $m=1/\sqrt8$ and the opposite background stays stable against this perturbation throughout $0\le g\le2$. The result addresses a specific imbalance mode. It establishes neither full stability nor spontaneous circulation.

## Where squared swing enters

At fixed total power $Q=48m^2$ let $a$ be the A power fraction in the signed family. Its exact contact energy is

$$C(a)=48g[F(m\sqrt{2a})+F(m\sqrt{2(1-a)})],\qquad F(r)=-\log(1-r)-r-r^2/2.$$

The radii must stay below one. Taylor expansion around equal chambers gives

$$ C(a)=96gF(m)+Qg x_1(a-1/2)^2+O((a-1/2)^4). $$

For a linear signed exchange of swing $D$, $a$ is sinusoidal around $1/2$ and its variance is $D^2/8$. Evaluating the added energy along this linear orbit gives a leading mean excess $Qg x_1D^2/8$. This is a controlled small-swing comparison. Strong contact also changes the orbit. The sign matters. Convexity of $F(\sqrt{q})$ makes unequal power **cost** energy at every admissible swing for $g>0$. Minimizing contact cost alone favors balance. It supplies no reason to divide path length by a squared signal.

## Can we estimate Newton's constant?

The original research uses $x=|\nabla\Phi|/a_0$ for drained gravity. A physical constant $G$ would enter the source equation $\nabla\cdot[\mu(x)\nabla\Phi]=4\pi G\rho$. The cell has no such calibration. In particular the symbol $g$ denotes a tunable local contact strength.

Try a deliberately simplified proxy $G_* = R^2 a_{\parallel}/P_s$, using the [17-cell source–probe experiment](PROBE.md) at time 1, $R=\sqrt3$, contact strength one and source power $P_s$ as a candidate mass. Positive acceleration points toward the initial source.

| Source power | In phase | Quarter turn |
|---:|---:|---:|
| 1/16 | −0.03041470 | +0.01104901 |
| 1/4 | −0.01565433 | +0.00576359 |
| 1 | −0.00829621 | +0.00314176 |

The proxy changes sign with probe phase and varies with source power. In the purely linear model the isolated source-dependent response vanishes by superposition. This test rules out a universal positive coefficient for this transient observable. It does not test a static gravitational field in the continuum. Even a dimensionless constant coefficient would still require external length, mass and time units to yield an SI value.

## Audit

Run the following from the engine directory.

    OPENBLAS_NUM_THREADS=1 python -B response_law.py

Integer sign support and both eigenvectors are checked against the reference matrix. Symbolic differentiation verifies the contact expansion. The live JavaScript solver independently recovers the spatial profile, measures phase after 0.01 model time and estimates curvature using the even five-point stencil with spacing 0.006, extrapolated in initial imbalance. Over 42 combinations of sign, amplitude and contact strength, maximum absolute occupancy errors are below $4\times10^{-14}$ and $5\times10^{-8}$ respectively. Six finite-source trials check the sign and source-power dependence.
