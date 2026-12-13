# Can a compression pulse leave the radial response pointing outward?

**Hypothesis.** During binding, temporarily stronger exchange between two circulating chamber modes could leave an initially inward response pointing outward. The model must account for the opposite charge, keep the two chambers coupled after release, and explain why the sign cannot simply oscillate back.

**Finding.** A conservative reduced model admits such a switch after an externally imposed pulse. The field coordinates keep oscillating. Their sum and the chamber imbalance both stay positive for all later times in four certified examples. Total dressed charge stays zero. This establishes persistence of a signed radial response under the stated assumptions. A real gravitational vortex turning into an electric field, dynamical binding, and atomic shell formation remain open.

[Figure (PDF)](reversal.pdf) · [Interval proof](certificate.py) · [Symbolic and numerical checks](verify.py) · [Pulse scan](scan.csv) · [Trajectory](trace.csv)

![Radial reversal in the model and a separate hydrogen benchmark](reversal.png)

## 1. What changes from the flywheel calculation?

The [previous study](../sector-conversion/) found exact equal sharing for a purely polar drive into an empty host and equal time averages under subsequent free hidden-mode evolution. Here the host already has an inward response. The model includes a nonlinear energy **after** the pulse that can support two symmetry-related minima.

Start with the circular registers, four radial coordinates and dressed exchange in [Matter, inward/outward vortex response and charge](../../MATTER_VORTEX_CHARGE.md), sections 4 and 6. Those sections give separate Hamiltonians. Combining them on one common circular polarization is a new hypothesis. The original 36-coordinate graph does not supply these excess registers or their identification with retained fields. The polar conversion percentages in the previous study are not used as their occupations.

Take a fixed polarization $v=(1,i,0)/\sqrt2$ in both chambers, with scalar components zero and vectors $A v,B v$. The circular penalty vanishes since $v\cdot v=0$. Scalar exchange acts equally on the three vector components, preserving this subspace. Define

$$
N=|A|^2+|B|^2,\quad z=|B|^2-|A|^2,\quad X+iY=2e^{i\theta}A^*B,\quad Q=z+2p_\theta .
$$

Here $X^2+Y^2+z^2=N^2$. The Hamiltonian before reduction is

$$
H=V(n_A)+V(n_B)+\gamma n_A n_B-J(t)X+\frac{p_\theta^2}{2I}
+\frac12\sum_{k=1}^4\left[p_k^2+(u_k-z/4)^2\right]+\frac{c z^2}{2},
\qquad V(n)=\epsilon n+\lambda n(n-1)^2 .
$$

The exchange sign fixes the phase origin and can be changed by shifting $\theta$ by $\pi$. $c$ denotes an optional dimensionless exterior energy coefficient. Use the repository's illustrative values $\epsilon=0.2,\lambda=1,\gamma=0.7,J_0=0.31,I=1.4$. To set a reproducible load, take $N=(2+\sqrt{0.4})/3$ from the earlier uncoupled minimum. It is an initial condition, with no identification as elementary charge. All times and energies are dimensionless.

Both $N$ and $Q$ are conserved even when $J$ varies, because $\dot z=2JY$ and $\dot p_\theta=-JY$. The relative response can reverse with no creation of net charge. Set $Q=0$ throughout. With equal initial ports their values remain equal. Write $U=\sum_k u_k$ and $P=\dot U$. The individual radial coordinates are $U/4$ each. Up to constants depending only on $N$, the reduced energy is

$$
H_J=-JX-\frac{Kz^2}{4}+\frac{P^2+(U-z)^2}{8},\qquad
K=\gamma+\lambda(4-3N)-\frac1{2I}-2c .
$$

The term $-1/(2I)$ accounts for the energy cost of countercharge. The reduced equations are

$$
a=Kz+(U-z)/2,\qquad
\dot X=-aY,\quad\dot Y=aX-2Jz,\quad\dot z=2JY,\quad
\dot U=P,\quad \dot P=z-U.
$$

