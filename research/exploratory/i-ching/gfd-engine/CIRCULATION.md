# A current invisible to all parent amplitudes

## Two experimentally distinct states with identical parent histories

Take the isolated [Study 19 cell](MODEL.md), with 132 amplitudes and g = ω = 0. Write Π₅ for the **orthogonal spectral projector** of H at energy 5. The exact rank is six. The entire eigenspace satisfies E†Π₅ = 0. Here E is the child embedding in the [memory derivation](MEMORY.md).

The engine finds a basis of the nullspace of H − 5I, orthonormalizes it and projects two real tile vectors on the oriented TIME loop. Use the refined tile digits face, channel and child.

    x = Π₅ e(B012),   y = Π₅ e(B003)
    ψ± = (x ± i y) / √(35/192).

Both states have norm one. Since Hψ± = 5ψ± their trajectories are just exp(−5it)ψ±. All densities are stationary. Each trajectory has zero parent amplitudes for every time. The relative ± phase is the input that distinguishes the states.

Use the TetB face-zero orientation of [the engine loop](MODEL.md). The current from i to j is −2Hᵢⱼ Im(conj(ψᵢ)ψⱼ). Rational arithmetic with the independently assembled GFD64 matrix gives

    ‖x‖² + ‖y‖² = 35/192
    −2 Σ_loop Hᵢⱼ (xᵢyⱼ − yᵢxⱼ) = 7/384
    J(ψ±) = ±(7/384)/(35/192) = ±1/10.

A single real projected column has zero current. Stationarity gives zero net divergence at every site. The oriented sum along one loop need not vanish. This does not require an applied link field.

**An identifiability limit follows.** Any rule whose only input is the parent history must return the same value for both states. It therefore cannot reconstruct this current, even with arbitrarily long history. To predict this observable, retain suitable hidden coordinates or supply their initial conditions and evolution. A parent propagator may be exact on its own observables and still miss this distinction.

**Why orientation needs a preparation in this test.** For any real initial state on a finite real symmetric linear Hamiltonian, each real spectral projector gives a real vector. Terms joining different energies average to zero as the observation time tends to infinity. Within an energy eigenspace the projected vector is real up to a common phase, so its bond currents are zero. This proves zero long-time mean for those inputs. Degeneracy and a complex relative phase allow our stationary example. This proof makes no claim about nonlinear evolution or externally imposed complex links.

## Open the interface

Load **Experiments → Persistent current**. The second case uses the same positive orientation with an empty neighbor, port 0 and unit coupling. The uniform port annihilates the tile sums exactly and therefore preserves the isolated trajectory. The resolved [unfolded port](UNFOLDING.md) acts on tile differences. In the sampled interval from 0 to 12, step 0.1, the receiving cell reaches **21.914%** of total power. Across both cells the total power visible to the parent read peaks at only **0.832%**. These maxima need not occur at the same time.

Use the replacement button in the experiment to replay the prepared state in the 3D session at time 1. This replaces the current session, so save it first if needed. Alternatively choose **Hidden current** in the ordinary preparation list. Change Cell arrangement and Interface law to compare. The CLI accepts `{"mode":"fine","count":2,"seed":"hidden","interface":"resolved"}` as the config in a simulation request.

## Where the I Ching and Chinese Pascal triangle enter

The [GFD I Ching and Pascal synthesis](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis) and [Study 20](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/pascal-selection) give an independent preparation and address check. These are mathematical conventions of this research. They do not establish a historical physical interpretation of the hexagrams.

1. Take the lower and upper three lines, each read bottom first. Encode a solid line by 1 and a broken line by 0. Read the two bit strings as integers a,b from 0 to 7, preserving leading zeros in the display. Paired bits form three base-four digits w = (c,u,k), with the lower bit string supplying the high bit of each digit. Recover the physical face f = c XOR u XOR k. The corresponding tile is (f,c,u).
2. Count solid lines across the 64 patterns. The counts are 1, 6, 15, 20, 15, 6, 1, row six of the Chinese Pascal or Yang Hui triangle. For each address count odd coefficients at (a,b), (7−a,b), (a,7−b), (7−a,7−b), taking entries outside the triangle to be zero. A binomial coefficient is odd exactly when every set column bit is also set in the row. Each reflection tests the absence of one paired bit pattern. Thus the count is 4 minus the number of distinct digits in w.
3. Give positions of w weights 4, 2, 1 and accumulate each digit's exponent. Sequential binomial choices yield 7! divided by the product of the four exponent factorials. The maximum is 105 for the 24 distinct-digit words, exactly the one-hit addresses. The weight counts multiplicity. It is not a hopping coefficient.
4. On those 24 words take χ to be the permutation sign of (c,u,k,f), zero elsewhere. For each fixed f ≠ c there are two contributing values of u. Interchanging u and k reverses the sign. The normalized sum of each quartet is therefore zero. This proves E†χ = 0 in the tile sector. The opposite-chamber state (χ,−χ,0) also has isolated energy 5 but is real and has zero stationary current. The current preparation uses different columns of that eigenspace.

In **I Ching & Pascal**, toggle any of the six lines and inspect the four parity positions. For example 011 / 101 gives word 123, tile 012, coefficient 105 and sign −1. The JSON export includes all 64 addresses. The CSV contains the plotted counts grouped by number of solid lines. The linked **Child memory → Pair · signed child input** case uses this sign pattern. It tests the initial-detail term even when every parent amplitude starts at zero.

## Exact link between the Pascal sign and the stationary currents

There is a stronger statement than the vanishing current of a single real input. Write V for a real 132 × 6 basis of the isolated energy-5 space. For each of the eight oriented face loops form the real antisymmetric matrix R with Rᵢⱼ = −2Hᵢⱼ and Rⱼᵢ = 2Hᵢⱼ on every directed edge i → j. The current of V(a + ib) is aᵀ(VᵀRV)b. The same construction applies to both chambers and all four XOR-translated faces.

The independent audit gives the following **exact rational ranks**.

| Matrix | Size | Rank | Nullity |
|---|---:|---:|---:|
| Each VᵀRV | 6 × 6 | 4 | 2 |
| All eight stacked vertically | 48 × 6 | 5 | 1 |

Let s = (χ,−χ,0). Direct multiplication gives Hs = 5s and sᵀRV = 0 for all eight loops. Since s is nonzero, **the common kernel is precisely the line spanned by the opposite signed Pascal pattern**, expressed in this basis. Even a relative phase of π/2 between s and any other real energy-5 mode contributes zero to all eight readings. Every other real direction in that eigenspace has at least one quadrature partner and loop for which the current is nonzero.

This identifies the signed direction intrinsically given the isolated Hamiltonian, eigenspace and loop family. It does not imply vanishing current on each individual edge, vanishing transient cross terms with other energies, or a permanent decoupling across the resolved interface.

## Audit

`memory_audit.py` computes a rational nullspace V using SymPy and forms Π₅ = V(VᵀV)⁻¹Vᵀ. It checks all six basis vectors, both projected columns and the two rational identities. It compares the opened-pair current at every sampled time with direct diagonalization from independent port areas. It also checks the native seed and snapshot reload. The address test compares every word, line pattern, coefficient and sign to the [archived atlas](reference/gfd64/atlas.csv). Supplying the upstream checkout also compares all reflected counts and runs the original synthesis test.
