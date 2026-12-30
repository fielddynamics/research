# Is the real-time action minimized?

**No.** For the native complex Hamiltonian flow the action is stationary on trajectories. At fixed time and endpoints it has no lower bound. A half-turn does appear in the *geometric phase* of the linear signed transfer. Other preparations or nonlinear coupling change that phase.

Run `python -B stationary.py` in this directory. The test reconstructs the 132-coordinate matrix from the tetrahedral tiles, checks both signs of a fixed-endpoint variation and compares derivatives, energy, integrated action and geometric phase with the live solver.

## Which action?

The earlier [unified closure action](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/unified-closure-action) generates static constitutive responses. This test concerns time evolution in the resolved engine.

Use the canonical complex symplectic structure implied by [the engine equation](MODEL.md). Each chamber has 16 subchannels × 4 faces. The four origin coordinates are included in the state $z$. For each contact pair $i,j$ put $r^2=(|z_i|^2+|z_j|^2)/2$. With $F(r)=-\log(1-r)-r-r^2/2$, the energy and a real action are

$$
 E=z^\dagger H z+4g\sum_e F(r_e),\qquad
 S=\int_0^T[-\operatorname{Im}(z^\dagger\dot z)-E]\,dt.
$$

Varying both real components with endpoints fixed gives
$\delta S=2\operatorname{Re}\int\delta z^\dagger(i\dot z-\partial_{\bar z}E)\,dt$.
Since $F'=r^2/(1-r)$, a contact contributes $g r z_i/(1-r)$ to the gradient at each incident coordinate. This reproduces the nonlinear engine exactly for $r<1$. The linear model omits the barrier. A fixed-norm constraint would allow an additional real scalar multiplier along $z$, changing its phase convention.

## Why a minimum fails even over finite times

Take any admissible fixed-power path $P=z^\dagger z>0$ with $T>0$. Multiplication by $e^{2\pi i m t/T}$ preserves its endpoints, contacts and energy at every instant. Its action changes by $-2\pi m P$ for every integer $m$. Both signs are unbounded. An endpoint term cannot cure this.

There is also a relative-phase obstruction. In the linear model write $z(t)=\sqrt P e^{-iHt}w(t)$. The energy cancels identically in the action. For orthonormal $a,b$ let

$$
 w(t)=\sqrt{1-h^2}\,a+h e^{2\pi i m t/T} b,\qquad
 h=\epsilon\sin^2(\pi t/T),\quad 0<\epsilon<1.
$$

Each path has the same endpoints as the solution with $w=a$, and the coefficient of $a$ remains positive real. Even in this single phase convention the integral gives
$S=-3\pi mP\epsilon^2/4$.
With $m=\pm1$ and $\epsilon\to0$, the paths approach the solution in value and first derivative from opposite sides in action. Every nonzero linear trajectory is a saddle. With $m$ unbounded, the same example works for $g>0$ by choosing $a,b$ in the two signed modes of [Core Dynamics](CORE_DYNAMICS.md) and $P<24$. Then $r\le\sqrt{P/24}<1$ and the barrier integral is bounded independently of $m$. The trigonometric test functions exhibit competitors only. They set no period for the engine.

## Restricting to actual solutions

The initial condition already fixes the solution. Substitution of the equation of motion yields

$$
 L_{\mathrm{sol}} = g\sum_e \left(\frac{2r_e^3}{1-r_e}-4F(r_e)\right)
 =2g\sum_e\sum_{k\ge3}\frac{k-2}{k}r_e^k\ \ge 0 .
$$

Every linear trajectory gives zero. For $g>0$, any sustained contact costs positive action. The isolated unit-coupling base eigenmode $C_2$ has zero contact and stays an exact zero-action solution at every power. Even a search over freely chosen initial states with ray closure admits this trivial return. This comparison uses the displayed action in the engine's phase convention. Time-dependent rephasing changes the kinetic term by $-P\dot\theta$.

## Where a half-turn survives

In the I Ching six-line labeling, take the signed 24-word Pascal shell $\chi$ from [Native Clock](NATIVE_CLOCK.md). At unit coupling the chamber-even and chamber-odd signed modes have energies 1 and 5. For odd power fraction $0<p<1$, their relative phase first returns when the gap 4 completes one cycle. At that time $T$, the geometric phase is

$$
 \gamma=\arg\langle z(0),z(T)\rangle -
 \int_0^T \frac{\operatorname{Im}\langle z,\dot z\rangle}{P}\,dt
 =-T+(1+4p)T=2\pi p\pmod{2\pi}.
$$

Rephasing cancels between the two terms modulo a full turn. The one-chamber launch enforces $p=1/2$, giving $\pi$. A pure energy mode stays on one ray. The formula distinguishes the geometric phase from the vector's overall phase, the action and a traversal through digits.

The live check finds a return from successive chamber-power extrema with no target period, verifies unit ray overlap and compares the integral against the phase of a closed product of successive overlaps. Values for the signed launch at power 6 are

| Contact strength | Return time | Action | Geometric phase in radians, represented in $[0,2\pi)$ |
|---|---:|---:|---:|
| 0 | 1.570796327 | 0 | 3.141592654 |
| 1 | 1.575811539 | 3.191654690 | 3.318734360 |

The second row is numerical. Both rows use all 132 coordinates. A half-turn in the first row follows from equal weights and linear evolution. Neither the shell labeling nor the action establishes a universal optimal initial state.
