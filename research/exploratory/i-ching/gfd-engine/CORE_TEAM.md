# The octahedral core, moving lines and the BBP clock

**GFD Field Lab 08 · Joint research report**

**Key dynamical result.** A four-cell chain with three distinct ports excites the previously absent base mode. Its first response is proportional to χ t⁸. Swapping two ports changes the sign. The phase needed for the BBP clock remains unexplained. [See the chain experiment](#a-four-cell-chain-generates-the-signed-pascal-response).

The six shortest one-line routes from Heaven to Earth give a way to derive the signed Pascal pattern using a conservation equation. In a separate calculation, a prepared GFD cell reproduces the normalized Bailey–Borwein–Plouffe (BBP) signal. A new measurement takes samples at extrema of the simulated chamber powers, so the sampler needs no value of π or prescribed period. The open problem is whether an unprepared field supplies the required excitation and measurement.

Open **GFD-Octahedron.html** for a self-contained experiment. The first panel changes an octahedral path. The second runs the engine independently. The final two use exact integer arithmetic. **Hadamard-Field-Lab.html → Experiments → Octahedral core** adds a second cell and a 3D replay.

## 1. Six paths recover a sign that Pascal counting alone leaves open

Use the [I Ching convention](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/HEXAGRAMS_AND_THE_CLOSURE_READ.md) of solid = 1 and bottom to top weights 4, 2, 1. The eight trigrams are the vertices of a cube. Qian (Heaven) is 7 and Kun (Earth) is 0. The six children label the six vertices of the dual octahedron. A singleton bit denotes the positive unit vector along that line, and its complement denotes the negative. These are also the midpoints of the tetrahedral edges in the stellated octahedron.

There are **two different graphs** here. A cube bond changes one bit. The corresponding dual edge joins the two octahedral vertices shared by the two triangular faces labelled by the endpoints of the bond. Each graph has 12 undirected edges. A cube has 8 vertices and 5 independent circulations. An octahedron has 6 vertices and 7. The conservation calculation below uses the cube.

For a hexagram with lower and upper trigrams x,y, pair the bits at each height to make a digit 2xᵢ+yᵢ. Append the XOR of the three digits to the word. The 24 permutations of 0123 give exactly the [one-hit records of the reflected Yang Hui triangle](UNIFICATION.md) and have maximal odd multinomial coefficient 105. They are exactly the 24 **directed** octahedral edges. The sign χ is permutation parity. Complementing either trigram preserves it. Thus it can be computed on unsigned axes as shown in [MIRROR.md](MIRROR.md).

### The six-route construction

Let a,b,c be any permutation of 1,2,4. Turn off the three solid lines in order c,a,b. The corresponding cube and dual routes are

    cube        7 → a+b → b → 0
    octahedron  a → b → a+b → 7−a.

For example 7 → 5 changes the middle bit. Both endpoints share positive bottom and top lines, so the dual edge joins 4 and 1. The next two changes give edges 4–5 and 5–6. Orient the chain by following it from its free first endpoint to its free last endpoint. Each route has the same χ on all three of its directed edges.

| Cube route | Dual chain | χ | Increasing slot labels |
|---|---|---:|---|
| 7 → 3 → 2 → 0 | 1 → 2 → 3 → 6 | +1 | yes |
| 7 → 5 → 4 → 0 | 1 → 4 → 5 → 6 | −1 | yes |
| 7 → 3 → 1 → 0 | 2 → 1 → 3 → 5 | −1 | |
| 7 → 6 → 4 → 0 | 2 → 4 → 6 → 5 | +1 | |
| 7 → 5 → 1 → 0 | 4 → 1 → 5 → 3 | +1 | |
| 7 → 6 → 2 → 0 | 4 → 2 → 6 → 3 | −1 | |

At a cube position v count all subsets of its remaining solid lines, including the empty subset. Along any shortest route these nested sets have sizes 8, 4, 2, 1. Their successive losses give **4, 2, 1**. The seven removed addresses partition by the first line lost. This is the same binary partition as the three disjoint powers in the depth-three Pascal shell. Counting those subsets is a choice of measure. Uniform edge weights give a useful control.

### A closure theorem

Put real amplitudes λ on the six cube paths. Let each path carry its amplitude times the same three positive successive weights A,B,C. Impose zero net outgoing flow at **each of the eight cube vertices**. This is a linear condition on signed flows. It does not assert that quantum probabilities add linearly.

* Each of the six paths has a distinct middle edge, so these path columns are independent.
* With equal weights, only the sum of the six amplitudes must vanish. The resulting five-dimensional kernel maps onto the full cube circulation space.
* At a two-bit vertex, closure requires (B−A) times the sum of the two incident path amplitudes to vanish. At a one-bit vertex the factor is C−B. The six middle edges make one hexagon, with two at every intermediate vertex.
* If both differences are nonzero, adjacent amplitudes around this hexagon must be opposite. This fixes the amplitudes up to one overall scale. The first and last edges cancel. The six remaining edges form a circulation. If only one difference is nonzero, the dimension is three.

**For 4,2,1 the unique relative signs equal the χ column of the table.** This explains the alternating signs without imposing them on each edge. Any consecutive unequal weights give the same sign result. It cannot establish a unique ratio or choose the overall orientation.

To recover the register, keep the directed records **before** adding the flows on shared cube bonds. Place each signed weight on its dual address to get a table U. The 18 different addresses occupy missing faces 3,2,0 in that order. Summing the four complementary reads gives an exact identity on all 64 addresses,

    U(x,y) + U(7−x,y) + U(x,7−y) + U(7−x,7−y) = 7 χ(x,y).

Each orbit on the shell has one record of each missing face. Its weights are 4,2,1,0 with the same sign. Off the shell all four entries vanish. The complement sum is an extra operation. Collapsing the six paths to the final cube circulation first would erase information used here.

[core_team.py](core_team.py) verifies both incidence maps, the four kernel dimensions and all 64 entries. [LINE_ORBITS.md](LINE_ORBITS.md) gives a second exact connection. Alternating admissible lower and upper line flips four times realizes (x,y) → (y,x XOR y) on the six signed TIME records. Three rounds restore the input. For ordinary full-register single-line adjacency L and the four signed columns X, the operator identity is

    (5I + L − L²/2) X = X (5I − J).

The right-hand generator is the one found in the [four folded cube directions](FOLDED.md). Adaptive selection of surviving records differs from free propagation. A single isolated real symmetric cell allows equal probabilities in both directions of a three-record return, each at most 4/9.

## 2. From two mirror paths to one BBP numerator

Requiring increasing numerical labels leaves the first two paths. On either dual chain, compute outgoing minus incoming flow. For weights 4,2,1 this is (4,−2,−1,−1) at the four successive vertices. This divergence on a selected dual path differs from the zero divergence of the signed sum on the cube.

| Observation | 1456 | 1236 |
|---|---|---|
| Named children | Mountain, Thunder, Fire, Lake | Mountain, Water, Wind, Lake |
| Paired words | 102, 301, 312 | 012, 031, 132 |
| Initial TIME loop slope with equal real amplitudes | +1 | −1 |
| Numerator p(x) | 4−2x³−x⁴−x⁵ | 4−2x−x²−x⁵ |
| p(−1+i) | 0 | 2+4i |
| Integral at base 16 | π | 2.505236836… |

Each path is launched independently in both chambers. In the engine orientation a positive initial slope selects 1456. Reversing the detector reverses the result. This measurement distinguishes the paths even without dyadic weights. [MIRROR.md](MIRROR.md) checks all six permutations and both chamber parities. A positive slope criterion and a pole cancellation are independent choices that agree here.

Slot j means label j modulo 8 and contributes x to the power j−1. The six possible duration sequences read from the marked tetrahedral axes are permutations of 3,3,1,1. With a single positive source, three strictly negative sinks and zero sum, requiring p(−1+i)=0 fixes **3113** and the relative weights even when the sink strengths are unknown reals. See [CORE_READ.md](CORE_READ.md). The far point is a neighbouring octahedral centre in a chosen plane. It differs from the six core vertices.

There is also a converse independent of the clock order. For the period-eight rational read p(x)/(1−x⁸/L), assume zero sum and cancellation of the pole pairs at angles 90° and 135°. Put s=L^(1/8)/√2. The two silent TIME slots restrict the polynomial to degree at most five. Its five roots give

    p(x) ∝ (1−x)(x²+2s²)(x²+2sx+2s²).

For L>1, even **one** silent child then forces s=1. Two children go silent together. Thus L=16 and normalization at the source gives p(x)=4−2x³−x⁴−x⁵. Conversely the three edge flows on an increasing four-child chain must be proportional to 4,2,1. When all six children are allowed, L=4096 with coefficients (64,−32,−16,−12,−3,−1) also obeys closure and both cancellations. [BBP_FILTER.md](BBP_FILTER.md) and [POLE_AUDIT.md](POLE_AUDIT.md) classify these alternatives. The latter checks all 56 relevant minors for arbitrary signs through five occupied slots.

## 3. Getting the clock from the engine

The field still has **16 subchannels × 4 faces per chamber**, two chambers and four origin amplitudes. No new energy or damping term was added. [CORE_DYNAMICS.md](CORE_DYNAMICS.md) constructs two signed modes at energies 1 and 5 and a chamber-odd base mode at energy 2. On a tile indexed by f,c,u the base profile is [f=c](1+2[u=f]). It is determined by a two-dimensional eigenproblem. Its energy-6 partner adds the wrong frequency for this detector.

With normalized modes S₁,S₅,C₂ use the preparation (a S₁ + b S₅ − i d C₂)/√N, where N=a²+b²+d². For real coefficients and ab nonzero, the isolated linear cell gives

    D = P_A − P_B = (2ab/N) cos(4t)
    ΔJ = J_A − J_B = ad cos(t)/(√2 N)
    T = √2 [2ΔJ + D − D(0)] / D(0)
      = (d/b) cos(t) + √2 [cos(4t) − 1].

These are powers and oriented currents already measured by the engine. The two chambers cancel the unwanted frequency 3. Three occupied energies are minimal for a fixed quadratic observation with this frequency content. The physical time and current units are model units.

### Deriving the sampling interval and base under explicit conditions

[core_clock.js](core_clock.js) starts at an extremum of D. It finds each subsequent sign change of D′ and refines the crossing by bisection. It uses no value of π. Analytically the extrema are separated by π/4. The ratio of gaps 4 to 1 gives eight events per period of the slower signal.

Allow an unknown phase on the slow component, so the samples have the form A cos(nπ/4) + B sin(nπ/4) + C[(−1)ⁿ−1]. Silence at Heaven and Earth means n=6,7. The first forces B=0 and the second C=A/(2√2). With source A=4 this fixes the normalized samples

    4, 0, 0, −4√2, −4, −4√2, 0, 0.

For the specified detector this requires d/b=4. It does not fix a/b. The same sequence makes slots 2 and 3 silent automatically. This argument uses no pole condition. Sampling every third extremum instead changes the sign of C relative to A and cannot close with a positive discount below one. The symbolic test checks all four odd strides modulo eight.

Now **assume** one common geometric weight qⁿ with 0<q<1. Require the eight weighted readings to sum to zero. Then

    1 = √2 q³ + q⁴ + √2 q⁵.

The right side increases strictly. The unique solution is q=1/√2. Thus q⁸=1/16 and q²=1/2. The logarithmic decrement per two events equals ln 2 for this weighting. A conservative cell has no such intrinsic decay. The frequency support also explains the pole test. Evaluating the weighted polynomial at (1/q) times an eighth root of unity reads a discrete Fourier coefficient. The absent harmonics 2 and 3 cancel precisely the two specified pole pairs.

### Numerical controls

The event scan uses the 132-amplitude solver, brackets of 0.08 and 0.04 model units and 40 bisections. Each run measures 17 events including launch. q below is fit only to first-block closure. It remains an arithmetic parameter.

| Base to signed ratio d/b | Contact g | q | q⁻⁸ | Largest error in first eight weights |
|---:|---:|---:|---:|---:|
| 3 | 0 | 0.652414 | 30.4660 | 1 |
| 4 | 0 | 0.707107 | 16.0000 | 3.35 × 10⁻¹⁴ |
| 5 | 0 | 0.744432 | 10.6023 | 1 |
| 4 | 1 | 0.712139 | 15.1176 | 0.196 |

The largest signal change on halving the search step was below 2 × 10⁻¹³ across all six settings. A separate fixed-time test over two turns gives a maximum unweighted error of 1.8 × 10⁻¹⁴ in the isolated linear cell. A resolved neighbour changes the trace. The measurement on the three-mode preparation works on every face, so it does not by itself select the TIME face.

**The remaining physical gap is specific.** Starting with the unbiased signed transfer, the two chamber amplitudes remain proportional to χ even with the contact barrier active. The energy-2 base amplitude stays zero. The closed-path sign calculation can supply the signed profiles. It does not supply the base excitation in quadrature.

### Can a neighbouring cube supply the missing mode?

For the unbiased signed transfer we can exclude this in every cluster currently in the engine. A site is labelled by an empty path, a port i, or a port pair (i,j). In every case at least two of the four labels remain unused. Swapping two unused labels fixes this site. It permutes the other sites and tiles, and acts on the three vector components of each origin by a signed permutation. For the two-cell cluster we use only swaps that preserve the attached port.

This transformation commutes with the Hamiltonian and preserves the contact pairs. It negates the initial state because χ changes sign. The equations are odd in the state, so the solution retains this minus sign as long as it exists. But C₂ at the fixed site is invariant under that swap, since its entries depend only on equality of labels. Its projection onto the solution must equal its own negative. Thus **the local C₂ amplitude is exactly zero at every site**, even with the contact law. Here C₂ names an isolated-cell profile. Its energy need not be 2 in the coupled spectrum.

[core_ports.js](core_ports.js) checks 60 transformations on the actual sparse engine matrices at unit coupling and rotation, both interface types, all four pair ports, contact pairs and the signed launch. It also integrates the following controls at zero rotation, unit resolved coupling, through t=4 with samples every 0.05. The last column uses a separate, symmetric-chamber launch with equal real amplitudes on the three 1456 records, initially zero on the base.

| Cells | Peak local C₂, transfer g=0 | Transfer g=1 | 1456 launch g=0 |
|---:|---:|---:|---:|
| 2 | 4.88 × 10⁻¹⁷ | 5.47 × 10⁻¹⁷ | 0.09252 |
| 5 | 2.21 × 10⁻¹⁷ | 5.41 × 10⁻¹⁷ | 0.09051 |
| 17 | 3.19 × 10⁻¹⁷ | 2.71 × 10⁻¹⁷ | 0.08300 |

The 17-cell linear transfer develops a peak TIME current difference of 0.00121 while C₂ is forbidden. Current alone therefore gives a false positive for this mechanism. The 1456 preparation permits C₂, but breaks the symmetry at launch. The symmetry argument suggests trying a site reached through three distinct ports. This leaves only one unused label.

### A four-cell chain generates the signed Pascal response

We tested that prediction. Join four cells in an open chain with ports i,j,k and alternating bond orientations 0→1, 2→1, 2→3, using the existing reciprocal matrices. Launch only the normalized signed transfer χ/√24 in chamber B of cell 0, with no base excitation anywhere. Use g=ω=0, κ=1. The geometry has 528 complex amplitudes. The standalone notebook runs this research geometry separately from the standard replay presets.

Let z₃ be the state of the far cell. Write σ=ε(i,j,k,i XOR j XOR k). For any of the 24 distinct port triples,

    ⟨C₂,z₃(t)⟩ = (2/229635) σ t⁸ + O(t⁹).

This is the same sign tensor that marks the Yang Hui shell. The input already contains χ in the first cell, so this experiment demonstrates transmission of the sign to a new observable. It does not explain how an initially unsigned field acquired χ.

To verify this, [core_chain.py](core_chain.py) stitches the independent pair matrices together. With M=36H integral, unnormalized read h=(h₂,−h₂,0) at the far end and unnormalized launch u, the first eight moments hᵀMⁿu for n=0,…,7 vanish. The eighth-order moment divided by 36⁸ is σ times 4096/243. The two normalization factors multiply to 48. Dividing by 48·8! and using (−i)⁸=1 gives the displayed coefficient. All 24 signs are verified with integer arithmetic. For distinct triples the first nonzero orders at cells 0,1,2,3 are 15,12,9,8.

The remaining 12 triples without immediate backtracking have i=k. They leave two unused labels and the same swap obstruction holds. Of the 64 words, 28 more would immediately revisit a cell and are outside the open-chain experiment. A uniform interface annihilates the signed launch at the first port. Both controls give zero moments through order 15. With ports 012 the resolved peak at the far end through t=8, sampled every 0.05, is 0.00184171. Ports 102 reverse the signal. The JavaScript complex trajectory agrees with the independent sparse exponential within 10⁻¹³ for the tested 012 and 010 controls with both interfaces.

**The component appears with the wrong initial phase for BBP.** At the far end the energy-5 signed mode starts at the same order. Its unnormalized eighth moment divided by 36⁸ is 256/27. Hence C₂/S₅ tends to 16σ/(9√2), a real number. The prepared detector requires −4i. The next discriminating measurement is whether later finite-time dynamics can simultaneously attain this ratio, suppress the other modes and maintain both silent slots over successive returns.

## 4. From a polynomial to digits and back to hexagrams

For the selected numerator an antiderivative of p(x)/(1−x⁸/16) on [0,1] is

    4 atan(x−1) + 2 log[(2−x²)/(x²−2x+2)].

The logarithm vanishes at both endpoints. The angle change gives π. Integrating the geometric expansion term by term gives

    π = Σₖ₌₀^∞ 16⁻ᵏ [4/(8k+1) − 2/(8k+4) − 1/(8k+5) − 1/(8k+6)].

The exact digit extractor uses this polynomial from the path enumeration. It never rounds measured engine values into digits. To skip m hexadecimal places, multiply by 16ᵐ and discard integer parts by modular exponentiation for k≤m. For k>m use integer fixed point with 80 guard bits. Every retained term costs at most one last-place unit. After t extra blocks the omitted absolute tail is bounded by 8/(15·16ᵗ). A block is returned only when both bounds give identical digits.

Seven 32-digit blocks through offset 4096 agreed with a separate 17,000-bit calculation. Skipping 1,000 hex places returns **49F1C09B075372C9** as the next 16 digits. Regrouping binary triples gives the octal digits. Start at 3 and add each octal digit modulo 8. All 64 ordered pairs first appear at step **332**. The last pair 3 → 2 has word 032, sign −1, face 1. The six signed records on faces 0,1,2,3 complete at steps 209,332,99,36 respectively. This reproduces the [archived walk](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/PI_WALK_FWHT.md) using BBP digits. Coverage is a property of that prefix. It provides no evidence that the historical text encoded π or that a physical field evolves by modular addition.

## Research lineage and reproducibility

The repository calls the [boundary and clock research](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/bpp) “bpp”. The algorithm is BBP. The [I Ching paper](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/BOOK_OF_CHANGES_AND_PI.md) and [companion proof](https://github.com/fielddynamics/dfp-gravity-field-model/blob/test/bbp-octahedron-hypothesis/gravity_field_model/engine_core/field_closure/bbp_structure/PROOF.md) classify rational period-eight formulas already equal to π and examine additional reading rules. The new tests start from conservation, pole constraints or a prepared signal and evaluate the integral afterward. Neither direction implies historical intent or establishes a new physical law.

Six agents worked in two groups with shared conventions and exchanged tests. The line and geometry calculations supplied paths to the mirror audit. The filter and clock calculations supplied counterexamples to the pole audit. The dynamics calculation was checked against independent current matrices, correcting a factor of two before release. This report combines those results with the cube-path incidence proof, event sampler and digit verification.

Run these commands from the source directory with Node.js and Python with NumPy, SciPy, SymPy and mpmath.

    python -B core_team.py
    python -B core_dynamics.py
    node core_ports.js
    python -B core_chain.py
    node experiments.js octa 0 --csv
    python -B bundle.py
    python -B verify.py

The six supporting notes link to their checks. The release archive includes local and upstream test logs under evidence. For the browser suite use Playwright, Chromium and the --browser option. The upstream checks were run on selected research sources. The complete external checkout comparison is a separate option in README.md.
