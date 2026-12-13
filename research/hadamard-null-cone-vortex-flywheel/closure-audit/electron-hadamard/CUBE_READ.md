# Three Hadamard sweeps and a fixed cube of oscillators

[Diagram](cube_read.pdf) · [Sparse simulation](cube_read.py) · [Exact algebra](cube_proof.py) · [Sampling certificate](cube_timing.py) · [18 tests](test_cube_read.py) · [Run record](cube_suite.txt)

**Question.** Can a fixed reciprocal network transmit all 21 invariant contrasts from an unprocessed 64-entry input without explicitly averaging the interaction orders?

**Answer within the proposed model.** Yes. The six shortest paths to the opposite corner of a cube supply all six orders. Seven fixed groups of receivers sampled three times recover the 21 contrasts if the total is also available. One of the three choices of receiver phase can see only 14. The two other choices both work. The 64-address transform remains exactly three commuting four-port sweeps throughout.

**Physical scope.** This is a construction on 2,048 complex coordinates. It uses the earlier oscillator's cube graph, the contact rotations, and a new rule coupling a port label to an address shift. It is a linear, conservative extension. The eight-variable nonlinear oscillator has no 64-address register in its original equations. Its spectrum alone cannot establish the proposed rule. No particle data, binding energies or mass scale enter this experiment.

![Corner-to-corner paths and the rank of the three measurements](cube_read.png)

## 1 · Separate the three operations

| Operation | What it does | Why three appears |
|---|---|---|
| Walsh transform | Changes basis on the 64 addresses | Three two-bit digits, each read by a four-point Hadamard |
| Propagation | Couples adjacent corners and transports the inventory | Reaching the opposite corner requires crossing all three cube directions |
| Measurement | Resolves the temporal responses of seven groups | Three signed samples supply 21 scalar observations |

The [earlier derivation](OSCILLATOR_SWEEPS.md) found the complete three-sweep transform and a loss of two contrasts for a particular **ordered interaction**. Its proposed repair explicitly averaged three cyclic orders. This experiment puts the interaction on a fixed undirected graph. The time samples are separate from the basis change.

### Full π coverage and receiver rank

The [repository π walk](../../../3%20sweep%20understanding/README.md) reaches **64 of 64 addresses and 21/21/21 across the three banks** at digit 333, counting the leading octal 3. The final new transition is (3,2). [Replay](pi_replay.py) checks the archived octal prefix against all 332 transition rows. Reading a **retained** full cube output in first-visit order is a row permutation. Its rank is 64 and the invariant contrasts have rank 21 [in the simulation](pi_results.txt). No time per π digit is assumed. The lower ranks below apply to intentionally restricted measurements in a separate experiment. They are unrelated to the completeness of the π walk.

## 2 · A fixed generator in address coordinates

Let $r\in\{0,1\}^3$ be a cube vertex, $x=(i,j,k)$ an address of three two-bit digits, and $u$ a four-port amplitude. There are $8\cdot64\cdot4=2048$ complex coordinates. On each digit $d$ define the shift $T_{d,p}$ by XOR with the two-bit symbol $p$. On ports use the pole average $A_p=(I+C_p+C_p^2)/3$ from the [contact study](CONSERVED.md). This leaves the pole fixed and replaces the other three entries by their mean. Write $X_d$ for cube bit flip $d$.

The new hypothesis couples a shift to the **same** pole and assigns one digit to each cube direction. With inverse coupling as the unit of time, take

$$K_d=\frac14\sum_{p=0}^3 T_{d,p}\otimes A_p,\qquad
\mathcal H=\sum_{d=1}^3 X_d\otimes K_d,\qquad i\dot\psi=\mathcal H\psi.$$

All shifts are involutions, and each pole average is symmetric. Thus $\mathcal H$ is real symmetric and evolution conserves squared norm. The code constructs the sparse matrix from XOR, cube edges and the pole rotations directly. It has 61,440 nonzero entries. The simulator never evaluates a Walsh transform to propagate the input.

