# Reading the cube with π

**GFD vertex study 09 · Joint findings**

The archived vertex walk uses **π in base eight**. Its first face cycle finishes at step **15**. All five independent signed response patterns become available from complete digit columns at step **209**. The final previously unseen hexagram appears at step **332**. Each number answers a different question.

The engine supplies a measurable quantity that the six vertex weights erase. Combining the weights with one phase-referenced measurement reconstructs all six route amplitudes in the proposed experiment. That provides a testable link between the I Ching register, the Chinese Pascal triangle and the model. The dynamics still have no established mechanism for autonomously choosing the BBP preparation or the digit schedule.

Open **GFD-Vertex-Read.html** offline. Compare steps 15, 209 and 332, then switch the route combination in the third panel.

## 1. What was seven?

The [archived I Ching overview, section 8](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/README.md#8-π-the-traversal-of-the-register) describes traversal. The [Book of Changes and π](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/BOOK_OF_CHANGES_AND_PI.md) gives a second meaning of seven under “Why the answer is π”.

| Seven in the research | What it counts |
|---|---|
| Digits 0 through 7 | Eight possible octal increments, each represented by three bits |
| Trigram 7 | Heaven, opposite Earth at 0 |
| Seven basis constants | π, ln 2, ln 3, ln 5, atan(1/2), √2 ln(1+√2), √2 atan(1/√2) |
| Seven orientations | Seven independent antisymmetric directions after the threefold XOR identification |

The evidence does not settle which seven was remembered. The walk requires neither base seven nor a factor of seven multiplying π.

For rational period-eight, base-sixteen formulas, the eight slot sums have seven independent coordinates under the logarithm independence result used in the archived proof. Within the seven named basis constants, **only π** has a representation that is silent at both parent vertices and whose weights sum to zero. The permitted mixtures still have dimension five. [Seven-coordinate derivation](SEVEN_READ.md).

### A worked address

The Bailey–Borwein–Plouffe formula (BBP) yields hexadecimal digits. Three hex digits and four octal digits are both twelve bits. For example,

    243 in hexadecimal  = 0010 0100 0011 in binary
                        = 001 001 000 011
                        = 1103 in octal.

So π begins 3.1103755242102643… in base eight. Starting at vertex 3, advance by each fractional digit modulo eight.

    digits                1  1  0  3  7  5  5  2
    vertices           3  4  5  5  0  7  4  1  3

The first digit takes Wind (011) to Thunder (100). The second identical digit takes Thunder to Fire (101). Pair corresponding bits of the two trigrams using 2 × lower + upper. The first two words are 122 and 301. The first has repeated digits. The second has distinct digits with missing face 2 and sign −1. A single digit therefore cannot specify the addressed record.

## 2. Which closure is complete?

The [older synthesis, section 8](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/notes/circular_closure_walk_synthesis.md) describes face activation and hexagram coverage as the same event. The archived programs distinguish them. We replayed the original [traversal analyzer](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/scripts/traversal_analyzer.py) and [tetragram analyzer](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/scripts/tetragram_analyzer.py), supplying the certified digits from the engine in place of their external digit provider. An independent set-count implementation reproduces the same 12 completed cycles.

Every triangular face lights three corners and then its centre when all three have been visited. Every cube vertex belongs to three such faces, so all 32 lights are on exactly when all eight vertices have been seen since the last reset. That says nothing about whether all 64 transitions have occurred.

| Step | Observation |
|---:|---|
| 0 | Initial integer 3. No transition yet. |
| 15 | All eight vertices and all 32 lights. Only 15 of 64 ordered pairs. |
| 156 | At least one member in each of 21 nontrivial threefold orbits. |
| 192 | At least two members in every such orbit. |
| 209 | Five independent complete digit columns. 61 ordered pairs. |
| 270 | Twelfth completed face cycle. |
| 332 | 64th pair, Wind → Water, word 032. The current face cycle has 26 lights. Mountain is still missing from that cycle. |

The twelve reset endpoints are 15, 43, 63, 74, 88, 108, 137, 168, 198, 222, 239, 270. The initial 3 makes 333 positions including step zero. The three orbit milestones follow the [three-sweep ledger](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/3%20sweep%20understanding/research_notes/PI_INNOVATIONS_PRIOR.md). They are interleaved encounters, not three contiguous time intervals. These dates describe this prefix. They do not establish a physical clock or a statistical peculiarity of π.

## 3. Three exact descriptions of five degrees of freedom

A record (a,b) has sign X(a,b) given by the permutation of its three paired digits followed by their XOR. Set the sign to zero on repetitions. Exactly 24 records have nonzero sign. These are the maximal-multiplicity records of the depth-three Yang Hui construction. They are also the directed edges of the octahedron. Keep the 16 subchannels on each of four faces. All 64 addresses remain available.

**Octal increments.** Write C(a,d)=X(a,(a+d) mod 8). The matrix has rank five. Its columns have zero total and zero entries on Earth and Heaven. Hence they span the entire space of closed child weights. The XOR replacement has rank two. The two arithmetic operations differ precisely where carries matter. [Signed traffic and ranks](OCTAL_TRAFFIC.md).

**Six routes.** The six shortest cube paths from Heaven to Earth induce six dual chains, in order 1236, 1456, 2135, 2465, 4153, 4263. Assign flows 4, 2, 1 to their steps. Outgoing minus incoming flow gives a column with weights 4, −2, −1, −1 on the four successive labels. The six columns form a matrix V of rank five on child labels 1 through 6. Its image is the same as that of C with the two silent rows removed. Its kernel has generator

    σ = (1, −1, −1, 1, 1, −1).

**Cube circulation.** The six children also label the six faces of the dual cube, with normals on the three signed axes. Interpret a child vector w as face potentials. Give each cube edge the difference of the potentials of the two adjacent faces in a consistent orientation. This implements the oriented face boundary matrix J. Each face boundary is closed, so the edge-to-vertex divergence D satisfies DJ=0. Only constant potentials vanish because the dual graph is connected. J therefore has rank five and is one-to-one on the zero-sum subspace. The cube cycle space has dimension 12−8+1=5, proving that every cube circulation is obtained **exactly once** from a zero-sum potential.

For reproducibility, orient edges from more solid lines to fewer. Order the adjacent face normals so their cross product points along the edge. With the same six cube paths as above, the BBP potentials give the unique coefficients (0,−1,4,1,−5,1) on the equal-flow path basis. The coefficients sum to zero. This identifies an actual linear map between the spaces. It does not assert that a static boundary difference is already a measured quantum current.

### When can a complete column be used?

For a fixed digit d, wait until the walk has sampled all eight starting vertices with that digit. The completion times for d=0 through 7 are

    311, 172, 219, 192, 141, 209, 159, 332.

At step 208 the completed columns have rank four. At 209 the fifth arrives. The same threshold holds if known zero entries require no visit. With signed coefficients the available columns 1,3,4,5,6 already synthesize four times the BBP weights using coefficients 5,−6,5,3,6. With nonnegative exposure, digit 7 is compulsory and its column finishes at 332. This is a protocol for full-column observations. Other reconstruction protocols may use prior structure or partial observations earlier.

## 4. The missing measurement

If λ contains the six route amplitudes, the vertex observation w=Vλ loses exactly the component along σ. The same sign appears in the GFD chain. Feed the paired word of each route's first edge to three successive ports. The six settings are 012, 102, 021, 120, 201 and 210. Run the same signed transfer in each four-cell trial. Let r(t) be the complex coefficient of the local base profile C₂ at the far end for 012.

Symmetry gives rⱼ(t)=σⱼr(t) throughout linear evolution. At a common measurement time with r(t) nonzero, the phase-referenced combination gives

    m = Σⱼ λⱼ rⱼ(t) / r(t) = σᵀλ.

This row completes the observation. The matrix formed by V and σᵀ has rank six, with a six-row minor of magnitude 192. For complex weights the reconstruction is

    λ = (VᵀV + σσᵀ)⁻¹ (Vᵀw + σm).

At t=4 the reference magnitude was 0.0009859572 in model units. Across 256 complex input vectors the largest recovery error was 1.43 × 10⁻¹⁵ or less. The experiment assumes independent trials and a common phase reference. A small reference increases sensitivity to measurement noise.

| Input | Vertex weights | Signed ratio | Relative power |
|---|---|---:|---:|
| 1456 alone | BBP | −1 | 1 |
| 1456 plus σ | BBP | 5 | 25 |
| 1456 plus σ/3 | BBP | 1 | 1 |

Thus even the vertex weights **and** endpoint power together fail to distinguish the first and third inputs. A signed or complex measurement distinguishes them. This is a proposed measurement on separately controlled trials. No single cell was assumed to compute the matrix inverse.

## 5. What selects π?

Run the same digit sequence simultaneously from all eight possible initial vertices. For digit histogram g, the signed output by current vertex is Cg. In vertex order 0 through 7 the first 332 fractional digits give

    counts       (43, 48, 35, 37, 45, 47, 40, 37)
    output       ( 0, 21,  1,  5, −6,−16, −5,  0)
    BBP target   ( 0,  4,  0,  0, −2, −1, −1,  0).

No nonzero output proportional to the BBP target occurs at any prefix through 332 in this test. A designed histogram (0,11,0,0,5,9,6,6) produces four times the target. The digits of π supply addresses, and selecting weights is a separate problem. Equal exposure erases all signed sums.

There is a stronger conditional selection rule. Write the digit as 4z+2y+x. Suppose its weight is a sum of a function of the top and middle lines and a function of the middle and bottom lines. Then

    w(3) = −g(2) + g(3) + g(6) − g(7) = 0.

The middle line is fixed in these four arguments. The cross-difference tests direct dependence between the two outside lines. Of the two increasing dual paths, 1456 has zero at slot 3 and 1236 does not. Thus **adjacent-line dependence selects 1456 within this route family** without asking for the numerical value of π. Removing the increasing-label requirement also admits 2465. The physical origin of the adjacency assumption is open. [All 36 admissible chain tests and the proof](EXPOSURE.md).

## 6. What the engine can and cannot prepare

**The two hidden directions depend on the observation.** Seven oriented binary planes separate into four exterior and three interior planes. The four exterior planes cover exactly the 24 Pascal records. Two directions escape both the shared-zone and Walsh observations. Only one of those stays hidden from the parent variables of an equal-chamber cell. The other, orthogonalized against the first, gives 8.61% parent power at t=1. The second all-time hidden engine direction requires an interior plane. [Exact orbit calculation](ORBIT_ENGINE.md).

**An endpoint with one entrance cannot load the original pure BBP launch.** It misses 9/13 of the power of the local signed energy-5 mode. For an initially empty endpoint the squared overlap with the normalized three-mode target has upper bound 25/26. The best phase observed in a finite-time chain scan still failed the other modal requirements. [Four-cell phase test](CHAIN_PHASE.md).

**Three independently driven resolved ports do suffice in the linear model.** All 15 nonempty subsets of ports were tested. The reachable dimensions are 126, 130, 132 and 132 for one through four ports. With one or two ports, a corrected energy-5 profile and the average of all four face currents after disconnection recover the normalized clock. The largest numerical discrepancy was below 2.27 × 10⁻¹⁴. These tests allow independent complex controls, with no bound on required driving effort. [Port reachability and detector test](PORT_READ.md).

The next physical question is whether the existing unconstrained neighbour dynamics can produce the required phases and the adjacent-line response without externally programming the weights. Three fully controlled entrances provide a reference for that experiment. Autonomous preparation, a physical source of attenuation and a historical encoding of π are all unestablished.

## Reproduction

Six agents worked in two linked groups. The source, digit and phase calculations supplied the tests for the chain, orbit and port audits. This synthesis adds the face-cycle replay, the cube boundary map, the step-209 test and the joint signed reconstruction. The release contains the logs and the 332-row CSV.

    python -B bundle.py
    python -B vertex_read.py --csv walk.csv
    python -B vertex_browser_test.py

The six supporting scripts are seven_read.py, octal_traffic.py, chain_phase.py, exposure.py, port_read.py and orbit_engine.py. Use Python, NumPy, SciPy, SymPy, mpmath and Node.js. The browser test also uses Playwright and Chromium. The archived analyzers were replayed separately with their digit provider replaced by the locally certified prefix from core_clock.js. The current study reran all seven new research scripts and the new desktop and mobile browser checks. The existing solver and its historical verification remain available in the source package.
