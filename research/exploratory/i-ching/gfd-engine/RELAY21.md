# Can a field pass a record on?

**The native field combines four inputs across two levels without a reset.** A center measurement recovers whether the number of marked inputs is odd or even. This succeeds for all 16 aligned words on 17, 41 and 83 cells. The same rule fails when one pair starts a quarter cycle ahead. We found no native event that turns the answer into an independent new sender, and no evidence that the measured clock changes constitute gravity.

Open **GFD-Relay.html** and compare 0011 with 1100 at time 11.45. Both center channels are dark in this read, yet all twelve TIME currents agree in direction and reverse when the two branches swap. The field contains information that the parity read discards. For the live solver open **Hadamard-Field-Lab.html → Experiments → Recursive relay**.

## What would count as autonomous registration?

[Study 20](HOLD20.md) cleared the exterior of a receiver to test retention. The [snapshot hypothesis](https://github.com/fielddynamics/research/blob/main/FIELD_CLOSURE_AND_SNAPSHOT_ACCOUNTING.md) suggests a stronger experiment. Supply the inputs once, let the field run, and ask whether the result of a comparison can serve as the input to another comparison.

We separate three claims. First, a receiver can carry a readable relation. Second, interactions in the field can combine information from four senders. Third, the dynamics can restore the result to a standard state and determine when it is ready for another use. These experiments support the first two. The third remains open. All observation times, phase preparations and decision thresholds are explicit experimental choices.

| Question | Test | Outcome |
|---|---|---|
| [Registration](REGISTRATION21.md) | Read 16 physical tiles at successive sites | Agreement is readable up to a global phase. More information survives elsewhere. |
| [Transmission](TRANSPORT21.md) | Cut both directions of one bond | An outer path can pass the test even after the last intended link is cut. |
| [Synchronization](PHASE21.md) | Change relative phase | Exact alignment and opposition can both persist. |
| [Circulation](VORTEX21.md) | Follow all 12 currents and polar exchange | Four inputs permit short directed loops. The two-input center can transmit agreement with zero net loop current. |
| [Clocks](CLOCK21.md) | Compare three weak probes on the same field | Two probes with identical vacuum peaks split. |
| [Gravity](GRAVITY21.md) | Measure local energy flow and test a stationary susceptibility | Energy moves. The tested stationary branch lacks a shared long-range clock response. |

## From six lines to the inputs

The [I Ching and Yang Hui construction](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis) supplies a concrete address rule. Pair corresponding bits of the two trigrams to form digits $c,u,k$ in $\{0,1,2,3\}$. The tile is $(f,c,u)$ with $f=c\oplus u\oplus k$. Every chamber has 16 subchannels on each of four faces. Two chambers and four Origin components give 132 complex coordinates per cell.

In the Chinese Pascal triangle, an odd entry requires every set column bit to be a set row bit. Reflecting the two three-bit numbers independently tests which of the four digits are absent. Exactly one absence selects the 24 distinct triples, with multinomial multiplicity $7!/(4!2!1!)=105$. Use the alternating orientation $\chi=\varepsilon_{cukf}$ on that support and zero elsewhere. The sign convention is additional to the parity test. This is a modern encoding. The historical diagrams alone do not specify an equation of motion.

The engine keeps its resolved diamond interfaces. With unit hopping, zero depth penalty and contact strength $g=1$, each paired entry obeys

$$
i\dot z_j=(Hz)_j+g\frac{r_e}{1-r_e}z_j,\qquad
r_e^2=(|z_j|^2+|z_{j'}|^2)/2.
$$

Unpaired entries use only the linear term. There is no reset, drive after launch, clock factor, potential or term that reads the answer. Time and energy are dimensionless. Total power is six in each run.

The first test places two signed patterns in chamber A at cells 1 and 2. They meet at 0 and can propagate through 3 to 13. The second test places four patterns in chamber B. Their paths on 17 cells are

$$
(11,12)\longrightarrow 3,\qquad
(14,15)\longrightarrow 4,\qquad
(3,4)\longrightarrow 0.
$$

Read bits from the right in that site order. Each leaf starts at $\chi/4$. When marked, sites 11 and 14 reverse the signs at $c=1$, sites 12 and 15 at $c=0$. All other cells start empty. The marks preserve contact occupancy and the cancellations within each parent. Energies match across messages of each test. The two geometries have different loading and energies. An arrow indicates the intended path, and all bonds carry waves in both directions.

## Why two center measurements work

Let $S$ exchange tetrahedral labels 0 and 1, and $U$ exchange 2 and 3, including the corresponding spatial and polar transformations. They commute. In the four-leaf experiment $S$ swaps the sources within each pair, while $U$ exchanges the two pairs. Both fix the center and negate the signed launch under the corresponding word permutation. Equivariance and uniqueness extend these relations to the entire trajectory.

For the center's 128 tiles $x$, use two orthogonal projections and a phase-independent score

$$
P_{ab}=\frac{(I+aS)(I+bU)}4,\qquad
A=\frac{\|P_{++}x\|}{\sqrt6},\qquad
B=\frac{\|P_{+-}x\|}{\sqrt6},\qquad
D=\min(A,B).
$$

**Every even word gives $D=0$ exactly at every regular time with aligned inputs.** A word of weight zero or four is fixed by both swaps. Every weight-two word is fixed by one of $S,U,SU$. This follows because each nonidentity permutation exchanges two disjoint pairs of leaves and each pair of marked leaves is exchanged by exactly one of them.

* A word fixed by $S$ gives $Sx=-x$, extinguishing both channels.
* A word fixed by $U$ gives $Ux=-x$, extinguishing $A$.
* A word fixed by $SU$ gives $SUx=x$, extinguishing $B$.

Odd words have trivial stabilizers. That fact only permits a response. We can also prove one occurs. For **every odd word**, on each of the three lattices as $t\to0^+$,

$$
A(t)=\sqrt{\frac{7}{629856}}\,t^5+O(t^6),\qquad
B(t)=\sqrt{\frac{7}{629856}}\,t^5+O(t^6).
$$

Here is a reproducible integer derivation. Put $v=4z(0)$ and $M=18H$. Taking entrywise absolute values, the center restriction $R|M|^j|v|$ vanishes for $0\le j<5$, including Origin. Thus at least five off-diagonal coordinate steps are needed, even though there are only two spatial bonds. Along the solution the contact term is a bounded diagonal operator near launch. Any insertion of it into an iterated propagator requires at least one further step. The leading coefficient squared for each projection is therefore

$$
\frac{\|(4P_{ab})R_{\text{tiles}}M^5v\|^2}{6(16\cdot18^5\cdot5!)^2}.
$$

[The integer audit](tree21_audit.py) checks the graph, contact pairs, launch permutations and all 16 words and reduces both fractions to the value above. The result explains the early signal with the contact force either enabled or disabled. The small-time series does not predict the late threshold crossings by extrapolation.

## What the simulations add

Classify a word as odd if $D>0.010$. This is a noiseless threshold on amplitudes normalized by the initial field norm. It differs from the two-input margin test in the registration chapter. The table gives the first passing sample on a 0.05 grid, the number of passing samples out of 241, and the two extremes at time 12. Zeros below are rounded.

| Run | First pass | Samples | Lowest odd | Highest even |
|---|---:|---:|---:|---:|
| 17 cells | 3.60 | 169 | 0.028943 | 0 |
| 41 cells | 3.65 | 168 | 0.023130 | 0 |
| 83 cells | 3.65 | 168 | 0.022790 | 0 |
| Second pair 90° ahead | None | 0 | 0.028411 | 0.040857 |
| Linear control | 3.55 | 170 | 0.030682 | 0 |
| Pass only $S$-even amplitudes on last links | 3.60 | 169 | 0.027626 | 0 |
| Pass only $S$-odd amplitudes on last links | None | 0 | 0 | 0 |

The last four controls use 17 cells. We evolved every word for aligned and offset inputs there. The remaining runs use the seven orbits of the two swaps with representatives 0, 1, 3, 5, 6, 7 and 15. Filtering changes the two final link matrices and their transposes together. It is a diagnostic intervention. With the odd filter alone the center remains $S$-odd, since its local dynamics preserve that subspace. With the even filter alone the answer remains readable. Even amplitudes can carry more than a binary answer.

There is no timing instruction in the experiment. For instance the aligned four-input rule happens to succeed at every sampled time from 3.60 through 12. On the two-input chain all three 16-tile reads succeed together only intermittently. Completion of a measurement at one time does not fix the next launch phase.

## Does the field itself combine the four inputs?

Yes, in a measurable sense. A linear field followed by the two-norm rule already passes, so we need an independent test. For each cell take its ordinary power $P_i=\|z_i\|^2$ and form the four-input Walsh contrast

$$
\Delta P_i=\frac18\sum_{w=0}^{15}(-1)^{1+\mathrm{wt}(w)} P_i(w).
$$

In linear evolution the state is affine in the four source signs. Its power contains at most products of two signs. Every term cancels against the four-sign weight. This gives a precise null prediction independent of the graph or arrival time.

At time 12 the nonlinear experiment gives $\sum_i|\Delta P_i|=0.000419939$ and $\Delta P_0=-0.000164074$. The linear matrix exponential gives a summed absolute difference below $10^{-11}$. There is also a four-input component in the complex center field itself. Its odd-minus-even mean has norm $4.473\times10^{-5}$ in units of the initial field norm, using a shared launch phase. These are comparisons across preparations. An individual receiver has no access to an ensemble of sixteen alternative histories.

### A stricter check for a new sender

The [single-coordinate audit](read21.py) examines every center tile and Origin coordinate, both possible threshold directions, and every sampled time in the aligned 17-cell run. No individual magnitude separated the two classes by a positive gap. We also compared each center chamber to the unmarked signed shell and each of its four first-digit marks, allowing an arbitrary complex scale. For chamber norms above 0.010 of the initial field norm, the best absolute normalized overlap was 0.961174 for 0000 at 11.70 in A. Even that best match leaves about 7.6% of chamber power outside the template.

At time 12 the even amplitude at cell 3 reaches 0.02809 for some equal local inputs when the distant pair differs. The minimum for unequal local inputs is 0.11612. A different threshold could work at that time. The dependence on distant inputs illustrates why a receiver is more than a relay of one locally computed bit.

This leaves a concrete next test. Derive a physical outgoing port that the interface itself selects. Require its transmitted state to represent either answer in a common phase convention, independently of the underlying word, and feed it into another comparison without an observer choosing a reset time. Repeating this over several levels would test error growth and restoration.

## Time modulation and gravity

At the same location on the same evolving background, two weak probes with identical vacuum power curves can reach their first peaks at different times. For 0001 at time 10 the rate deficits are about −453 and +991 ppm. No single monotone reparametrization of both vacuum curves can split coincident peaks. The experiment permits a smaller shared contribution mixed with local interactions.

The parity-dependent energy redistribution integrates to zero by conservation. This alone cannot rule out a gravitational interaction. The separate periodic calculation tests for a common long-range response to energy, which would require a shared inverse-square pole in wave number for a Poisson mechanism. The tested branch lacks it. The transient directed currents, local clock shifts and conserved energy transport supply no measurement of a gravitational constant or a universal lapse.

## Independent reproduction

The Python reference uses DOP853. The live JavaScript engine uses its own adaptive integrator and builds the interface independently. Across all 241 samples of all aligned words and three offset words on 17 cells, the four center projection amplitudes agree within $1.3\times10^{-10}$ absolute error. The live calculation also reproduces the 20 directed central samples, the two opposing winding numbers and the four-input power contrast. The diagnostics include step refinement for two-input vortices and tolerance refinement for the power and overlap tests.

From the source directory, use the following commands. The data commands compare recomputed results with the saved tables. The archive includes the raw audit logs and eight experiment CSVs in the evidence folder.

    export OPENBLAS_NUM_THREADS=1
    python -B tree21_audit.py
    python -B read21.py
    for f in registration21 transport21 phase21 vortex21 clock21 gravity21
    do
        python -B "$f.py"
    done
    python -B tree21_data.py
    python -B currents21.py
    python -B team21_data.py
    node tree21_test.js --full
    node experiments.js --check
    python -B bundle.py
    python -B relay21_browser_test.py
    python -B research_browser_test.py
