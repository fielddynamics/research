# When the three subgates pulse and the fourth face responds

[Figure PDF](gate-pulses.pdf) · [Python verifier](verify_gate_pulses.py) · [Numerical results](gate-pulses.json) · [Nested geometry](NESTED_GATES.md)

**Finding.** The nonlinear Stage VII cell admits an exact oscillation with all three local gates occupied at once and both fourth faces empty. Perturbations in the other chamber can grow over specific intervals of initial norm. The Stage IX graph has direct couplings that rule out this exact separation for the same corner preparation. These are predictions of different equations. Neither calculation identifies a nuclear mass threshold.

![Pulse, multiplier and measured fourth-face response in Stage VII](gate-pulses.png)

## 1. An exact phase condition for nine corner inputs

Use the [33-coordinate Stage VII cell](../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py). Label the fourth face by 3. Prepare **only** the three lateral corners of each of TetA's other three faces. The nine amplitudes $x_{ij}$ may have arbitrary magnitudes and phases. Let

$$s_i=\sum_{j\ne i}x_{ij},\qquad S=s_0+s_1+s_2,\qquad N=\|x\|^2.$$

Initially the three local centers $g_i$ obey $\dot g_i=2i s_i$. In particular, three occupied corners can cancel. A single nonzero corner already drives its subgate. The dynamics have no binary requirement that a face fill before its gate responds.

**Claim.** Both entire fourth faces stay empty for all time if and only if $S=0$ for these initial data.

*Necessity.* With only TetA excited, the real cross-chamber overlap starts at zero. The local centers start at order $t$ and the shared Origin at order $t^2$. Until TetB has an amplitude, the cross gain vanishes. Its first possible input here is through the shared Origin, giving TetB amplitude $O(t^3)$ and hence gain $O(t^3)$ or smaller. Through cubic order the two fourth-face centers obey the same expansion from the three-step path corner → local center → Origin → fourth center,

$$G_A(t)=G_B(t)=-i S t^3/3+O(t^4).$$

*Sufficiency.* In each face the corner mean $a_i=s_i/\sqrt3$ in a normalized basis and its local center evolve, while the Origin stays empty, under

$$i\frac{d}{dt}\binom{a_i}{g_i}=
\begin{pmatrix}-2&-2\sqrt3\\-2\sqrt3&-9.9\end{pmatrix}\binom{a_i}{g_i}.$$

The remaining zero-sum corner directions have eigenvalue 1 and never drive a center. With $S=0$, the three means and the three centers separately sum to zero throughout this evolution. Thus the Origin stays empty. TetB stays empty, the overlap and gain remain zero, and this trajectory solves the full nonlinear equation.

The eigenvalue gap is $\Delta=\sqrt{11041}/10$ and the occupation period is $T=2\pi/\Delta=0.59796486$ in model units. Consequently

$$|g_i(t)|^2=\frac{4800}{11041}\,\frac{|s_i|^2}{3}\sin^2(\pi t/T).$$

For equal nonzero $|s_i|$, cancellation requires three directions separated by 120° in the complex plane. This follows by squaring $|s_0+s_1|=|s_2|$ and cycling. The local occupations then pulse in synchrony. The phases are prepared and preserved. This does not establish spontaneous phase locking.

For uniform corners within each face, the three local gates together reach **43.4743%** of total squared norm halfway through each cycle. The remaining norm is in the corners. Occupation returns to the corners at the end of every cycle.

## 2. Does a small disturbance stay small?

The following test uses the uniform-corner pulse above. Let $q=(1,\rho,\rho^2,0)/\sqrt3$ with $\rho=e^{2\pi i/3}$. In each chamber make three orthonormal columns. Their nonzero entries are $q_i/\sqrt3$ on lateral sites $(i,j)$, $q_i$ on local centers, and $(q_j+q_i/3)/\sqrt{8/3}$ on lateral sites respectively. Denote the two embedding matrices by $A,B$. They satisfy $H_0 A=AM$, $VA=BK$ and the exchanged identities with

$$M=\begin{pmatrix}-2&-2\sqrt3&0\\-2\sqrt3&-9.9&0\\0&0&1\end{pmatrix},
\qquad K=\begin{pmatrix}
1/6&1/\sqrt3&-\sqrt2/3\\
1/\sqrt3&1&-\sqrt{8/3}\\
-\sqrt2/3&-\sqrt{8/3}&-1/6
\end{pmatrix}.$$

The fourth-face occupation in a chamber equals $3/8$ times the squared magnitude of the third coefficient. That mode has **zero central amplitude** but nonzero fourth-face corners. Reading only its center would miss the response.

Write $L=M-E_{\min}I$ to remove the common phase, $z(t)=\exp(-iLt)e_1$, $v(t)=Kz(t)$. The orbit in TetA has coefficients $\sqrt N z(t)$. The TetB linear perturbation $b$ obeys