Prepare $\psi(0)=|000\rangle\otimes b\otimes e_0$ with arbitrary $b\in\mathbb C^{64}$ and physical port zero. Read physical port zero at $111$, removing the common factor $i$. No orbit average, phase table, or contrast coefficients enter preparation. The receiver uses coherent amplitudes.

The first two powers of $\mathcal H$ cannot connect the opposite corners. At order three,

$$\langle111|\mathcal H^3|000\rangle
=\sum_{\pi\in S_3} K_{\pi(3)}K_{\pi(2)}K_{\pi(1)}.$$

Each bit has to flip once. This is the sum over the six orders, including both senses of each cyclic path. Higher odd powers include backtracking. The calculations below use the full exponential. The cubic identity alone would leave the finite-time answer open.

## 3 · Exact transfer through the three-sweep spectrum

Use $U=(H_4/2)^{\otimes3}$ with the [spectral kernel](../../../spectral/spectral_kernel.py) bit convention. Each address shift becomes its Walsh character. This splits the autonomous graph into 64 blocks of size 32. In the port Walsh basis, a block at frequency $q=(a,b,c)$ uses three local matrices $\widehat A_{q_d}$. Their common entry is $\mathbf1[q_d=0]$ and the polar block has

$$3(\widehat A_{q_d})_{uv}=\mathbf1[u\oplus v=q_d],
\qquad u,v\in\{1,2,3\}.$$

For digit zero this polar block is $I/3$. Every nonzero digit swaps two axes with weight $1/3$ and suppresses the third. The polar label transported along a path must change by the XOR of the crossed digits. On reaching the opposite corner its net change is always $a\oplus b\oplus c$, even with backtracking. Consequently using the same physical port $p$ at both ends adds only a known Walsh sign $\chi_p(a\oplus b\oplus c)$.

Let $\theta=t/3$, $s=\sin\theta$, and $f_q$ be the polar transfer for the unit polar part of physical port zero. The table gives the complete imaginary part of the corner response with the common factor $i$ removed.

| Frequency digits | Bins | Contrast orbits | $f_q(\theta)$ |
|---|---:|---:|---|
| All zero | 1 | separate total | $s^3$ |
| One nonzero symbol type | 21 | 7 | $2s^3/3$ |
| Two different nonzero symbols and a zero | 18 | 6 | $s(1-\cos(\sqrt2\theta))/3$ |
| Two nonzero types with one repeated | 18 | 6 | $(s-\sin(\sqrt5\theta)/\sqrt5)/3$ |
| Three distinct nonzero symbols | 6 | 2 | $(2s-\sin(2\theta))/3$ |

**Derivation.** Put $F_d=3\widehat A_{q_d}$ on the polar coordinates and $v=(1,1,1)^T/\sqrt3$. Diagonalize the three cube bit flips. The opposite-corner resolvent in scaled time is

$$D_q(z)=\frac18\sum_{\epsilon_d=\pm1}
\left(\prod_d\epsilon_d\right)
v^T\left(zI-\sum_d\epsilon_d F_d\right)^{-1}v.$$

Each pole $\lambda$ with residue $r$ contributes $-r\sin(\lambda\theta)$ to the observed quadrature. For example, for the repeated mixed digit class the resolvent is
$\frac13[(z^2-5)^{-1}-(z^2-1)^{-1}]$. This gives the $\sqrt5$ response above. The [exact certificate](cube_certificate.txt) checks the rational functions for all seven patterns up to axis and digit permutations. Three patterns reduce to the same single-symbol response.

The scalar port component cannot reach $111$ when any frequency digit is nonzero because that direction has zero scalar coupling. The physical port has scalar power $1/4$ and polar power $3/4$. Hence the transfer from raw addresses to raw addresses is

$$Y(t)=U^T\operatorname{diag}(g_q(t))U,\qquad
g_q(t)=\tfrac34 f_q(t/3)+\tfrac14\mathbf1[q=0]\sin^3 t.$$

