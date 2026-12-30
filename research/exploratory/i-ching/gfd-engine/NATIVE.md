# What a GFD cell generates on its own

**Field Lab 10 · Six-agent study of the I Ching register, Yang Hui triangle and resolved GFD dynamics**

A single excited tile can reveal a regular clock. In the 24 signed positions of the Pascal register, precisely 1/24 of the launch power follows a closed two-mode exchange. The linear exchange angle at its first opposite extremum is π. This permits an independent high-precision calculation of the octal walk. A separate experiment shows that the freely evolving field does not concentrate on the resulting sequence of tiles.

Open **GFD-Native-Clock.html** to compare the trajectories. In **Hadamard-Field-Lab.html → Experiments → Native dynamics**, select one of four experiments. The first three can replace the session with their initial state for 3D inspection. The last exports the interval certificate and decoded steps in JSON.

| Question | Finding | What the observer supplies |
|---|---|---|
| Do adjacent lines interact? | Yes. All 96 surface hops per chamber change one position or two adjacent positions. The diagonal and interchamber terms also couple distant positions. | Which tile powers to group by octal increment |
| Does the cell have a clock? | Yes. A signed projection of a single eligible tile oscillates with angular rate 4 in the isolated linear model. | Projection onto the signed Pascal records |
| Does it generate eight BBP slots? | The isolated signed exchange repeats up to phase after two ticks. Its within-chamber currents vanish. | The earlier eight-slot result used an additional mode and calibrated measurement |
| Can the time law reproduce the digits? | Yes. All 332 transitions matched the archived walk. | High-precision solution of the event equation, base-eight conversion, addition and memory |
| Does power visit the requested tiles? | No concentrated traversal. Mean target power is below 3.122% for every isolated linear launch at the 332 specified ticks. | The target labels are used only to score free evolution |

These results describe a dimensionless mathematical model. The computation does not establish historical intent, a physical digit generator or an experimental law of nature.

## 1. A narrow clock inside a broad signal

The engine has 16 subchannels on each of four faces, with separate chamber A and B amplitudes and four Field Origin amplitudes. No Hamiltonian coefficient, coupling, frequency or extra oscillator was introduced for this study.

Write a hexagram as lower and upper trigrams (a,b), bottom line first, with solid lines worth 4, 2 and 1. Pair bits of matching height into digits 2aᵢ+bᵢ. The resulting three digits c,u,k index tile 16f+4c+u, where f=c XOR u XOR k. The [Yang Hui construction](UNIFICATION.md) selects the 24 words with one odd hit in the four reflected triangle entries. These also have maximal odd multinomial weight 105. Permutation parity of (c,u,k,f) supplies the sign χ. Other positions get zero.

With P consisting of the two normalized copies of χ in the two chambers, the isolated operator at zero rotation and contact satisfies

    H P = P K,      K = [ 3  −2 ]
                        [−2   3 ].

The eigenvalues 1 and 5 differ by 4. Because H is Hermitian, the coefficients P* z obey the same two-mode equation even when the rest of the state is excited. A single unit input on a signed position in B projects to (0,±1/√24). Its signed power difference, divided by its initial signed power, is

    Dχ(t) = −cos(4t).

**The clock survives a much simpler launch than the prepared BBP signal.** The other 23/24 of the power explains why the first whole-cell peak differs. A single tile outside the signed set cannot activate this projection under isolated symmetric dynamics. A swap of two unused labels fixes the launch while negating the signed component. [Single-tile checks](CLOCK_AUDIT.md) cover every tile in each chamber with and without contact.

| Source and environment | First total extremum | First signed extremum | Initial signed power |
|---|---:|---:|---:|
| One B tile, word 123 | 0.443143 | 0.785398 | 1/24 |
| All 24 signed positions | 0.785398 | 0.785398 | 1 |
| Default pulse | 0.524867 | No signed signal | 0 |
| One B tile, contact 1 | 0.436691 | 0.777731 | 1/24 |
| Signed positions, contact 1 | 0.787906 | 0.787906 | 1 |
| Signed positions, empty neighbour at port 1 | 0.783114 | 0.783005 | 1 |

These are source-cell measurements. The event search brackets changes in the derivative, then bisects 40 times. Halving the search step from 0.05 to 0.025 shifted the measured times by at most 5.87 × 10⁻¹⁴ across the six controls. No π-based sampling grid enters the search.

For the fully signed transfer, the contact barrier preserves complete exchange but changes its speed. The [nonlinear calculation](NATIVE_CLOCK.md) gives a phase-weighted integral that still equals π. It needs a phase-sensitive observer. The unweighted product 4T moves from 3.141593 at zero contact to 3.151623 at contact 1. The initial curvature rate remains 4. Uniform and resolved neighbours differ because the former cancel the signed child sums.

The factor π at half a sinusoidal cycle is shared with other two-mode oscillators. The GFD-specific result is the exact embedding of this pair into the signed 24-position register and its visibility from one tile.

## 2. Local hops and an adjacent-only interaction are different tests

There are 24 top-only, 48 middle–top and 24 bottom–middle undirected hops per chamber. At zero rotation none of these changes the two outside positions together. However, 48 of 96 interchamber hops change all three. Even within a chamber, the tile energy is

    Hᵢᵢ = 1 + 2[c = k].

A direct comparison of the first and last digits cannot be written as a sum of two adjacent-pair functions. See the [matrix and one-port proof](NATIVE_LINES.md).

The [earlier adjacent-line selection](EXPOSURE.md) was a condition on a detector. To look for it in evolving powers, sum both chamber powers for each tile, then group by increment d=(b−a) mod 8. Call the resulting shares g₀,…,g₇. These bits include carries. They differ from the three paired digits labelling an individual tile.

