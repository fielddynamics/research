# Can a field finish a record and slow an outside clock?

**Two paths can carry complementary parts of a record.** At a single receiving cell, three bonds from the source, the intact loop made all eight messages recoverable at a 0.5% error bound. Cutting either incoming link prevented that result within the observation window. The clocks gave a different answer. Two probes at the same external site exchanged their order of arrival compared with vacuum. A common change of the time coordinate cannot produce that reversal by itself.

This study follows [the closure clocks](CLOCKS18.md) and [the child memory calculation](MEMORY.md). It tests one explicit definition of a recoverable message. The model has no built-in registration flag, pending-record counter, or gravitational clock multiplier. A threshold crossing here means that an observer with a known set of templates can identify the launch.

**Try the experiment.** Open GFD-Records.html with the defaults. At time 0.275, a receiver facing port 0 can confuse 000 with 001. The other can confuse 000 with 010. Their two sets of possibilities intersect only at 000. In section 05 change the error bound to test a single physical receiver. Open Hadamard-Field-Lab.html and choose Experiments → Record transfer for the live one-bit run and seven recorded scans.

## 1. Three independent bits with matched physical budgets

The [I Ching and Yang Hui construction](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis) pairs corresponding trigram bits into digits $c,u,k$ and assigns face $f=c\oplus u\oplus k$. This labels 16 subchannels on each of four faces. Reflected binomial parity selects the 24 triples with distinct digits. Their multinomial weight is $7!/(4!2!1!)=105$. The sign convention is $\chi=\varepsilon_{cukf}$. Two chambers and the four Origin components give 132 complex amplitudes per cell. This is a mathematical use of the register.

Encode a three-bit message $m$ in the source B chamber only. For $c=0,1,2$ let $s_c=(-1)^{m_c}$, with $m_0$ the rightmost bit. Fix $s_3=1$ to remove a common sign. Launch

$$
z_{B,fcu}(0)=\tfrac12\,s_c\chi_{cukf}.
$$

This choice follows from two cancellation rules for binary sign multipliers on the 24 words. Keeping each opposite pair opposite requires equal multipliers when $f$ and $k$ swap. Keeping each four-child parent sum zero requires equality when $u$ and $k$ swap. Those swaps generate all permutations of the remaining three labels at fixed $c$. Thus the multiplier must depend only on $c$. Four signs modulo their common sign leave exactly three bits in this class. Other encodings may have different capacities.

Every message has the same initial tile powers, contact radii 0.5, signed support, total power 6, linear energy 18 and total energy $18+48F(0.5)$, where $F(r)=-\log(1-r)-r-r^2/2$. Each occupies the same twelve contacts. The empty surroundings and unit resolved links are identical. Contact strength is one and depth penalty zero unless stated otherwise. The engine evolves the full nonlinear field freely.

## 2. What the observer gets

