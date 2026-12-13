# Autonomous TetA–TetB exchange on the octahedral core

**Question.** Can the existing 15-site vortex graph reverse the signed quartet without a prescribed pulse? Does that reversal switch four transmitting channels?

**Finding.** At matched on-site energies and corner couplings the fixed graph acts as **spatial inversion on a nine-dimensional subspace** after a half exchange cycle. Every zero-sum TetA corner pattern moves to its opposite TetB corners. The six core vertices exchange with their antipodes. A circular example reverses its signed quartet while preserving the core current and the total winding flux. The exchange is periodic. It gives no permanent binding.

**Additional hypothesis.** A quadratic coupling to independent probes can rotate a four-dimensional transmitting subspace between the two quartets. There are always eight dark combinations in that instantaneous model. During the transition eight individual contacts participate. The original linear graph has a fixed probe response and cannot implement this extra coupling on its own.

[Two-page illustrated summary](exchange.pdf) · [Exact algebra](theorem.py) · [Full graph tests](experiment.py) · [Check log](checks.txt)

![Prepared winding undergoing free exchange on the 15-site graph](page-1.png)

## 1. The missing corner mode

Start with [Vortices of the Stellated Octahedron](../../../../proofs/vortices-of-the-stellated-octahedron/) and the [previous signed-current study](../core-port-selection/). Use its signed matrix entries. The Field Origin is at zero, the core vertices are $f=\pm e_x,\pm e_y,\pm e_z$, and the corners are $A_i=s_i$, $B_i=-s_i$, with

$$
s_0=(1,1,1),\ s_1=(1,-1,-1),\
s_2=(-1,1,-1),\ s_3=(-1,-1,1).
$$

Let $u_i=s_i\cdot b$ for any complex three-vector $b$, using a bilinear dot product. For one polarization define a map $L_b$ from $(a,c,d)$ to site amplitudes,

$$
\psi_O=0,\qquad \psi_f=a(f\cdot b),\qquad
\psi_{A_i}=\frac{c+d}{2}u_i,\qquad
\psi_{B_i}=\frac{d-c}{2}u_i .
$$

The earlier two-mode pulse used $d=0$. The third coordinate $d$ places the same amplitude on antipodal corners. Its contribution to the core cancels. It can still interfere with $c$ in a measurement of either corner family.

Write $D$ for the common core site energy, $g_A,g_B$ for corner–core entries and $\epsilon_A,\epsilon_B$ for corner site energies. Set $\bar\epsilon=(\epsilon_A+\epsilon_B)/2$ and $\delta=(\epsilon_A-\epsilon_B)/2$. Direct multiplication gives $HL_b=L_b K$ where

$$
K=\begin{pmatrix}
D&g_A+g_B&g_A-g_B\\
g_A+g_B&\bar\epsilon&\delta\\
g_A-g_B&\delta&\bar\epsilon
\end{pmatrix}.
$$

This identity holds for arbitrary core–core hopping and arbitrary Origin couplings uniform within each family. Opposite core amplitudes cancel, as do the sums on each corner family. The Origin remains dark. Exchange passes through the octahedral vertices in this graph. No passage through a populated central site has been established.

## 2. Exact inversion theorem

**Assume** $D=\epsilon_A=\epsilon_B=\epsilon$ and $g_A=g_B=g\ne0$. Combine $L_{e_x},L_{e_y},L_{e_z}$ as the columns of $W$. The verifier checks $W^\dagger W=2I_9$. Its range allows three independently chosen patterns, namely any antipodally odd core amplitude and any zero-sum corner amplitude in each tetrahedron. The Hadamard corner vectors span the zero-sum space because $\sum_i s_i=0$ and $\sum_i s_i s_i^\top=4I_3$.

The reduced matrix is $\epsilon I+2g X$ in each triplet, with $X(a,c,d)=(c,a,0)$ and $X^3=X$. Thus, writing $\theta=2gt$,

$$
e^{-i2gtX}=I-i\sin\theta\,X+(\cos\theta-1)X^2 .
$$

At $\tau=\pi/(2|g|)$ the right side is $\mathrm{diag}(-1,-1,1)$. This sends $\psi_f$ to $\psi_{-f}$ and exchanges $\psi_{A_i}$ and $\psi_{B_i}$ with exactly the same complex amplitudes. For the spatial inversion operator $\mathcal I$,

$$
\boxed{e^{-iH\tau}W=e^{-i\epsilon\tau}\mathcal I W.}
$$

At $2\tau$ the state returns up to a common phase. The numerical 15-site exponential agrees on the nine normalized columns to a Frobenius residual below $3\times10^{-15}$. An explicit check excludes a universal inversion on all 15 coordinates for the tested matrix. In particular, a single occupied corner has a nonzero scalar component outside the theorem.

**Initially empty core.** Starting with $(0,1,1)$ puts all occupation on TetA. In units of the total squared norm the exact populations are