This is a continuous, autonomous realization of a family of linear Walsh filters. Thresholding to Boolean signs or retaining only intensities destroys information used by the inverse.

### The four-port return

On a uniform address input the scalar rotates at unit coupling and the triplet at one third. At $t_*=3\pi/2$ both reach the opposite corner with opposite phases. With $P=J_4/4$, $Q=I-P$ and the [earlier resonance return](OSCILLATOR_SWEEPS.md) $R=P-Q$,

$$\langle111|e^{-it_*\mathcal H}|000\rangle_{q=0}
=i(-P+Q)=-iR.$$

This recovers the full four-port return on the uniform bin. Its diagonal amplitude after removing $i$ is $1/2$, with single-port squared magnitude $1/4$. The earlier static $1/16$ and this dynamical probability have different definitions.

At the same time **every** $g_q$ is positive. For the repeated class, $1-\sin(\sqrt5\pi/2)/\sqrt5>0$. For the mixed class with a zero, the cosine is strictly below one. The two formerly missing modes at trigram 100, phases 1 and 2, both have amplitude 0.290515. Across the 64 bins the range is 0.290515 to 0.500000 and the condition number is 1.72108. A full one-time read requires 64 separate amplitude samples at the receiver. This circuit preserves the raw address distinctions before pooling.

## 4 · Seven pooled receivers suffice for the invariant inventory

Use the [existing finite-field table](../graded-inventory/coordinates.csv). Each of the 21 nonconstant frequency orbits contains three Walsh labels. The two-bit convention uses the symplectic swap from the earlier probe. On the **address side** choose the seven rows at fixed table phase $j$. Each receiver averages the three addresses listed by one row. For phase 1 the decimal triples are

~~~text
26 47 53     23 41 62     06 11 13     29 38 59
19 33 50     24 44 52     27 45 54
~~~

These are seven fixed linear channels with 21 address taps. The total requires its own measurement or a known input count. In the simulation the total comes from the mean of the full output at $t_*$, divided by $g_0(t_*)$. This is an extra global measurement. The phase label denotes the inventory table column, distinct from the temporal oscillator phase.

Let $L$ sum the three frequencies in each orbit. For raw input $b$, the mean is $m=\sum b/64$ and the 21 orbit means are $c=LH_{64}b/192$. For one representative address $r_i$ in each of the selected seven triples set $B_{i\ell}=\sum_{q\in O_\ell}(-1)^{r_i\cdot q}$. The transfer is constant within each frequency orbit. Averaging the three receiver entries therefore yields

$$y_i(t)-g_0(t)m=\sum_{\ell=1}^{21} B_{i\ell}\,g_\ell(t)c_\ell.$$

The output reconstructs $m\mathbf1+H_{64}L^Tc$, the common rotation average of the raw input. Differences inside a rotation orbit vanish in this reduced output. This is the intended distinction between the 64-channel and seven-group experiments.

**A lower bound.** The seven single-symbol contrast orbits have identical time dependence. Any fixed bank of fewer than seven scalar linear combinations of this one-port output loses a direction among them, even with continuous time sampling. With seven such channels, at least three samples are needed to distinguish 21 arbitrary real contrasts when the total is known. Other ports, other drives, nonlinear sensors and prior constraints fall outside this bound.

### Two certificates

**Exact initial derivatives.** Remove the total and take derivatives in $\theta$ of orders 3, 5 and 7. For the four nonconstant classes in the table, three times the polar derivatives are

$$D=\begin{pmatrix}
12&6&4&6\\
-120&-40&-24&-30\\
1092&238&124&126
\end{pmatrix}.$$

Multiply column $\ell$ of $B$ by the corresponding class entry in each row of $D$, then stack the three blocks. This integer matrix is four times the physical derivative matrix. The two phase choices give opposite determinants,

$$\det M_{1,2}=\pm 2^{95}3^{11}5^2\,7.$$

