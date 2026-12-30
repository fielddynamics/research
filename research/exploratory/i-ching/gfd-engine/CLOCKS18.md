# Does field closure slow time?

**In this model the time required to transfer one particular pattern can grow without bound. A second clock inside the same cell continues normally.** Near a steady localized source, some probes speed up and others slow down even after averaging over phase. The measured delays alone cannot define one local time rate. The tests below also find no universal gravitational acceleration or Newtonian long-range clock response on the backgrounds tested.

Open **GFD-Clocks.html** and compare R = 0.92566 with 0.92568. Watch the mint curve through the first orange peak. Then select **Both at ½ speed**. That control imposes a uniform slowdown and doubles both times. The ratio of the two times stays fixed in the control.

## The question and the model

The proposed sequence is a read of a field, internal evolution until a record is ready, and a single registration visible at the next level. A record may appear in one discrete update after a long wait. This does not imply instantaneous propagation between cells. We ask which part of that sequence follows from the existing equations. We introduce no gravity term, waiting rule or information-dependent multiplier in the native runs.

The [snapshot accounting proposal](https://github.com/fielddynamics/research/blob/main/FIELD_CLOSURE_AND_SNAPSHOT_ACCOUNTING.md) motivates the event definition. The [TIME-face timing analysis](https://github.com/fielddynamics/research/blob/main/docs/06-engine-synthesis/08-time-face-completion-clock-and-causal-propagation.md) gives an ordering constraint on completed faces. The [causal workload studies](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md) ask what fixes the duration. The [hourglass construction](https://github.com/fielddynamics/research/blob/main/research/vortex-hourglass/LEMMA.md) motivates a test of the path through the Origin. The [lapse analysis](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/gravity-time-recursion-bbp/02-g-time-face-lapse/G_TIME_FACE_LAPSE.md) and [phase obstruction](https://github.com/fielddynamics/research/blob/main/research/g_from_topology/updated-research/gravity-time-recursion-bbp/07-g-native-phase-and-lapse/G_NATIVE_PHASE_AND_LAPSE.md) supply criteria for relating a clock to gravity. These are hypotheses and results with different model assumptions. We test their implications on the refined lattice.

Each chamber has 16 subchannels on each of four faces. Two chambers plus four Field Origin coordinates give 132 complex amplitudes. Unless identified as a control, the runs use unit hopping, unit contact strength and zero depth penalty. All quantities are dimensionless.

Following the [I Ching and Yang Hui synthesis](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis), pair corresponding bits of two trigrams to make three digits $i,j,k$ from 0 to 3. The face is $f=i\oplus j\oplus k$ and the tile is $(f,i,j)$. Four reflected tests of binomial parity count the missing digits. Exactly one hit selects the 24 triples with distinct digits. Each gets the multinomial weight $7!/(4!2!1!)=105$. Choosing the alternating orientation $\chi=\varepsilon_{ijkf}$ gives opposite records at the twelve contacts. The [three-snapshot study](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/DENSITY_REGISTER_AND_THREE_SNAPSHOT_THEOREM.md) motivates a separate test of the eight central reads. These mathematical choices do not establish historical intent or physical laws.

## Six connected tests

| Question | Result and derivation |
|---|---|
| When is a record intact? | [Transfer clock](TICKS18.md) gives the exact threshold and the logarithmic divergence of the waiting time. |
| Is the delay fixed by how much can be read? | [Three snapshots](WORK18.md) give ranks 2, 3, 3 for all twelve nonzero phase marks. Their peak times and arriving fractions differ. |
| Does timing require a vortex throat? | [Route test](THROAT18.md) finds a direct path for the signed clock. The steady vortex carries polar current with equal chamber frequencies. |
| Does a persistent source slow nearby clocks? | [Local rates](LAPSE18.md) give a delay for the unmarked pattern. Reversing one pair can reverse the sign even after phase averaging. |
| Does this rate predict free motion? | [Rest probes](MOTION18.md) separate shifts due to local exchange from transport between cells. The latter fails the common inward sign test. |
| Does a source produce the required range? | [Periodic response](GRAVITY18.md) shows two clocks shifting oppositely and a bounded response at long wavelength. |

## The experiment with two simultaneous clocks

Define a tick as a complete B-to-A handoff of the signed component up to a global phase. This definition concerns a single projected channel. It does not require the whole cell to return or every hidden variable to be recorded. Increasing its contact radius $R$ changes occupancy while leaving the 24-word support fixed.

For the isolated launch, the balance between contact energy and exchange creates the threshold

$$
F(R_c)-2F(R_c/\sqrt 2)=R_c^2,\qquad
F(r)=-\ln(1-r)-r-r^2/2,\qquad R_c\simeq0.9256699611623.
$$

From below the handoff time grows as $0.410326\ln[1/(R_c-R)]+O(1)$. At the threshold the two chamber powers approach equality asymptotically. Above it the motion turns back before half the power arrives. Oscillations continue. The [first integral](TICKS18.md) proves this for the isolated pattern.

A clock comparison should use a second read in the same cell. On the tiles with $f=i$, set the A entries of two vectors to $1+2[j=f]$ and $2[j=f]-1$ respectively. Use their negatives in B and zero elsewhere. Call the vectors $U_2,U_6$. Direct multiplication of the integer matrix $2H$ verifies

$$
HU_2=2U_2,\quad HU_6=6U_6,\quad
U_2^T U_6=0,\quad \|U_2\|^2=96,\quad \|U_6\|^2=32.
$$

Both vectors vanish on all nonlinear contacts. Thus if $z_s$ is the signed exchange solution, the full nonlinear equation admits the exact simultaneous solution

$$
z(t)=z_s(t)+a e^{-2it}U_2+b e^{-6it}U_6.
$$

A single tile A000 supplies the normalized reference

$$
\frac{(3a+b)^2-|z_{A000}(t)|^2}{12ab}=\sin^2(2t).
$$

Its first maximum occurs at $T_0=\pi/4$ for every nonzero positive mixture. This is the time from a minimum to a maximum. Its full period is $\pi/2$.

To exclude changes in total power and energy as the sole explanation, choose budgets $P=32,E=152$ for this demonstration. With $P_s=24R^2$ and $E_s=3P_s+48F(R)$, use

$$
32 b^2=\frac{152-E_s-2(32-P_s)}{4},\qquad
96 a^2=32-P_s-32 b^2 .
$$

Both are positive at all six viewer settings. These budgets are experimental choices. Only the allocation between the signed pattern and the two reference modes changes.

| R | First A peak | Signed share in A | Reference time | Full handoff / reference time |
|---:|---:|---:|---:|---:|
| 0.50000 | 0.787906 | 100% | 0.785398 | 1.003 |
| 0.90000 | 1.047376 | 100% | 0.785398 | 1.334 |
| 0.92566 | 3.945899 | 100% | 0.785398 | 5.024 |
| 0.92568 | 1.970714 | 48.88% | 0.785398 | No handoff |
| 0.93000 | 0.682226 | 28.05% | 0.785398 | No handoff |

A constant shared lapse $d\tau=N\,dt$ scales both intervals by $1/N$. More generally, a positive common reparametrization of a given orbit preserves the sequence of reference phases at transfer events. The signed dynamics change that sequence. The observed slowdown has a process-specific contribution. The experiment cannot exclude a smaller common factor hidden among ordinary interactions.

## What changes when cells communicate?

Remove the reference modes and release only the signed pattern from the central B chamber of a 17-cell open diamond lattice. Time the first maximum of central A power and measure its fraction of initial power. The rest is distributed between central B, the Origin and other cells. The first observed maximum need not be the largest one at later times.

| R | Isolated share | Connected time | Connected share | Outside center |
|---:|---:|---:|---:|---:|
| 0.50000 | 100% | 0.75756 | 91.46% | 7.92% |
| 0.90000 | 100% | 1.05697 | 89.52% | 9.87% |
| 0.92566 | 100% | 2.21457 | 80.94% | 12.89% |
| 0.92568 | 48.88% | 2.22027 | 80.95% | 12.86% |

The sharp isolated distinction has almost disappeared in this first-peak comparison. Expanding from 17 to 83 cells changes these peak times and shares by less than $2\times10^{-6}$ at the boundary checks $R=0.5,0.92566,0.93$. The isolated threshold gives no evidence here for a lattice horizon.

## From delay to gravity

For a candidate static lapse with zero shift, the weak-field clock potential would be $\Phi=c^2\ln N$. Slow freely released probes would have an inward acceleration where $N$ increases outward, with $\mathbf g\simeq-c^2\nabla\ln N$ in the weak, locally Euclidean limit. Gravity in general relativity also involves spatial geometry and, in dynamical settings, more than a scalar rate. The present engine has no independent calibration of physical time, length, mass or $c$.

Three checks matter together. First, the phase-averaged clocks with one pair reversed give deficits of −102, 689 or 312 parts per million at the same site depending on which pair is reversed. Second, the putative gradient from the unmarked rate predicts inward motion. The directly connected weak probes give outward excess transport at release. Third, on a separate periodic background the two measured responses to the same energy perturbation approach finite values of opposite signs. Their products with $k^2$ vanish, whereas the phase control retains a nonzero limit. There is no Newtonian potential or estimate of $G$ from these results.

A useful next test would follow an actual registered record through successive parent and child cells. Define a recoverable record and an error tolerance before varying how many independently recoverable components occupy the field. Keep the initial energy and local occupation matched, and time two unrelated receivers outside the source. Test whether one delay survives the orientation, phase and boundary controls and predicts transport without fitting it. The present read ranks count possible density matrices. They do not measure the number of records actually waiting for settlement.

## Reproduction

Open **Hadamard-Field-Lab.html → Experiments → Closure clocks** for four live runs and eight recorded scans. The smaller viewer also includes the averaged single-pair controls. The archive has the code, 12 CSV exports and audit logs. Run the following from the source directory with dependencies described in README.md.

    export OPENBLAS_NUM_THREADS=1
    python -B bundle.py
    node clock18_test.js
    node experiments.js timing 0 --csv
    python -B dualclock18.py
    python -B open18.py
    python -B orientation18.py
    python -B clock18_data.py
    python -B clock18_browser_test.py

The six chapters include their own audit commands. The Node comparisons cover 966 paired samples, budget checks, exact threshold, uniform slowdown, flux extrema, marked launches and resolved ports. Maximum absolute discrepancies for the signed trace and the resolved port checks are below $10^{-8}$ in the release checks. The approximation errors and scope of each separate background calculation are discussed in its chapter.