$$
P_A=\cos^4(gt),\qquad P_F=\tfrac12\sin^2(2gt),\qquad P_B=\sin^4(gt).
$$

The core reaches half the total and empties again at full transfer. [Unloaded trajectory](unloaded.csv)

## 3. A circulating preparation and the BBP midpoint

Choose $g=1$, $\epsilon=0$, $b=(1,i,0)$ and $(a,c,d)=(1,1,1)$ initially. These amplitudes have total squared norm 12. This initial condition contains the $+2$ eigenmode and the stationary $d$ mode. Put $z=e^{-2it}$. Then $(a,c,d)=(z,z,1)$ and

$$
\psi_{A_i}=\frac{1+z}{2}u_i,\qquad
\psi_{B_i}=\frac{1-z}{2}u_i .
$$

| Time | TetA fraction | Core fraction | TetB fraction | Corner coefficients |
|---|---:|---:|---:|---|
| $0$ | 2/3 | 1/3 | 0 | $1,0$ |
| $\pi/4$ | 1/3 | 1/3 | 1/3 | $(1-i)/2,(1+i)/2$ |
| $\pi/2$ | 0 | 1/3 | 2/3 | $0,1$ |
| $\pi$ | 2/3 | 1/3 | 0 | $1,0$ |

At the midpoint the two coefficients agree exactly with the [BBP endpoint factors in Test 54](../../../nuclear/shell-closure-lab/test-54-bbp-core/). The 50/50 statement refers to the **corner population**. Here the quarter-turn follows from the relative eigenfrequency and the selected observation time. This identity alone gives no physical clock or derivation of the graph from the BBP formula. [Full cycle](cycle.csv)

### Which current reverses?

For $i\ne j$, let $f,r$ be the two core vertices adjacent to both $A_i$ and $B_j$. Use $J_{m\to n}=2\operatorname{Im}(\bar\psi_n H_{nm}\psi_m)$ and $C_{ij}=\operatorname{Im}(\bar u_i u_j)$. Define a combined corner read by adding the four bonds from those two corners to the two vertices. For this preparation, before normalization,

$$
J^A_{ij}+J^B_{ij}=
\sum_{m\in\{A_i,B_j\}}\sum_{n\in\{f,r\}} J_{m\to n}
=C_{ij}\cos(2t).
$$

The earlier report coloured the TetA contribution alone. Here that contribution vanishes when TetA empties, so we explicitly follow the sum of the two families. The sum reverses its positive quartet at $\pi/2$. It is an overlapping local measurement, not a count of independent outgoing particles. The four direct equatorial currents remain constant. For the stated winding and signed core hopping $h$, three independent half-plane cuts retain the value $-2-2h$ before normalization. The original driven reversal changed total circulation. This autonomous exchange does **not** do that.

At $\pi/4$ the combined directional read vanishes even though $dP_B/dt=(2/3)\sin(2t)$ is maximal. At $\pi/2$ the reversed read is strongest while net transfer stops momentarily. These are different observables.

## 4. Robustness and loading conditions

Equal corner energies and equal bonds still allow exact loaded transfer for arbitrary $D$. Let $\Delta$ be either root of $\Delta^2-(D-\epsilon)\Delta-4g^2=0$. Start at $(a,c,d)=(\Delta/(2g),1,1)$. After removing a common phase the first two components rotate by $e^{-i\Delta t}$ while $d$ stays fixed. The corners exchange at $\pi/|\Delta|$. For inversion on all nine dimensions both roots must accumulate odd multiples of $\pi$ at once. The verifier includes $D=4/\sqrt3$, $\epsilon=0$, $g=1$ where the roots have ratio $-3$.

For unequal nonzero bonds at equal corner energy, put $G^2=g_A^2+g_B^2$. In signed corner coordinates the coupled direction is $(g_A,g_B)/G$. Its perpendicular is stationary in the corner rotating frame. Loading only one coupled branch and reversing its phase reflects the two-component corner vector by $I-2vv^\top$, with $v=(g_A,g_B)/G$. The transferred fraction from an initially TetA-only corner pattern is

$$
\frac{4g_A^2g_B^2}{(g_A^2+g_B^2)^2}.
$$

The formula was checked for 120 random static Hamiltonians with the corresponding preparation. A 10% larger B coupling transfers 99.10% in that protocol. With $\epsilon_A=0.3,\epsilon_B=-0.3$ and otherwise the original preparation, the B norm at the nominal exchange time is 69.09% of the initial corner norm. This latter number is a control at a single time, not an optimized upper bound. [Mismatch table](mismatch.csv)

## 5. Can four contacts switch without losing four independent modes?

![Four instantaneous modes carried by a changing set of contacts](page-2.png)

The earlier fixed linear probe has a response independent of the background. The following **additional boundary law** tests what a phase-sensitive probe would need. The endpoint cancellations and equal row norm are design constraints. They are not consequences of the bare Hamiltonian.

