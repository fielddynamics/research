# Does a phase launch sustain a source and move all probes together?

**The mean net source tends to zero on each tested ball. The transient response depends on the probe.** Two moving packets with identical motion on the carrier acquire different acceleration shifts when the launch combines the pole direction with the signed Yang Hui pattern.

## Free release

Use the [real carrier](GRAVITY24.md) $z$ with power six per periodic pair and zero exterior perturbation. At site zero put $i\sqrt{0.5268176211}\,w$ on B and leave every other coordinate unchanged. The power matches [Study 25](PROBE25.md). For the [Singer contrasts](singer27.py) $Q$ and [pole overlaps](SOURCE27.md) $a=Q^T z_{B0}/\sqrt6$, take three unit words

$$
s=\chi/\sqrt{24}=(q_9-q_{18})/\sqrt2,\qquad
p=Qa/\|a\|,\qquad m=(p+s)/\sqrt2.
$$

The signed word has zero pole overlap. The pole word maximizes the overlap in this port. A localized perturbation in that direction also excites other modes. All three words lie in the five columns 7, 9, 14, 15 and 18. Restricting launch access to these columns sets any 21-dimensional transfer determinant to zero while preserving all three preparations exactly. This tests input omission only. The internal evolution retains all native coordinates.

## Why the transient cannot supply a steady net charge

For a contact of power $x$, write $r=\sqrt{x/2}$ and $W(x)=4[-\log(1-r)-r-r^2/2]$. Its derivative $f=r/(1-r)$ increases, so $W$ is convex. For each contact $e$ put $x_e=\|z_e+v_e\|^2$ and $b_e=\|z_e\|^2$. With the carrier shifts repeated on both entries of each pair and zero on other coordinates, set $B=H-\mu I+\operatorname{diag} f(b)$. The relative energy is

$$
E=v^\dagger Bv+\sum_e[W(x_e)-W(b_e)-f(b_e)(x_e-b_e)]\ge v^\dagger Bv.
$$

Its derivative with respect to $\bar v$ is exactly $i\dot v$ in [field25.py](field25.py), so $E$ is constant. The lowest numerical eigenvalues of $B$ on 41 and 83 sites are 0.050454 and 0.033327. Symmetric elimination of $B-0.03 I$ also gives strictly positive pivots for both. This is a numerical positivity check on these finite matrices. It gives $P=\|v\|^2\le E/0.03$, and the divergence of $W$ at contact capacity keeps the solution regular.

The [regional balance](LAW25.md) has zero exterior perturbation current for the whole ball. Its projected nonlinear phase source satisfies

$$
S=\sum_e [f(x_e)-f(b_e)] z_e^T\operatorname{Im}v_e
=-\dot P/2,\qquad
|\overline S_{[t,t+T]}|\le E/(0.06T).
$$

There is no uniform gap assumed as the radius grows. A local source can be balanced by currents and remote sinks. An infinite radiating system needs separate limits.

## Observations on 83 sites

The table gives the conserved energy, whole-ball mean source on three unit windows and final perturbation power. Each source is integrated independently in the ODE.

| Launch | Energy | 0–1 | 6–7 | 7–8 | Power at 8 |
|---|---:|---:|---:|---:|---:|
| Signed | 6.74252 | −0.000518 | −0.000859 | −0.000892 | 0.541267 |
| Pole | 4.60532 | +0.002583 | −0.000684 | +0.000123 | 0.505557 |
| Mixed | 5.66887 | +0.004133 | −0.000487 | −0.000115 | 0.506093 |

The signed launch has a finite nonlinear source even with zero linear pole overlap. Matching initial power leaves the energies unequal.

Independently propagate the [reflected moving probes](PROBE25.md) through each evolving solution by the real tangent equation. They start with equal position, velocity and power. Subtract each probe's acceleration on the undisturbed carrier. The table shows this change in normalized axial centroid acceleration at time 0.8, with positive outward. A quarter turn rotates the probe alone.

| Launch | Flip 3 | Flip 2 | Flip 3 quarter turn | Flip 2 quarter turn |
|---|---:|---:|---:|---:|
| Signed | −0.004380 | −0.002801 | +0.002345 | +0.001613 |
| Pole | −0.002149 | −0.002149 | +0.001602 | +0.001602 |
| Mixed | −0.004065 | −0.002951 | +0.002564 | +0.002024 |

At fixed probe phase, the reflected trajectories on the carrier agree within $2\times10^{-14}$ at the sampled times. The symmetric pole launch preserves their agreement. Adding the odd signed component breaks that reflection symmetry. The mixed launch produces a difference of 0.001114 in the original pair. The two probe phases have distinct control trajectories. These results exclude universal instantaneous excess acceleration for this family of short packets. They leave open a common response for a restricted band or a far-field average. This test uses the entire native field, so it cannot isolate a force mediated solely by the pole.

Run `OPENBLAS_NUM_THREADS=1 python -B fall28.py`. Sampling every 0.1 through time 1 gives a maximum change in excess acceleration of $4.65\times10^{-7}$ or less between the two depths. A five-point velocity derivative checks the analytic acceleration shifts within $3.25\times10^{-8}$. Through time 8, unit-window net sources change by less than $2.08\times10^{-5}$ across depths. The largest regional integrated balance error is below $1.4\times10^{-8}$.
