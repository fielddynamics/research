# The last unseen triangle

*GFD Study 32 · Octal π, the 64 hexagrams and the octahedral core*

At step 40, a current could travel around **Wind → Fire → Lake → Wind** without changing any measurement made so far. At step 41, the walk reads Wind → Fire. This removes the last ambiguity in a fixed, divergence-free flow. A changing field presents a different problem. Even after visiting every bond, sequential samples can give the wrong sign.

Open **GFD-Octal-Walk.html** and jump to 99. Switch from Evolving field to Frozen snapshot. The green trace uses all bonds at one instant. The dashed orange trace stores one reading per bond. The launch shown above the graph is a separate experiment at the selected address.

## How a hexagram becomes a measurement

Following the research convention in [Vertex Read](VERTEX_READ.md), start at 3. Read the fractional digits of π = 3.1103755242102643… in base eight. Given digit d, move from a to b = (a + d) mod 8. For example the first four moves are 3 → 4 → 5 → 5 → 0. A zero digit still records a hexagram. The lower trigram is a and the upper trigram is b. Lines in each are read bottom first with weights 4, 2, 1. This is a modern encoding, with no historical claim about the intent of the I Ching.

Pair corresponding bits as 2aᵢ + bᵢ to form the word (c,u,k). Set f = c XOR u XOR k. This gives tile (f,c,u), one of four faces with sixteen subchannels each. The sign χ is the permutation sign of (c,u,k,f), zero for a repeat.

For each address, count odd Chinese Pascal triangle entries at rows a and 7−a crossed with columns b and 7−b. Entries beyond a row are zero. Exactly 24 addresses have one hit. They are exactly the distinct words with maximum multinomial weight 7!/(4!2!1!) = 105. Assign the six axial sites (+X,+Y,+Z,−X,−Y,−Z) the labels (4,2,1,3,5,6). The same 24 addresses are the two directions of each of twelve octahedral bonds. The other 40 still address surface tiles. This correspondence is checked exhaustively against the existing Pascal atlas.

## Three meanings of a complete read

| Step | Hexagrams | Bonds | Directions | First event |
|---:|---:|---:|---:|---|
| 15 | 15 | 6 | 7 | All eight trigrams visited |
| 40 | 27 | 7 | 11 | One independent loop remains hidden |
| 41 | 28 | 8 | 12 | Seven independent cycle components distinguishable |
| 99 | 46 | 12 | 20 | Water → Wind, word 031, tile A203, χ = +1 |
| 209 | 61 | 12 | 23 | Only Wind → Water missing among the 24 |
| 311 | 63 | 12 | 23 | All 40 unsigned addresses visited |
| 332 | 64 | 12 | 24 | Wind → Water, word 032, tile A103, χ = −1 |

The octahedron has 12 − 6 + 1 = 7 independent cycles. Two candidate flows with the same divergence and measurements differ by a circulation on the unseen bonds. At step 40 the unseen bonds are 1–5, 2–3, 3–5, 5–6 and 3–6. Adding a unit loop 3 → 5 → 6 → 3 changes the signed observable below by −3. At step 41 removing 3–5 leaves a forest. Solve the unknown flows successively at leaves by conservation. No free loop remains. This proves the threshold, including for the signed observable. The viewer reports rank, while the orange trace simply holds readings without solving for missing values.

This proof assumes a single fixed field with known divergence, for example a divergence-free cycle projection. Raw core currents may exchange power with the surface. If arbitrary bond values are allowed, direct coverage takes 99 steps. The reverse address arrives 233 steps later. Reversing a bond negates its instantaneous current. It need not give the negative of a sample taken 233 steps earlier.

## What the signed address detects

Let q be the complex six-site amplitude. With bond weight −1/2 the engine current from i to j is Im(conj(qᵢ) qⱼ). Define L as the sum over the twelve bonds, each counted once with its χ sign. Equivalently, orient every sign combination of Y → X, Z → Y and X → Z positively. With Eₓ, Eᵧ, E𝓏 the means of each opposite pair,

    L = 4 Im(conj(Eᵧ) Eₓ + conj(E𝓏) Eᵧ + conj(Eₓ) E𝓏).

In the axial order above, L = Re(q)ᵀ C Im(q) where C consists of four identical 3 × 3 blocks R,

    R = [ 0 -1  1 ]
        [ 1  0 -1 ]
        [-1  1  0 ].

Let X contain the signed Cartesian unit vectors as rows, U = [1/√6, X/√2] with a constant first column, and Q = I − UUᵀ. Then QCQ = C and rank(Q) = 2. Thus L measures signed phase area in the two modes outside the original 3+1 projection. A zero can coexist with circulation in other components. With empty initial core, the plain octahedral model drives only U and keeps L zero. Study 31's experimental corner coupling adds QJ, where J records corner incidence, and opens this channel.