These equations conserve the spin length and, at fixed $J$, the energy. The axial polarization $-i\bar v\times v$ stays fixed. Replacing the common polarization by its conjugate changes circulation handedness while preserving these radial equations. The sign of $U$ denotes a static response direction. Actual net occupation flow between the registers is $\dot z/2$, whose infinite-time average vanishes because $z$ is bounded.

## 2. When can the system remember a sign?

At fixed $z$, the lowest energy has $U=z,P=Y=0$ and $X=r=\sqrt{N^2-z^2}$. For $K>0,J>0$ the resulting curve is

$$
-Jr-\frac{K}{4}(N^2-r^2)
=-\frac{KN^2}{4}-\frac{J^2}{K}+\frac K4(r-2J/K)^2 .
$$

There are two distinct minima precisely when $J<J_c=KN/2$. They have $z=U=\pm\sqrt{N^2-(2J/K)^2}$. Otherwise the minimum is balanced. At $c=0$ the trial gives $J_c=0.750426$ and $z_*=\pm0.799114$. At $J=1$ the balanced state is the sole minimum even if the total load varies, since the maximum of $J_c(N)$ is 0.785851 at the stated coefficients and $c=0$. Positive exterior energy lowers that maximum further. Merely adding occupation cannot induce symmetry breaking at unit exchange in this particular model.

A balanced initial state stays balanced for any symmetric pulse. Starting with the opposite sign gives a mirrored trajectory. The drive supplies no inherent preference for TetB.

## 3. A pulse with a permanent sign change

Prepare the negative minimum at $J_0$, abruptly increase $J$ to 1 for a duration $T$, then restore $J_0$ and keep it there. This imposed change is a proxy for compression. A mechanical law that generates it upon binding has yet to be derived. At both jumps the state is continuous. The total external work is $(1-J_0)(X(T)-X(0))$.

Define the lowest possible energy at a specified zero crossing. At $z=0$ it is $E_z=-J_0N$. At $U=0$ the radial penalty contributes $z^2/8$. Set $L=K-1/2$. Then

$$
E_U=\begin{cases}
-LN^2/4-J_0^2/L,& LN>2J_0,\\
-J_0N,& LN\le2J_0 .
\end{cases}
$$

**Persistence criterion.** If both signs are positive at release and $H_{J_0}<\min(E_z,E_U)$, neither variable can ever return to zero. Every continuous return would pass through one of the two forbidden energy surfaces. This is a sufficient condition. Failing it alone gives no conclusion about the future.

With $c=0$ and the selected duration $T=12$, $z=0.781285$ and $U=0.820970$ at release. Energy changes from $-0.385429$ to $-0.361855$ with external work $+0.023574$. The two crossing energies are $-0.272020$ and $-0.312391$. The strictly positive margin exceeds 0.049. The motion is bounded and continues without an energy sink. These shifted energy values do not represent negative physical mass or an absolute binding energy.

**Exploratory timing.** The pulse durations were selected after inspecting the model. In the baseline sweep from 0 to 16 in increments of 0.01, 68 of 1,601 durations at peak exchange 1 meet the positive sign and barrier tests. At duration 6 the criterion fails. Replacing the two jumps with smooth squared-sine ramps of widths 0.1, 0.5, 1, 2 and 4, separated by a plateau of length $12-\text{width}$, also passes numerically. The interval proof below concerns the square pulses only.

## 4. Include the electric energy of a neutral exterior

The [Gauss calculation](../../../electron-configurations/resonant-face-pairs/GAUGE_GAUSS_MATCHING.md) requires a specified source and field normalization. Here the source assignment is explicit. Put $z$ at the centre and distribute the compensating $2p_\theta=-z$ uniformly over the outer vertices of a finite tree. Impose discrete Gauss law with outward edges and unit quadratic stiffness, and take the field to settle instantaneously. This is an additional quasi-static energy, distinct from the local response oscillator. There is no derivation of a microscopic charge density from the rotor.