The idea of a retrieved record comes from [snapshot accounting](https://github.com/fielddynamics/research/blob/main/FIELD_CLOSURE_AND_SNAPSHOT_ACCOUNTING.md). We read the complex child tiles of both chambers or their normalized sums. A parent is the sum of four children divided by two. A face is the sum of four parents divided by two. The eight central reads are the parents with $f=c$ in both chambers. All read vectors are divided by the initial field norm $\sqrt6$. Origin amplitudes evolve freely and are excluded from these tile reads.

For two allowed launches $a,b$ a receiver with unknown common phase has separation

$$
d_j(a,b;t)=\min_{\phi}\|y_{j,a}(t)-e^{i\phi}y_{j,b}(t)\|
=\sqrt{\|y_{j,a}\|^2+\|y_{j,b}\|^2-2|y_{j,a}^\dagger y_{j,b}|}.
$$

Give every receiver and every snapshot its own absolute error bound $\epsilon$ in those units. No probability distribution is needed. For a set of receivers and observation times $J$, define

$$
D=\min_{a<b}\ \max_{j\in J}d_j(a,b).
$$

Every message is recoverable under the error model exactly when $D>2\epsilon$. A separated pair cannot explain the same noisy read. If a pair fails at every receiver, the midpoint after phase alignment is compatible with both for each read. Taking the maximum before the minimum is essential. Different receivers can resolve different pairs.

The primary experiment sets $\epsilon=0.01$ and samples every 0.025 through time 3. Times below are the first successful **samples**. A three-snapshot option uses the current time and the preceding times 0.15 and 0.30 earlier. The first available triple is at 0.30. The [older density-register theorem](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/DENSITY_REGISTER_AND_THREE_SNAPSHOT_THEOREM.md) concerns a different state and measurement problem.

## 3. An exact reason for a silent center

For every fixed face label $f$, at least two of the other three labels carry the same sign. Swapping those two labels fixes the face and sends the signed launch to its negative. The spherical graph of complete bond shells, its contact matching and its Hamiltonian respect this relabeling, with the corresponding spatial transformation of the polar Origin. Global sign reversal is a symmetry of the evolution. By uniqueness, at every regular time the relabeled state is the negative of the state. A source-face sum or the source central parent fixed by that swap must therefore vanish.

The audit checks all 24 permutations on the 17-cell Hamiltonian after clearing denominators and verifies a suitable swap for all 32 message and face combinations. No number of these central snapshots recovers a message from this family. The full 32 parent amplitudes of the two chambers retain more information.

## 4. The first surviving signal

Let $L$ read source parents, or the parents at one immediate neighbor. At launch $Lz=LH z=0$. For the occupied-tile projection $\Pi$ we have $\Pi H z=3z$. The initial velocity is imaginary and the occupied radii have zero initial derivative. The contact force has zero derivative on empty contacts. Consequently, at unit contact strength the extra terms in $\ddot z(0)$ are multiples of $Hz$ or $z$ that vanish under $L$. This gives

$$
y_L(t)=-\frac{t^2}{2\sqrt6}L H^2 z(0)+O(t^3).
$$

The small-time coefficient can be checked with integers using $18H$ and $2z(0)$. For the source parents the smallest squared separation of the normalized second derivatives is 20. For each near port it is zero for four pairs. At port 0 these are the pairs differing only in bit 0. At port 1 they differ only in bit 1. The other pairs have squared separation $121/243$. The two zero sets are disjoint. Hence

$$
D_{\mathrm{source}}(t)=\sqrt5\,t^2+O(t^3),\qquad
D_{\mathrm{pooled}}(t)=\frac{11}{18\sqrt3}t^2+O(t^3).
$$

This predicts an early detection time proportional to $\sqrt{\epsilon}$ as the tolerance tends to zero in continuous time. It also explains why a second receiver helps before either neighbor can resolve every pair individually.

| Read of the three-bit message | First success, 1% | First success, 0.5% |
|---|---:|---:|
| Source children | 0 | 0 |
| Source parents | 0.100 | 0.075 |
| Source face sums or central parents | Never by symmetry | Never by symmetry |
| One neighboring parent array | None through 3 | 1.875 |
| Two parent arrays combined offline | 0.275 | 0.200 |
| One neighboring child array | 1.575 | 1.375 |
| Two hops, child array at site 5 | None through 3 | None through 3 |

At 1%, the same source, pooled and near-child event times recur on 41 cells. Switching off contact forces makes the single neighboring parent read succeed at 2.900 on 17 cells. The leading coefficient alone does not fix the late-time response.

## 5. When the paths meet in one physical cell

The earlier two-port comparison assumes access to both readings. For a separate test we use a diamond-lattice loop. From the source, the shortest paths to cell 21 are $0\to1\to6\to21$ and $0\to2\to9\to21$. The receiver at $(3,-1,1)$ reads only its own tiles. The native field combines the amplitudes. No observer at that cell gets either earlier neighbor record as extra input.

Remove either last bond in both directions for diagnostic controls. On the 83-cell graph additional longer paths exist. Cutting a bond also changes the local Hamiltonian, so the test establishes sensitivity to connectivity, without assigning the entire difference to constructive interference. The sampling grid here is 0.05 through time 8.

| Cells | Last links | Maximum weakest child separation | First child read at 0.5% |
|---|---|---:|---:|
| 41 | Both | 0.014509 | 6.20 |
| 41 | Cut 6–21 | 0.007519 | None |
| 41 | Cut 9–21 | 0.007519 | None |
| 83 | Both | 0.013254 | 6.40 |
| 83 | Cut 6–21 | 0.007938 | None |
| 83 | Cut 9–21 | 0.007938 | None |

No variant reaches the 1% threshold of 0.020 in this window. At 0.1% one remaining route can suffice. Even the intact loop's parent read misses 0.5%. The result concerns a particular read, precision, graph and time window. Boundary changes move the time by 0.20. They preserve the distinction between the intact and cut cases at 0.5% in the tested graphs.

## 6. Does workload set the time?

Take nested sets of 2, 4 and 8 allowed messages with the unused high bits set to zero. On port 1 alone the first bit is recoverable at 0.275. The two larger sets miss the threshold through time 3. On the two ports together, all three alphabet sizes pass at the same 0.275 sample.

There is a useful control for the interpretation. Keep message 000 fixed and change the candidate list. The same trajectory may be identifiable for one list and ambiguous for another. The native field has no access to the list. Even among two-message sets containing 000, selecting the second message changes the first near-child read between 0.225 and 1.575.

One can also hold the entire launch distribution fixed. Draw three independent uniform bits and tell the receiver the high $3-b$ bits in advance. The remaining uncertainty is $b$ bits. Every value of $b$ uses exactly the same eight launches with the same probabilities. Any observable of unassisted field evolution must have the same distribution. This rules out receiver uncertainty alone as a physical source in these equations. It leaves open a different question about the cost of physically storing or reconciling simultaneous records.

| Bits unknown, unused bits fixed to zero | Mean signed deficit at port 0 (ppm) | Mean signed deficit at port 1 (ppm) |
|---|---:|---:|
| 1 | 795.72 | 555.98 |
| 2 | 552.97 | 552.97 |
| 3 | 431.59 | 431.59 |

The means here use different source ensembles. Treating this trend as an intrinsic relation between information and time would confound the number of messages with which signs were changed.

## 7. A stronger clock test from event order

The background is the evolving message itself. In a separate run for each probe, add an infinitesimal signed B perturbation on a neighboring cell and read the matched signed projection in A. For each contact vector $z$ and perturbation $w$, the native contact term $N(z)=rz/(1-r)$, $r=\|z\|/\sqrt2$, contributes

$$
DN_z[w]=\frac{r}{1-r}w+\frac{z\,\operatorname{Re}(z^\dagger w)}{2r(1-r)^2}.
$$

At zero use the continuous zero derivative. Propagate real and imaginary launches in the tangent equation alongside the background. Their mean projected power is exactly the average over all launch phases. Locate its first maximum from the flux reversal and compare against each probe's own vacuum time. The deficit is $10^6(1-T_{\mathrm{vac}}/T_{\mathrm{loaded}})$. Positive means slower.

| Probe near port 0, message 000 | Vacuum peak | Loaded peak | Deficit (ppm) |
|---|---:|---:|---:|
| Signed | 0.756350535 | 0.7569564 | 800.40 |
| Reverse contact (0,1) | 0.755411499 | 0.757231775 | 2403.86 |
| Reverse contact (1,0) | 0.755411513 | 0.755188736 | −295.00 |

The two reversed probes are particularly informative. An independent sparse exponential puts the first vacuum peak of (0,1) about $1.3692\times10^{-8}$ **before** (1,0). With the message present, (0,1) peaks **after** (1,0) for every one of the eight messages. The difference ranges from 0.001239 to 0.002044. The 41-cell check also preserves the opposite signs for messages 000 and 011. The strict order comparison uses the 17-cell vacuum calibration.

A common strictly increasing change of time applied to otherwise unchanged responses preserves event order, even if its rate varies. It cannot account for the complete observed shifts. The peaks measure one component of a transient pulse. Neither a partial peak nor recovery at a selected noise threshold defines proper time. A smaller shared contribution could coexist with ordinary interactions. No gravitational constant or physical unit conversion follows from this experiment.

## 8. What the engine still needs to demonstrate

The [workload hypothesis](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md) needs a physical act of reconciliation. The next discriminating experiment would store independently prepared records in distinct cells, couple them through the loop and test whether a receiver creates a persistent, locally readable record after the inputs leave. Compare probes at the same site before and after that record forms. A retained state with a measurable energy cost would provide a candidate physical workload. Present measurements identify transient signals using precomputed templates.

## Reproduce and audit

The release includes eight CSV exports from the main lab. The standalone viewer computes separations from stored pairwise distances and exposes the separate junction scan. The main lab's first record test evolves the native 17-cell system live. Run from the source folder with the dependencies in README.md.

    export OPENBLAS_NUM_THREADS=1
    python -B bundle.py
    python -B records19.py
    python -B audit19.py
    python -B junction19.py join
    python -B junction19.py depth
    node records19_test.js
    node experiments.js records 2 --csv
    python -B records19_browser_test.py

The Python audit verifies contact and Hamiltonian symmetries, the leading integer coefficients, explicit noisy decoding, boundary changes, a linear control and independent vacuum event order. The JavaScript engine compares 30,492 distances to the Python data with maximum absolute error below $6\times10^{-10}$. For two messages and five probes, centered differences of opposite finite launches in both quadratures check the tangent calculation. The local peak time discrepancies are below $2\times10^{-8}$. Those checks use a narrow window around the predicted time. The Python search separately brackets the first reversal. Junction results use the spatial Python solver and are checked by varying the graph, integration tolerance and bond connectivity.