On the same twelve ordered labels define the antipodal sum and edge sum

$$
Q_{ij}=\frac{\psi_{A_i}+\psi_{B_i}+\psi_{A_j}+\psi_{B_j}}2,
\qquad V_{ij}=\psi_f+\psi_r .
$$

On the circulating trajectory these become $(u_i+u_j)/2$ and $z(u_i-u_j)/2$. Use the unnormalized state above. Let $T$ have one row per TetA label and one column per ordered pair, with the only allowed entry in column $(i,j)$ given by

$$
T_{i,(i,j)}=\tfrac12\bar Q_{ij}(Q_{ij}+iV_{ij}).
$$

A common phase cancels. Multiplying the state by an amplitude factor rescales this read by its squared magnitude. Unit row norm below assumes the stated normalization. With $T_+$ and $T_-$ the zero-one masks of the two opposite quartets, this gives

$$
T(t)=\frac{1+z}{2}T_++\frac{1-z}{2}T_- .
$$

**Why this form?** Restrict to common-phase-invariant homogeneous quadratics in just $Q,V$ with identical coefficients for every label. Write $\alpha |Q|^2+\beta\bar Q V+\gamma\bar VQ+\delta|V|^2$. Requiring the equatorial labels to remain silent forces $\delta=0$. Fix a common output phase by requiring unit amplitude on the first quartet and zero on its inverse at time zero. Then $\alpha=1/2$ and $\beta-\gamma=i/2$. The two nonzero candidates per row are $1/2\pm[\cos(2t)/2-(\beta+\gamma)\sin(2t)]$. Unit row norm for every time forces $\operatorname{Re}(\beta+\gamma)=0$ and $|\beta+\gamma|=1/2$. This leaves exactly the displayed rule and its complex conjugate. More general couplings need not obey this uniqueness result.

**Instantaneous versus permanent darkness.** The two masks have orthonormal rows and mutually disjoint support, so $TT^\dagger=I_4$. The projector $T^\dagger T$ has rank four and nullity eight. At the midpoint, two contacts contribute to each row. Four equatorial inputs are permanently dark and one cancelling combination per row is instantaneously dark. The intersection of all the instantaneous kernels has dimension four. The average projector is $(T_+^\dagger T_+ + T_-^\dagger T_-)/2$, of rank eight. A continuous constant-rank read cannot change from one set of four nonzero columns to a different set while keeping exactly four nonzero columns throughout. The four nonzero columns would have to stay independent and hence persist on an open interval about every time.

For comparison, the [existing symmetric optical read](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/OPTICAL_FOUR_PORT_RESONATOR.md) has $R_{i,(i,j)}=1/\sqrt3$. Here $TR^\dagger=I_4/\sqrt3$ throughout. Their ranks match, but the transmitting subspaces differ. If the edge amplitude is mismatched by a real positive factor $r$, the initial inverse-to-desired power ratio becomes $(1-r)^2/(1+r)^2$. The rotating read needs both phase matching and amplitude matching.

### Finite probe check

A conditional, Hermitian exchange block between twelve infinitesimal inputs and four outputs is

$$
H_{\rm probe}=\kappa\begin{pmatrix}0&T^\dagger\\T&0\end{pmatrix}.
$$

For frozen $T$ the input-to-output amplitude after $\pi/(2\kappa)$ is $-iT$. For a moving background, take one row and resolve its two participating inputs into symmetric and antisymmetric combinations. Multiply the latter by $z$ in the rotating frame. In the order symmetric, rotated antisymmetric, output, the exact block is

$$
\begin{pmatrix}0&0&\kappa/\sqrt2\\0&2&\kappa/\sqrt2\\\kappa/\sqrt2&\kappa/\sqrt2&0\end{pmatrix}.
$$

[Probe results](probes.csv) compare this reduction to direct integration of the moving read. At $\kappa=1$ the initial label transfers 27.64% over the nominal frozen interval while its inverse transfers 55.43% in a separate trial. At $\kappa=16$ the figures are 99.51% and 0.39%. A snapshot is a good guide only if the probe samples a sufficiently short interval. This calculation ignores finite-amplitude backreaction and does not derive a physical coupling strength.

## 6. Research decision and reproduction

The single-field inversion and periodic exchange follow from the matched graph. The transmitting rule is conditional. Permanent capture would require explaining how the second half of the cycle is interrupted or how energy and phase are shared with additional degrees of freedom. The current finite system supplies neither a settling mechanism nor a physical time scale.

Run from this folder with Python 3, SymPy, NumPy, SciPy and Matplotlib. The download includes the two sibling source files needed for the original graph.

    python theorem.py
    python experiment.py
    python plot.py

[Theorem verifier](theorem.py) · [Numerical controls](experiment.py) · [Plotting code](plot.py). The calculations check the stated matrix and response identities. They do not compare the model to experimental data.