The first four edges then carry $z/4$ apiece. Extending each branch to three more leaves gives twelve second edges carrying $z/12$ apiece. The field outside all compensating sources has zero net monopole. The energy $\frac12\sum_e E_e^2=c z^2/2$ gives $c=1/4$ or $1/4+1/12=1/3$. The verifier solves both incidence systems exactly. The layers are imposed to test energetic feedback. They are not predicted atomic shells.

The original $T=12$ loses its energy certificate when either exterior is added. A second timing search found $T=11.74$ works for all three choices with each system prepared at **its own** negative minimum.

| Exterior | Initial $z=U$ | Release $z$ | Release $U$ | Margin below both barriers |
|---|---:|---:|---:|---:|
| None | −0.799114 | 0.691073 | 0.926636 | 0.007930 |
| Four edges | −0.712463 | 0.690515 | 0.643541 | 0.025101 |
| Four then twelve | −0.645848 | 0.580305 | 0.577566 | 0.003512 |

With the assumed source dictionary, $z$ reversing sign reverses each inner Gauss edge. The local radial read $U$ lags behind it during the motion. A neutral exterior is compatible with a signed internal field. Conservation would forbid creating net electric charge merely by relabelling the two chambers. The model has no Maxwell radiation, causal exterior evolution or physical value of $e$.

## 5. What observation would diagnose a valence shell?

For a spherically averaged hydrogen atom take $x=r/a_0$ and $F(x)=4\pi\epsilon_0 r^2 E_r/e$ in the usual electrostatic convention. Outside the proton, $F$ equals the enclosed charge in units of $e$. The radial probability density per unit $x$ is $-F'(x)$. The conventional hydrogen solutions give

$$
F_{1s}=e^{-2x}(1+2x+2x^2),\qquad
F_{2s}=e^{-x}(1+x+x^2/2+x^4/8).
$$

Both decrease from one to zero. The first gives one radial peak at $x=1$. The second has a node at $x=2$ between peaks at $3\pm\sqrt5$. In particular the radial electric field can point outward throughout both profiles. The shell information is in the spatial variation of enclosed charge. A reversal at the core alone supplies no radial length scale, nodes, electron count or angular spectrum.

**Next test.** Allow the compensating occupation to move among radii in a common, independently specified field and kinetic energy. Solve for the ground state and first radial excitation without inserting their profile, then compare these dimensionless radii and screening curves. Deriving a valence configuration for many electrons would additionally require the allowed occupations and exchange. See the repository's [electric binding and orbital winding study](../../../electron-configurations/resonant-face-pairs/ELECTRIC_WINDING.md).

## 6. Reproduce and audit

    python certificate.py
    python verify.py
    python plot.py

The first script uses only Python integers. The other scripts use NumPy, SciPy, SymPy and Matplotlib. [Interval output](intervals.txt) · [Numerical controls](numerical.txt) · [Plot source](plot.py).

**Interval method.** The step is $h=1/50$. All interval endpoints use integers in units of $2^{-180}$ with outward rounding, including initial square roots. Each step computes Taylor coefficients through order 36 by convolution of the polynomial right-hand side. The code stores coefficients already multiplied by $h^k$. To bound the omitted term, spin conservation gives $|X|,|Y|,|z|<1$. The forced oscillator solution and $|U(0)|<1,P(0)=0$ give $|U|,|P|\le 1+t\le13$ during each tested pulse.

At any point of that interval, the unscaled absolute Taylor coefficients of degree $k$ are bounded by $10^k$ for the spin and $13\cdot10^k$ for the oscillator. For the induction, $0<L<2$ gives a bound of $8.5\cdot10^k$ for the coefficient of $a=Lz+U/2$. For $Y$ the next coefficient is bounded by $(8.5+2/(k+1))10^k$, sufficient for $k\ge1$. For $k=0$ use the sharper $L<1.3$ for all four examples, giving $1.3+6.5+2<10$. The other equations satisfy their respective bounds directly. Thus Taylor's remainder is at most $13(10h)^{37}$ per coordinate. The code enlarges each step by this amount and checks the final interval against strict barrier intervals. The proof certifies this specific reduced initial-value problem, independently of the floating-point trajectory.
