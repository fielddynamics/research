# Frequency matching, chamber imbalance and conserved charge in Stage VII

**Result within the 33-amplitude model.** At unit occupation the lowest even and odd modes lock to the same frequency. Their relative phase selects any TetB minus TetA occupation from −0.973145 to +0.973145 at exactly the same minimum energy. Moving slightly away from the matching condition produces an exact beat. Half a beat exchanges the chambers up to a common phase. This excludes a nonzero continuous, phase-invariant, chamber-odd conserved charge on this family, even for nonlinear charge formulas.

This calculation uses the [inherited Stage VII cell](../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py) at its original vertex parameter $t=1$. All variables are dimensionless. No atomic data enter. The lowest states are tetrahedral scalars. Their bond currents can be nonzero, but their axial core moment vanishes. The [circulating solution](#a-separate-test-on-the-circulating-state) requires a separate test.

![Even and odd frequencies meet at a common gain. A small change in occupation produces a full cycle of chamber exchange.](parity-response.png)

## Exact minimum at fixed total occupation

Write $N=z^\dagger z$, $u=z^\dagger Vz/2$ and $\chi=59/308$. The Hamiltonian and effective generator are

$$
H=z^\dagger H_0 z+F(u),\quad
F(u)=4\left[|u|-\chi\log(1+|u|/\chi)\right],\qquad
K(g)=H_0+gV,\quad g=F'(u)/2=\frac{2u}{\chi+|u|}.
$$

At any trial gain $|g|<2$ let $u_g=\chi g/(2-|g|)$. Convexity of $F$ and the lowest eigenvalue bound give

$$
H\ \ge\ N\lambda_{\min}(K(g))+F(u_g)-2g u_g.
$$

Equality requires precisely a lowest eigenvector with overlap $u_g$. This gives a global certificate over all 33 complex amplitudes and avoids relying on a local search.

Let $S$ exchange chambers and fix the Origin. Both matrices commute with $S$. In each parity take the normalized uniform outer and inner vectors, with the Origin appended in the even sector. The even and odd blocks are

$$
K_e=\begin{pmatrix}
-2-g/2&-\sqrt3(2+g)&0\\
-\sqrt3(2+g)&-9.9-3g&-\sqrt8\\
0&-\sqrt8&0
\end{pmatrix},\qquad
K_o=\begin{pmatrix}
-2+g/2&-\sqrt3(2-g)\\
-\sqrt3(2-g)&-9.9+3g
\end{pmatrix}.
$$

**Spectral certificate.** On $[-0.081,0]$ both lowest block eigenvectors can be chosen positive in these coordinates because their off-diagonal couplings are strictly negative along a connected chain. Thus the even lowest frequency increases as $g$ decreases and the odd one decreases. The remaining 28 dimensions lie above $-11.4$ throughout. The verifier proves positive definiteness of the shifted restriction at both endpoints by exact rational $LDL^\top$ factorization. Affine dependence on $g$ extends positivity to the interval. The even root stays below $-11.5$. At $-0.081$ only the odd root is below $-11.51$, while at zero the even root is lowest.

Eliminating the common eigenvalue from the two characteristic equations yields

$$
110250g^6-77175g^5-1548610g^4+46417g^3+9672372g^2-8790560g-768000=0.
$$

Exact root counting isolates a single crossing on that interval. The numerical values are

$$
g_*=-0.080284316901,\qquad \omega_*=-11.511579305699,
\qquad \lambda_3-\omega_*=0.203709079.
$$

Choose real unit eigenvectors $x,y$ of even and odd parity with $x^\top D y>0$, where $D$ is −1 on TetA, +1 on TetB and zero at the Origin. Put $h_e=x^\top Vx/2$, $h_o=y^\top Vy/2$. At the match these are $-1.805457453$ and $1.917577636$. The cross term $x^\top Vy$ vanishes by parity. Consequently all the following states saturate the bound when $N\ge N_*$,

$$
N_*=\frac{u_{g_*}}{h_e}=0.004437188109,\quad
b=\frac{u_{g_*}-Nh_e}{h_o-h_e},\quad a=N-b,\qquad
z_\phi=\sqrt a\,x+e^{i\phi}\sqrt b\,y .
$$

They exhaust the minima up to common phase because the lowest eigenspace has dimension two. For $0<N<N_*$ the even state alone realizes equality at the unique $g\in(g_*,0)$ solving $Nh_e(g)=u_g$. Indeed the lowest block eigenvalue is concave as a minimum of affine functions, so its half-derivative $h_e(g)$ is nonincreasing while $u_g$ is strictly increasing.

The chamber imbalance is $Q=z^\dagger Dz=2\sqrt{ab}\,x^\top Dy\cos\phi$. Above threshold a whole interval of $Q$ has identical energy. At $N=1$ the odd occupation is $b=0.482790587624$ and the interval has half-width $0.973144893216$. Each state remains stationary up to a common rotation. An isolated system does not drift along this interval simply because it is flat.

## Half a beat rules out an odd conserved charge on this family

The even and odd occupations $\|(1\pm S)z/2\|^2$ are separately conserved by the full evolution because $[S,K(g)]=0$ at every gain. Both occupations are unchanged by chamber exchange. Hold $N>N_*$ fixed and shift $b$ slightly. Let $x(g),y(g)$ follow the two lowest block modes. Solve

$$
(N-b)h_e(g)+b h_o(g)=u_g.
$$

The left side is nonincreasing in $g$, and the derivative of the right side is positive. A unique nearby solution exists. At the crossing the derivative with respect to $b$ of the left side is $h_o-h_e>0$, so changing $b$ detunes the two frequencies. Parity kills the cross overlap for every phase and all times. Hence the following is an exact nonlinear orbit,

$$
z(t)=e^{-i\omega_e t}
\left[\sqrt{N-b}\,x(g)+e^{i(\phi-\Delta t)}\sqrt b\,y(g)\right],
\qquad \Delta=\omega_o(g)-\omega_e(g).
$$

For $\tau=\pi/|\Delta|$ this gives $z(t+\tau)=e^{-i\omega_e\tau}Sz(t)$. If a conserved read $J$ is invariant under common phase and changes sign on exchanging chambers, then

$$
J(z(t))=J(z(t+\tau))=J(Sz(t))=-J(z(t)).
$$

It therefore vanishes along every such detuned orbit. Continuity as $b$ returns to its matching value gives zero on **every** matched state too. This extends the [quadratic charge test](../electron-configurations/resonant-face-pairs/IMPEDANCE_AND_UNIT_CHARGE.md) to arbitrary continuous reads on this family. It makes no claim about other branches, additional boundary variables or discontinuous sector labels.

There is a positive stiffness for the conserved **odd-mode population**. At fixed $N,b$, the same tangent bound applies with $a\omega_e+b\omega_o$ because these are the lowest frequencies in each parity near the crossing. Differentiating that minimum at fixed $N$ gives

$$
\frac{dE}{db}=\Delta,\qquad
\frac{d^2E}{db^2}=\frac{2(h_o-h_e)^2}{u'_g-a h'_e-b h'_o}=170.328005392
\quad (N=1,\ g=g_*).
$$

The numerical test increases $b$ by $0.0004$ solely to make the beat visible. The exact predicted detuning is $0.068429717$ and the period is $91.819542$. Direct integration of all 33 amplitudes in a common rotating frame agrees within $2\times10^{-11}$ in amplitude in the recorded run. The positive population stiffness and the zero chamber-imbalance stiffness refer to different observables.


## What the 21 contrasts measure after full relaxation

Use the [same uniform child allocation and Walsh projector](README.md). Write $D_c$ for $D$ restricted to the eight central sites, $I_c=z^\dagger D_c z$ and $w_{ijk}=4\mathbf1_{i=j}-1$. On the matched family the signed tile populations are uniform separately on central and lateral sites. Relative to the balanced phase $\phi=\pi/2$, their change $r$ satisfies

$$
I_c=\rho Q,\qquad \rho=\frac{x^\top D_c y}{x^\top D y}=0.883057514070,\qquad
P_{21}r=\frac{(4\rho-1)Q}{192}w .
$$

This gives $\|P_{21}r\|^2/Q^2=0.033396818010$ away from zero. **The contrast changes even when energy stays constant.** The earlier four-carrier result used different states and fixed pair occupations. Its coefficient and stability threshold cannot be transferred to this minimum.

To measure how much the central occupancy can readjust, expand around $z=\sqrt a\,x+i\sqrt b\,y$ at fixed norm. Set $T=D_c-\rho D$ and $L=K(g_*)-\omega_*\,1$. The relaxed quadratic cost at prescribed changes in $I_c,Q$ is

$$
\delta E_{\rm quad}=\frac{k}{2}(\delta I_c-\rho\,\delta Q)^2,\qquad
k^{-1}=2\left[a(Tx)^\top L^+(Tx)+b(Ty)^\top L^+(Ty)\right].
$$

To see this, write a perturbation as $v+i s$. Only odd $v$ and even $s$ couple to the two signed observations at first order. Those components leave norm and overlap unchanged to first order. Their quadratic energy is $v^\top Lv+s^\top Ls$. The remaining components have nonnegative energy, including the nonnegative saturation curvature. The residual observation is $2\sqrt a\,(Tx)^\top v+2\sqrt b\,(Ty)^\top s$. Both source vectors are orthogonal to the kernel by the choice of $\rho$. Constrained least squares gives the stated inverse. The free relative phase sets $\delta Q$ independently. The minimizing displacements are uniform in each tile class by symmetry.

A trial energy $+C\|P_{21}r\|^2$ therefore adds $C(\delta I_c-\delta Q/4)^2/12$ along the minimizing displacements. All other contrast components add nonnegative terms. Minimizing over $\delta I_c$ gives, for $C>0$,

$$
E_{\rm relaxed}''(0)=\frac{(\rho-1/4)^2}{1/k+6/C}.
$$

| Total occupation | Central transfer stiffness $k$ | Imbalance stiffness at $C=0$ | Limit as $C$ grows |
|---:|---:|---:|---:|
| 0.01 | 5586.395179 | 0 | 2238.813878 |
| 0.1 | 536.833003 | 0 | 215.142169 |
| 1 | 53.474562 | 0 | 21.430563 |
| 2 | 26.731507 | 0 | 10.712967 |

The independent calculation uses the original Hessian in 66 real coordinates, removes the common phase and norm directions and solves the constrained linear systems. The table concerns static constrained response. The original Hamiltonian supplies $k$ and leaves $C=0$. A positive $C$ would be a new interaction. This does not derive a unit electric charge, vacuum impedance or an atomic gap.

## A separate test on the circulating state

Take the existing $g=1$ balanced circular solution $p$ at $\omega=11/10$. Let $d$ be its restriction to the inner sites. Rotate those amplitudes together by $p(\epsilon)=p+(e^{i\epsilon}-1)d$. Every site population, the total norm and chamber parity are unchanged. The inherited vector gives $\|d\|^2=2/77$, $p^\dagger Vd=2/7$ real, and the inner block of $K(1)$ acts on $d$ with eigenvalue $-8.9$. The first variation of $u$ vanishes, so

$$
\left.\frac{d^2 H(p(\epsilon))}{d\epsilon^2}\right|_{0}
=2d^\dagger(K(1)-\omega\,1)d=-\frac{40}{77}.
$$

Any correction depending only on the site populations stays constant on this path. It cannot turn this state into a fixed-norm local energy minimum. Negative energy curvature alone does not establish a growing dynamical perturbation. A follow-up should test a phase-sensitive or boundary-flux variable and verify its transformation under the half-cycle exchange before using it as a charge.

## Reproduction

From the repository root with NumPy, SciPy and SymPy installed, run

~~~sh
OPENBLAS_NUM_THREADS=1 python research/isobar-contrast/verify_parity_response.py
~~~

Add `--figure research/isobar-contrast/parity-response.png` with Matplotlib installed to regenerate the figure. The checks include the exact spectral certificate, 41 low-load states, 325 matched mixtures, direct beat integration, 102 detuned phase checks, 30 constrained Hessian comparisons and the phase rotation of the circulating solution.