$$i\dot b=L b+\frac{2N}{\chi}v(t)\operatorname{Re}[v(t)^\dagger b],\qquad\chi=59/308.$$

Here $2/\chi$ is the derivative of the repository gain at zero, with its default parameter $\tau=1$. For other positive $\tau$ the factor becomes $(1+\tau)/(\tau\chi)$, so the band locations rescale. The test concerns a perturbation to an exact solution with zero gain. Simply increasing $N$ never opens the gate on that undisturbed trajectory. Indeed, replacing the chamber vector $A$ by $A\cos\theta+iB\sin\theta$ also gives zero real overlap for this pulse, because $K$ is Hermitian.

### Numerical Floquet test

Integrate the six real tangent variables through one period. The resulting real symplectic map $F$ has a unit multiplier from the quadrature solution $b=iz$. Symplectic pairing gives at least two unit roots. The other four roots come in reciprocal pairs with half-sums $x,y$. Compute

$$p=x+y=(\operatorname{tr}F-2)/2,\quad q=x^2+y^2=(\operatorname{tr}F^2+2)/4,\quad r=xy=(p^2-q)/2.$$

The verifier brackets changes of sign in $1+p+r$, $2q-p^2$, and $1-p+r$, and tests against direct eigenvalues. A multiplier of magnitude greater than one gives exponential growth of a linear perturbation. Unit magnitude alone does not establish nonlinear stability or exclude slower drift.

| Initial squared norm $N$ | Peak $N$ | Peak amplitude factor per cycle |
|---|---:|---:|
| 2.09784–2.16877 | 2.13324 | 1.03116 |
| 5.35618–6.20089 | 5.77296 | 1.15295 |
| 6.54303–6.60085 | 6.57180 | 1.01982 |

These are numerical intervals found on $0\le N\le8$ using a 0.01 grid and refined roots. Narrower features could be missed. Changing solver tolerances moved the reported endpoints by less than $10^{-8}$. No input mass, nuclear energy, or fit enters. The convention $N=1$ is outside these observed growth bands.

### Check against all 33 complex equations

Start the full nonlinear system at $\sqrt N(\sqrt{1-\epsilon^2}A e_1+\epsilon B e_1)$. At five loads and $\epsilon=10^{-7}$ the relative Euclidean error between the fourth-face occupation traces from the full and tangent equations, sampled once per cycle through 40 cycles, was below 0.1%. Total norm drift was below $10^{-9}$.

At $N=5.77$, a seed amplitude fraction of $10^{-5}$ produced a sampled peak TetB fourth-face occupation of **0.00870%** of total norm at cycle 62. It subsequently decreased. The corresponding largest sampled fraction for $N=1$ was $2.61\times10^{-12}$. Varying the seed from $10^{-4}$ to $10^{-6}$ moved the peak from cycle 43 to cycle 77. The three TetA local occupations remained equal in these runs. A small growing response is compatible with preserved local balance and conserved total norm. It is not a measurement of outward decay.

## 3. Stage IX gives a different, exact onset law

Use the [36-coordinate Stage IX graph](../hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py) and the same restriction to nine initial corner coordinates. In [the nested-gate notation](NESTED_GATES.md), let $p$ collect the three common-tip corners. Let $r_i$ sum the two remaining outer-face inputs carrying vertex label $i$ for each of the three base vertices. The squared initial drive into the two entire fourth faces and the coherent part of the local drive are

$$D=\|r\|^2+\|p\|^2+|\sum_i p_i|^2,\qquad
C=|\sum_i\dot g_i|^2/3=|\sum_i(r_i+p_i)|^2/3.$$

Cauchy–Schwarz gives $D\ge (|\sum r_i|^2+4|\sum p_i|^2)/3\ge4C/5$. The bound is sharp when all three tip inputs are 1 and the other six are 2. For three uniform corner amplitudes $c_i$ per face, $D=2(\|c\|^2+|\sum_i c_i|^2)$, positive for every nonzero input.

Even with nonuniform corners chosen to make $D=0$, both faces cannot stay empty if any local subgate starts moving. On the three-dimensional nullspace of the first drive, exact matrix multiplication gives $(H^2x)_{B,\mathrm{corners}}=-2(Hx)_{\mathrm{local}}$. Thus

$$x_{B,\mathrm{corners}}(t)=i t^2\dot g(0)+O(t^3).$$

Stage IX has direct chamber and face links. Its linear scaling also precludes a norm-dependent threshold for a fixed normalized pattern. Which coupling is appropriate for the physical system remains unresolved.

## Reproduction

Run `python verify_gate_pulses.py --plot` in this directory with NumPy, SciPy, SymPy and Matplotlib. The verifier uses the native Stage VII file and the adjacent Stage IX reconstruction. The formulae follow by algebra, with floating-point checks of the embedded matrices and exact integer/rational checks of the Stage IX identities. The stability intervals and time histories are numerical.