For fixed middle bit, test how much the effect of changing the top bit depends on the bottom bit. The adjacent-only form g(d)=h(top,middle)+k(middle,bottom) holds exactly when both differences vanish.

    Δ₀ = −g₀ + g₁ + g₄ − g₅
    Δ₁ = −g₂ + g₃ + g₆ − g₇.

In the isolated signed exchange, g=(0,4,4,2,4,2,4,4)/24 at all times. The two residuals are 1/4 and −1/12. This clock does not make the measured digit weights adjacent-only.

Project these weights through the signed response C(a,d)=χ(a,(a+d) mod 8). With vertices listed 0 through 7, the BBP target is (0,4,0,0,−2,−1,−1,0). For the unbiased signed launch into an initially empty one-port neighbour, the [port symmetries](NATIVE_LINES.md) forbid any simultaneous match to adjacent-only structure and a nonzero multiple of this target at any time. This result includes symmetric contact.

The [independent audit](ADJACENCY_AUDIT.md) also treats 64 single-tile inputs and all 24 distinct port orders of a four-cell chain. It excludes each property separately in the linear runs at every nonzero algebraic model time and at the first eight isolated-clock ticks. The latter required a separate proof because the reference times nπ/4 are transcendental. There are (64 + 24 × 4) × 8 = 1,280 certified checks. Isolated coincidences at other transcendental times, other preparations and other detectors remain open.

## 3. Calculating an address versus moving power

The [original research](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/BOOK_OF_CHANGES_AND_PI.md) reads π in base eight. Starting at its integer part 3, add the successive octal digits modulo eight. Each pair of consecutive vertices specifies one of 64 hexagrams. The prior [vertex study](VERTEX_READ.md) used BBP digits as the input. This release computes them a second way.

### Timing route

The simulation checks the signed reduction against all 132 coordinates. Rescale time by the derived rate Ω. The normalized linear imbalance satisfies D″=−D in this variable. Its velocity starts at zero with slope one. The event solver uses its power-series recurrence and integer error bounds to bracket the first positive velocity zero. The resulting dimensionless angle ΩT begins

    3.110375524210264302151423…  in base eight.

The event solver never loads the BBP digit routine. The independent comparison runs after decoding. The two calculations agree through 384 octal places, including every transition up to full coverage. The new code reproduces the first complete 32 face activations at step 15 and full pair coverage at step 332.

A 332-digit octal prefix has 996 data bits. Given the exact rate 4, a symmetric measurement error in T would have to stay below about 3.13 × 10⁻³⁰² to guarantee this prefix. The notebook uses exact arithmetic on the model equation. A floating-point peak time, a stopwatch or an imprecisely calibrated physical oscillator cannot by itself justify that digit record. [Precision audit](CLOCK_AUDIT.md).

### Physical route

Run one free cell with no measurement feedback, switching or resetting. At tick n, score the share of total power on both copies of the nth target tile. For one tile launch, the target wins outright at seven of 332 ticks. The fully signed launch has 24 equal peaks and no unique winner.

| Initial state | Mean target power | Unique peaks on target |
|---|---:|---:|
| Signed shell | 1.45582% | 0 |
| One tile 123 | 1.51234% | 7 |
| Numerically optimal state for mean power | 3.11134% | 35 |

The optimized state is allowed to know every target in advance. The average of all 332 target projectors, each propagated back to launch time, bounds every normalized initial state. A separate integer certificate puts its largest eigenvalue below 0.03122. Thus **even a specially chosen initial state cannot concentrate the field along the recorded walk on this clock grid**. The 35 peak wins are for one optimizer and do not bound other weak encodings. See the [fixed-tick proof](EVENT_OCCUPANCY.md).

Even at arbitrary observation times, [the independent transfer calculation](NATIVE_WALK.md) limits mean target occupancy to at most 58.1782% in the isolated linear model. It also gives a simple obstruction at the first transition. A symmetry fixes the first target 122 and exchanges the next requested tile 301 with 031. Starting on 122 makes those two readings equal, so the requested next tile cannot stand out uniquely. This tie survives symmetric contact.

## 4. What is still missing?

The strongest positive result is a signed clock that is observable from a single local excitation. The strongest negative result is the quantitative separation between a clock-derived address and the actual distribution of power. The archived traversal needs a way to keep track of a digit place, carry to the next vertex and retain the result. The signed transfer's projective state alone returns after two extrema. It cannot supply that memory to a fixed phase-invariant detector.

A useful next experiment is to look for memory in a connected, asymmetric cluster. A convincing dynamical result would have to produce the next address from the current field without access to the prefix, the target digit or a programmed switch. A scoring copy of the archive can remain separate. A comparison against a reversed and a shuffled walk would test whether any improvement depends on order. The existing results concern the specified observations, so they leave that broader question open.

## Reproduction

Six agents worked in two groups. The first derived the hopping, clock and free-transfer claims. The second challenged those results with asymmetric chains, individual tiles, independent timing bounds and an optimization over the entire initial-state space. The lab combines these checks with the same resolved numerical solver as the previous release.

Use Node.js and Python with NumPy, SciPy, mpmath and SymPy. Browser checks use Playwright and Chromium.

    python -B bundle.py
    node native_test.js
    node native_test.js --csv > occupancy.csv
    node experiments.js native 0 --csv
    node experiments.js native 3
    python -B native_browser_test.py
    python -B research_browser_test.py

The six research scripts are native_lines.py, adjacency_audit.py, native_clock.py, clock_audit.py, native_walk.py and event_occupancy.py. The release includes their outputs and the new solver and browser logs. The comprehensive historical suite remains available through verify.py.