### Prediction for a single tile

For an impulse of amplitude A on one tile, otherwise empty, the contact-free linear corner model gives

    L(t) = −(4/9) |A|² χ t⁷ + O(t⁹).

This is a short-time result in model units. The seventh power counts the first surviving order in time. It supplies no factor of 7π. The scan digits never enter the Hamiltonian.

To check the coefficient, use surface, Uᵀq and Qq coordinates. With S and W the Study 31 surface and origin blocks and D = QJ, the linear matrix is

    H = [ S   Wᵀ                  Dᵀ ]
        [ W   diag(−1,1,1,1)     0  ]
        [ D   0                   2I ].

For unit launch A012, χ = −1. Write mⱼ for the last six entries of Hʲ applied to the launch vector. The first two vanish. The next four are two copies each of the following triples.

    m₂ = (2,2,−4)/3
    m₃ = −4m₂
    m₄ = (38,36,−74)
    m₅ = (−824,−824,1648)/3

The order-five term vanishes by collinearity. At order seven, m₂ᵀ C m₅ / 240 + m₄ᵀ C m₃ / 144 = 4/9. Even powers vanish by complex conjugation under time reversal. The integer calculation uses 6H and checks all 48 signed launches across both chambers.

For the other 80 launches two unused tetrahedral labels can be exchanged while fixing the input. This odd permutation reverses L. Indeed, relabeling the tetrahedron permutes the three opposite edge pairs with the same parity, and flipping an axial sign leaves its pair mean unchanged. The symmetric single-cell equations respect this relabeling, forcing zero. Distinct words lie in one orbit within each chamber, so their curves agree up to sign. A later reversal in time is possible.

The numerical audit ran 64 tiles × 2 chambers × 2 models × 2 contact settings, with amplitude 0.75 at t = 0.5. Each corner run over 64 addresses gave 24 nonzero L values above 10⁻⁹. Each plain octahedral run gave zero such values. The nonlinear checks at g = 1 test the pattern at this time. The coefficient proof uses g = 0.

## The snapshot experiment

One A012 launch in the nonlinear corner model evolves by 0.01 model units per digit. A signed address updates one stored bond. Other addresses leave the memory unchanged. Unread values start at zero. The same schedule separately reads a frozen t = 0.5 field.

| Step | Simultaneous L | Latest per bond |
|---:|---:|---:|
| 99 | −0.0000499203 | +0.00237607 |
| 332 | +0.00553926 | +0.00404541 |

For the frozen field both readings equal +0.0002812433 from step 99 onward. For the evolving field even the sign can differ. Halving the time step reproduces simultaneous readings at common times within 10⁻¹⁰ over the matched interval. A useful next experiment is to time-stamp each bond and predict its value at a common time using only observed data. Compare that estimate against the full engine state on held-out launches.

## Is π optimal?

| Route | Rank 7 | 12 bonds | 24 directions | 64 addresses |
|---|---:|---:|---:|---:|
| Octal π | 41 | 99 | 332 | 332 |
| Same digits reversed | 41 | 156 | 195 | 330 |
| Constructed circuit | 9 | 12 | 24 | 64 |
| Shuffled digits, median | 33 | 101 | 221 | 284 |
| Uniform independent digits, median | 32 | 100 | 222 | 290 |

The constructed route traverses every bond once, reverses the circuit, then uses a directed Euler circuit of the remaining 40 addresses. It reaches the counting lower bounds for the last three columns. The two random ensembles each used 20,000 walks of length 332, seed 32031, with incomplete times recorded as 333. Among shuffles, 48.785% covered every bond by 99 and 73.33% covered every address by 332. The shared endpoint at 332 was noticed after examining this prefix. It is descriptive. These tests give no evidence that π minimizes coverage time or that the native dynamics generate this schedule. The circulation law holds independently of which address gets read next.

## Reproduction

Run from the extracted source directory with Python, NumPy, SciPy and Node.js. The browser check also uses Playwright with Chromium.

    python -B bundle.py
    python -B pascal32.py --check
    node walk32_test.js
    python -B walk32_browser_test.py

The Python check brackets π with rational arctangent sums and tests ranks by linear algebra. Node independently compares the BBP digits and counts cycles in the unseen graph. The scan32 folder contains the three scans and all 512 launches. Use the --write option on the Node test to regenerate those CSVs. See [Study 31](CORE31.md), [transfer](TRANSFER31.md) and [octal traffic](OCTAL_TRAFFIC.md) for the underlying model and earlier controls.