Phase zero has rank 14. Its per-class spatial ranks are $7,3,3,1$, proving that no additional times can recover the seven missing contrasts with that particular receiver bank.

**Finite times.** The derivative calculation gives observability. A separate [rational certificate](cube_timing.py) proves full rank at three concrete times

$$t=(3,7,11)\frac{\pi}{2}.$$

These samples begin at the first uniform return and share the same scalar phase, spaced by $2\pi$. This choice was explored against other schedules. It is a sufficient protocol, with no claim of optimality or automatic sampling. The code encloses $\pi$ using Machin's identity, bounds the degree-96 Taylor remainders and rounds the class gains to 12 decimals. Each matrix entry then has error below $3\cdot10^{-12}$. For the rounded matrix $A$ the exact rational inverse satisfies $\|A^{-1}\|_\infty\|\Delta A\|_\infty<10^{-8}$, so the true matrix is invertible. [Certificate output](cube_timing_results.txt)

| Phase and times in units of $\pi/2$ | Contrast rank | Condition number |
|---|---:|---:|
| 1 or 2 at 3, 7, 11 | 21 | 32.15 |
| 1 or 2 at 1, 3, 5 | 21 | 2,551.80 |
| 1 or 2 at 3, 9, 15 | 19 | singular |
| 0 at any times | at most 14 | singular for 21 contrasts |

At 3, 9 and 15 the single-symbol and all-distinct classes have identical sampled responses. Their nine coefficients compete for seven spatial channels. The sample times matter even with the same three Hadamard sweeps. The condition numbers describe contrast recovery after subtracting the mean. Noise in the separate mean channel requires additional accounting.

## 5 · Numerical checks, controls and interpretation

The [direct solver](cube_results.txt) propagates all 64 raw basis inputs on the 2,048-coordinate graph. Maximum discrepancy from the analytic spectral transfer was $7.8\times10^{-16}$. The [reduced experiment](cube_receiver_results.txt) takes three snapshots of each unreset trajectory. The worst error reconstructing the rotation projector was below $1.5\times10^{-13}$ on basis inputs and $2.5\times10^{-12}$ on 65 occupancy examples. The reconstructed grade dimensions are $1,4,16$, retaining access to the earlier trace $1+4s+16$. This supplies no law for choosing $s$.

| Control | One-time raw rank at the first uniform return |
|---|---:|
| Matched pole and shift, same physical input and output port | 64 for any of the four ports |
| Replace each pole by the same four-pole average | 1 |
| Excite and receive only the common port component | 1 |
| Sum every output address into one scalar | 1 |

Removing the correspondence between shifts and poles makes each digit shift average project onto its uniform component. Only the total can traverse all three directions. This is an exact reason the rule matters. The [stress sweep](cube_stress.csv) also varies timing, edge strengths and pole registration with the nominal full-output decoder held fixed. A 1% timing change gives a worst-case relative reconstruction error of 1.56% in that experiment. The finite-rank results do not imply immunity to measurement noise.

**What remains open.** The graph construction uses internal ports and address shifts on every cube vertex. The existing oscillator establishes the graph spectrum and the neighbor operator. It does not supply this larger state space, the matched pole shifts or the phase-sensitive sampling hardware. A useful next test is to derive those shifts from the native chamber interactions or show what observability the smaller graph can support. The present calculation tests transmission of a specified inventory. It makes no identification of those inputs with nuclear contents and gives no independent prediction for $m_e$, $G$ or MeV.

[All bins](cube_bins.csv) · [Inventory results](cube_inventory.csv) · [Timing controls](cube_stress.csv) · [Measurement code](cube_receivers.py)

## Reproduce

Python with NumPy, SciPy, SymPy and Matplotlib. The bundle includes the graded coordinates and cell matrix used by the existing modules.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B cube_read.py
python3 -B cube_proof.py
python3 -B cube_timing.py
python3 -B cube_receivers.py
python3 -B plot_cube_read.py
python3 -B -m unittest -v test_cube_read
~~~
