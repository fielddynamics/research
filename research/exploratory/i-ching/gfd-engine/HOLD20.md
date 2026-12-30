# What stays in the receiver?

**A cell can retain a readable distinction after the surrounding field is removed.** Two adjacent senders each contributed one bit. A fixed local measurement of their agreement worked through 32 time units after clearing on both 41 and 83 cells, with synchronized launches. The receiver lost most of its power on the larger graph. Deliberately changing the launch phase could spoil the measurement.

**The exterior clocks disagree.** Two messages stored equal power and energy yet produced different clock shifts at a fixed neighbor. Two probes there shifted in opposite directions. These timings do not establish a common gravitational time rate.

Open **GFD-Retention.html** for the interactive analysis. Begin with the one-sender experiment and compare the three continuations at elapsed time 4. Switch to two senders. In section 02 set their relative phase to 90 degrees. In section 05 compare the green rows. The full lab adds eight cases under **Experiments → Record retention**.

## 1. What counts as a record?

[Study 19](RECORDS19.md) showed that two paths can deliver a message to cell 21 on a diamond lattice. The [snapshot proposal](https://github.com/fielddynamics/research/blob/main/FIELD_CLOSURE_AND_SNAPSHOT_ACCOUNTING.md) raises a further question. Can this cell carry the information forward by itself? We distinguish three experiments.

* **Readability** asks whether distinct messages produce distinct local observations at the same time.
* **Retention** asks whether they remain distinguishable after the rest of the field has been cleared. We also compare readings at different, unknown times.
* **A fixed read** asks whether the receiver can answer a particular question without a library of time-dependent states.

The native Hamiltonian has no registration gate. We take time 8 as the capture point because it is the end of the previous study's observation window. At that time the exterior still drives the receiver. The mean norm of the external forcing on the 83-cell receiver is 0.06534 for one sender and 0.39610 for two. The test intervenes explicitly to separate ongoing input from local retention.

## 2. Two preparations and three continuations

Each chamber has 16 subchannels on four faces. Both chambers plus four Field Origin components give 132 complex coordinates per cell. The [I Ching and Yang Hui mapping](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis) pairs trigram bits into three digits $c,u,k$. With $f=c\oplus u\oplus k$, the alternating orientation $\chi=\varepsilon_{cukf}$ selects the 24 distinct triples of multiplicity 105. Opposite contacts and four-child cancellations survive a sign choice depending only on $c$.

The runs use unit hopping, unit contact strength, zero depth penalty and the existing resolved interfaces. Each begins with total power 6. Units are dimensionless.

| Source | Preparation in chamber B | Messages | Total launch energy |
|---|---|---:|---:|
| Cell 0, three bonds away | The previous three-bit launch at amplitude $1/2$ | 8 | 21.27106 |
| Cells 6 and 9, one bond away | Two independently selected bits at amplitude $1/\sqrt8$ on each sender | 4 | 19.94028 |

The rightmost bit changes the sign of the $c=0$ group at site 6. The leftmost bit changes the $c=1$ group at site 9. The senders share a phase unless indicated otherwise. Power, contact occupancy and energy are matched across messages **within** each preparation. Distance, per-contact loading and energy differ between preparations. No comparison between these two sets isolates a cost per bit.

At capture write the state as $x+y$, where $x$ is the 132-component receiver field embedded in the full lattice and $y$ is the rest. Evolve each of $x+y$, $x$ alone and $y$ alone with unchanged couplings. Clearing all other cells once leaves the receiver free to emit and reabsorb waves. Clearing the receiver leaves the surrounding field free to refill it. These are counterfactual initial conditions. No energy is continually removed in these three runs.

## 3. Does the original three-bit result survive?

For a local read $L$, use all 128 tile amplitudes, the 32 normalized parent sums, or the eight face sums. Each coarse step sums four entries and divides by two. With $q_a=Lz_a/\sqrt6$, define the separation

$$
D(t)=\min_{a<b}\min_\phi\|q_a(t)-e^{i\phi}q_b(t)\|.
$$

The bound for a guaranteed read with absolute error $\epsilon$ is $D>2\epsilon$, since two balls of radius $\epsilon$ otherwise intersect after phase alignment. The default $\epsilon=0.005$ measures 0.5% of the original field norm, regardless of how little reaches the receiver. Changing that assumption changes the recovery interval.

| Three-bit run | Child separation at capture | First miss after clearing exterior | First success after clearing receiver |
|---|---:|---:|---:|
| 41 cells | 0.01451 | 5.50 | 1.60 |
| 83 cells | 0.01325 | 3.00 | 1.65 |

These are elapsed times on a grid spaced by 0.05. At elapsed time 8 on the larger lattice the complete field gives a separation of 0.03922, the receiver alone 0.00643, and the exterior alone 0.03855. The original signal remains available in the surroundings. A successful late read in the connected system is insufficient evidence for autonomous storage.

## 4. Two independent inputs leave a longer trace

For two synchronized senders the local child and parent reads both remain distinguishable at every tested time over the first eight units after removal of the exterior. The coarsest face read loses information. The next table compares **different possible read times** for each candidate message. It minimizes over both times on the sampling grid as well as over phase and messages.

| Lattice and elapsed window | Child minimum | Parent minimum | Face minimum |
|---|---:|---:|---:|
| 41 cells, 0–8 | 0.16888 | 0.04347 | 0.00130 |
| 83 cells, 0–8 | 0.12819 | 0.01778 | 0.000012 |
| 41 cells, 0–32 | 0.11153 | 0.01267 | 0.000048 |
| 83 cells, 0–32 | 0.08120 | 0.00867 | 0.000012 |

On 83 cells, mean receiver power drops from 0.74462 to 0.07285 over 32 elapsed units. On 41 cells it drops from 0.92873 to 0.19555. These differences show sensitivity to the boundary. Outgoing fields can return. No irreversible settling or permanent retention is established.

The time-unknown comparison uses the entire bank of simulated trajectories. A nearest-template decoder trained only on the four capture states already loses its 0.5% worst-case margin at elapsed time 0.50 on 83 cells and makes a clean-input error by 0.60. The field carries information while its representation changes.

### Between samples

Power conservation gives a useful interpolation bound for the receiver-only run. For total power $P<2$ after removal, every contact radius obeys $r\le r_*=\sqrt{P/2}<1$. With the Hermitian linear operator $H$, the normalized read speed is bounded by

$$
V=\left(\sqrt{\|H^2\|_\infty}+\frac{r_*}{1-r_*}\right)\sqrt{P/6}.
$$

Here $\|\cdot\|_\infty$ is the maximum absolute row sum. Every read used here has operator norm at most one. Each of two arbitrary times lies within half a sampling step of a grid point. Thus the off-grid distance is at least the grid minimum minus $V\Delta t$. This inequality is analytic. Its numerical use depends on the accuracy of the computed samples.

With $\Delta t=0.01$ through elapsed time 8, the conservative lower estimates are **0.09157** on 41 cells and **0.06583** on 83. Both exceed the default threshold 0.010. Tighter integration changed the sampled coordinates by less than $1.3\times10^{-8}$. This comparison is a numerical check, without a formally certified integration error bound.

## 5. An agreement bit from a local symmetry

Reflect the tetrahedral labels by swapping 0 and 1, permuting all tile digits together. This operation $S$ interchanges sites 6 and 9 and fixes site 21. The alternating Pascal sign changes under the odd permutation. With the same incoming phase, symmetry of the equations gives

$$
Sx_{ab}(t)=-x_{ba}(t)
$$

at cell 21, including after the exterior is cleared. On the Origin one transforms the three polar components and keeps the scalar. The measurement uses just the 128 tiles. Read the amplitude of the reflection-even part

$$
A_+(x)=\left\|\frac{I+S}{2}\,x_{\mathrm{tiles}}\right\|/\sqrt6 .
$$

Equal bits force $A_+=0$ exactly, throughout regular evolution. The size of the unequal response needs testing. In the 83-cell run both unequal inputs give 0.13037 at capture. Their minimum over the next 32 sampled units is 0.06539. On 41 cells it is 0.08508. Calling amplitudes above 0.05 “different” reads the parity of the two bits without knowing the time. This threshold was selected from the in-phase data. It recovers one relation between the bits. Identifying each bit separately requires additional information.

On the finer grid through elapsed time 8 the single-read interpolation penalty $V\Delta t/2$ gives lower estimates of 0.08371 and 0.06348 respectively for the 41- and 83-cell unequal responses. There is margin for the default 0.005 norm error.

| Relative phase, 83 cells | 00 | 01 | 10 | 11 |
|---|---:|---:|---:|---:|
| 0° | 0 | 0.13037 | 0.13037 | 0 |
| 15° | 0.03283 | 0.12869 | 0.13446 | 0.02946 |
| 45° | 0.09471 | 0.13322 | 0.14769 | 0.08625 |
| 90° | 0.16894 | 0.15435 | 0.17111 | 0.15910 |
| 180° | 0.23330 | 0.19081 | 0.19081 | 0.22550 |

A common launch phase is essential to the proof. At 90° the four capture values overlap in ordering. A fixed scalar threshold cannot separate equality from inequality there.

### How much of this requires the nonlinear law?

With the contact strength set to zero, the equal-bit response still vanishes and the unequal capture response is 0.14245. Symmetry and linear superposition already suffice for this particular read. To isolate interaction, compare the four coherent receiver trajectories in a common phase convention using

$$
M(t)=\|x_{00}-x_{01}-x_{10}+x_{11}\|/(4\sqrt6).
$$

Any sum of independent single-input responses cancels. The largest measured value during the write is 0.013934 with the native force and about $5\times10^{-16}$ in the linear control. This is a four-run diagnostic of a joint nonlinear response. A local observer has no access to the other three counterfactual launches.

### Is the contact force needed to retain the agreement bit?

A second control keeps the **same nonlinear capture** and switches off the contact force only after removing the exterior. The linear evolution is computed independently by sparse matrix exponentiation on 83 cells.

| Release law | Largest equal-bit amplitude | Smallest unequal-bit amplitude | Child separation, unknown sample time | Mean final receiver power |
|---|---:|---:|---:|---:|
| Native | Below 0.000001 | 0.06539 | 0.08120 | 0.07285 |
| Linear | Below 0.000001 | 0.06273 | 0.08282 | 0.08395 |

Both pass the 0.05 agreement threshold at every sample through elapsed time 32. The contact force is unnecessary for this finite retention result under the tested preparation. Changing the Hamiltonian changes the conserved energy, so this is a mechanism check at fixed initial field and power.

## 6. Recursive accounting and energy

For contact radius $r_p^2=(|z_i|^2+|z_j|^2)/2$, write $F(r)=-\ln(1-r)-r-r^2/2$. The conserved total energy is $z^\dagger H z+4\sum_p F(r_p)$. Since all contacts are internal to one cell, removing the exterior changes the energy exactly as follows.

$$
E(x+y)=E(x)+E(y)+2\operatorname{Re}(x^\dagger H y).
$$

Here $E(x)$ means the energy left when only the receiver is kept. The local energy before clearing, with shared bonds split equally, is $E(x)+\operatorname{Re}(x^\dagger H y)$. The inward power flux is $2\operatorname{Im}(x^\dagger H y)$. A numerical derivative of receiver power checks the flux sign and magnitude. Energy removed by an external operation depends on the bonds. It is not an intrinsic price of registering a bit.

Take the four receiver states from the 83-cell two-sender run. Invert their geometry to center the odd receiver in a fresh even lattice, swapping chambers and reversing the polar Origin. Evolve for two units and clear every site except the center. Repeat eight times. No amplitude renormalization occurs.

| Round | Mean power | Mean internal energy | Contact contribution | Child separation |
|---:|---:|---:|---:|---:|
| 0 | 0.744622 | 1.476213 | 0.054522 | 0.200740 |
| 1 | 0.574174 | 1.139595 | 0.038323 | 0.181496 |
| 2 | 0.464517 | 0.981776 | 0.025156 | 0.167540 |
| 4 | 0.322167 | 0.768466 | 0.013624 | 0.145588 |
| 8 | 0.154574 | 0.411992 | 0.003093 | 0.112428 |

The 17-cell run retains 20.76% of its initial mean power after eight interventions. The 41-cell control gives final power 0.154574 to six decimals. With the linear law on 17 cells, final power is 0.151056. Repeated removal of outgoing waves suffices to cause loss even in the linear system. No result here implies a thermodynamic dissipation law.

### Can the record remain confined to one cell?

Let $H_0$ be the isolated linear cell matrix and $K$ its map to the four attached neighbors. A solution supported entirely in that cell at all times must satisfy $Ke^{-itH_0}x=0$. Differentiating gives $KH_0^j x=0$. For the resolved interface the stack for $j=0,1,2,3$ has rank 132. The audit clears denominators with 18, selects 132 rows and checks their determinant by exact integer arithmetic. Therefore no nonzero **linear** solution can remain confined to one fully connected cell for all time. This result allows returns, extended modes and nonlinear localized states. It is consistent with the [previous trapping and vortex experiments](PERSISTENT.md).

## 7. Exterior clocks and the gravity hypothesis

Take the receiver-only branch of the 83-cell run. Site 6 starts empty. Probe first at elapsed time zero, and in a separate run wait eight units before injection. Use the signed clock and two versions with one ordered contact reversed. Each clock uses a weak B perturbation, its matched A read and the first peak of power averaged over probe phase. Averaging the probe phase leaves the senders' relative phase fixed. Each probe has its own vacuum calibration as in [Study 19](RECORDS19.md).

| Bits | Stored power | Stored energy | Signed | Flip (0,1) | Flip (1,0) |
|---|---:|---:|---:|---:|---:|
| 00 | 1.01300 | 2.00466 | 104.77 | −706.31 | 1069.38 |
| 01 | 0.70898 | 1.38336 | 82.30 | −625.32 | 953.12 |
| 10 | 0.70898 | 1.38336 | 68.81 | −480.56 | 734.89 |
| 11 | 0.54753 | 1.13347 | 52.24 | −432.91 | 649.71 |

The last three columns are immediate rate deficits $10^6(1-T_{\mathrm{vac}}/T_{\mathrm{loaded}})$ in parts per million. Positive means slower. For 01 at the later probe launch the three values are −45.37, −339.65 and 793.25. The signed response has changed sign. The two reversed probes retain opposite signs at both delays for every message.

The symmetry interchanging 01 and 10 preserves stored energy, power and contact energy. It also exchanges the two neighbors. Holding the observer fixed at site 6 therefore measures orientation relative to the record. The same stored scalar energy does not select the same local response. A static common rate multiplier cannot explain these results by itself. A smaller shared effect remains possible. We have neither an independently measured lapse nor evidence of universal free fall or a gravitational constant from this test.

## 8. What was established and what remains open

The strongest positive result is a time-independent local **test of agreement** carried by a changing field. Equal bits cancel by symmetry. For the synchronized runs the unequal component remains detectable for the entire finite follow-up. The receiver can also distinguish the four messages with a larger calibrated read. The nearby clocks remain sensitive to internal orientation.

The [causal workload hypothesis](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md) still needs a mechanism that prepares the relative phase, selects a registration event and leaves a durable record without externally clearing the lattice. A decisive extension would let this receiver propagate the agreement bit to a second receiver with no access to the original two messages. A control would scramble the relative phase while matching incident power. That would test whether the record functions as a new source in a hierarchy.

## Reproduction

Open the HTML files offline. For the source package, use the dependencies in README.md and run the following in its root.

    python -B bundle.py
    OPENBLAS_NUM_THREADS=1 python -B hold20_data.py
    OPENBLAS_NUM_THREADS=1 python -B linear20.py
    node hold20_test.js --full
    node experiments.js retention 0 --csv
    python -B hold20_browser_test.py

The Python command regenerates the trajectories in a temporary directory, performs the conservation and symmetry audits and compares against the saved data. Use GFD_WORKERS=1 to limit parallel memory consumption. The full JavaScript test replays a two-sender write and release with the independent 83-cell solver, compares complex capture coordinates and checks the tangent clock peaks near the predicted times by centered differences of finite nonlinear trajectories. The field lab's first retention case evolves a recentered capture live. The standalone viewer uses saved trajectories. The release contains all eight CSV exports and test logs.
