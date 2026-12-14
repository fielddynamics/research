# Counting a Tetrix from one end to the other

[Diagram](Tetrix-steps.pdf) · [All centers](centers.csv) · [Tip-first steps](steps.csv) · [Intermediate fills](intermediate.csv) · [Python verification](verify.py)

A fourth subdivision creates 64 new octahedral voids, one inside each level-three parent tetrahedron. This study places a binary value on each of those 64 parents, located at its void center. The 21 larger voids from previous subdivisions supply the hierarchy. No physical particle is assumed to live inside a geometric hole.

**Main result.** For a strictly height-ordered fill, the middle Hadamard signal vanishes at exactly one intermediate inventory. Starting from the tip gives 16 occupied centers. Starting at the opposite triangular face gives 48. The conclusion survives arbitrary choices within tied layers.

## 1. What determines a step?

Use corner vectors V₀ = (+++), V₁ = (+−−), V₂ = (−+−), V₃ = (−−+). A center has address w = (i,j,l) and coordinates (4Vᵢ + 2Vⱼ + Vₗ)/8. Each word labels the center of its parent and of the octahedron removed from that parent. With tip 000 as the starting end, heights in layer units are

    h = 4[i≠0] + 2[j≠0] + [l≠0].

Indeed 8 times the coordinate sum is 21−4h. With the hexagram convention wᵣ = 2aᵣ+bᵣ, h is the bitwise OR of the two trigrams a and b. Quaternary Hamming distance from 000 is the number of set bits of h. Each set bit has three possible nonzero letters, giving 3^popcount(h) centers per layer. The [repository's layer count](https://github.com/fielddynamics/research/blob/main/research/isobar-contrast/PACKING_RESONANCE.md) already gives this distribution.

On the graph joining level-three parents that touch at a vertex, h also equals shortest-path distance from 000. The verifier constructs the graph from actual coordinates, checks all 126 edges against the earlier atlas when available and runs breadth-first search from all four tips. These edges describe parent contacts. They do not assert direct contact between the void interiors.

Hamming distance alone is insufficient. For example 001, 010 and 100 have heights 1, 2 and 4 and each differs from 000 in one digit. A nonzero word has popcount(h) Hamming neighbors strictly below it, but just one lower parent contact in this graph. Height and Hamming weight give distinct physical hypotheses.

| Height from tip | Hamming | New centers | Tip-first total | New rotation triplets | Scale weight |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 | 0 | fixed point |
| 1 | 1 | 3 | 4 | 1 | 1 |
| 2 | 1 | 3 | 7 | 1 | s |
| 3 | 2 | 9 | 16 | 3 | s |
| 4 | 1 | 3 | 19 | 1 | 1 |
| 5 | 2 | 9 | 28 | 3 | 1 |
| 6 | 2 | 9 | 37 | 3 | 1 |
| 7 | 3 | 27 | 64 | 9 | 1 |

## 2. A polynomial that records the layer

Simultaneously cycle the nonzero digits 1 → 3 → 2 → 1. This is a 120° rotation about the chosen axis. The tip is fixed, and all other words form triples at equal height. Introduce z for height and u for Hamming distance. Assign the middle scale weight s, in the same order of scales as the coupling polynomial.

    P(z,u;s) = uz + s uz²(1 + 3uz) + uz⁴(1 + 3uz)(1 + 3uz²).

Proof. The leading nonzero digit has height weight 1, 2 or 4. Rotate it to a chosen nonzero label to select one representative per orbit. Each lower digit is zero or one of three nonzero choices. Multiply the factors for these lower digits. This gives the three summands above. Consequently

    P(z,1;s) = z + s(z² + 3z³) + z⁴ + 3z⁵ + 3z⁶ + 9z⁷
    P(1,1;s) = 1 + 4s + 16.
    1 + 3P(z,u;1) = (1 + 3uz)(1 + 3uz²)(1 + 3uz⁴).

The last equation counts centers, including the fixed tip. The 1 in the coupling trace counts a triplet of contrasts. It must not be double-counted as that fixed tip. The new variables retain information lost on setting z = u = 1. The original f(4,s) alone cannot specify the eight layers or a unique itinerary. Even if only whole rotation triples enter at a time, height permits 3!³ × 9! = 78,382,080 orders.

## 3. Why the same grouping occurs in the previous return operator

Let M be the four-by-four all-ones matrix divided by four. Write D₂ = I₄ ⊗ (I₄−M) ⊗ M for the middle detail projector on 64 inputs. The previously constructed relative pulse echo is E = I−2D₂. The interpolating read is A_s = I+(s−1)D₂.

Let W be the threefold normalized four-point Walsh transform with the output digit order reversed. Walsh takes a uniform average M to the projector onto the zero frequency. Consequently W D₂ Wᵀ selects the frequencies whose reversed labels have first digit zero and second digit nonzero, exactly heights 2 and 3. Thus W A_s Wᵀ has diagonal weight s there and 1 elsewhere. This can be checked entry by entry, and the verifier does so with integer matrices.

Take Q to be the average over the three rotations with the global common direction removed. The Walsh basis change carries this to rotation averaging with the zero frequency removed. Every remaining rotation triple gives one invariant direction. The signed trace on frequencies of height at most t is the sum of coefficients of P(z,1;s) through z^t. All eight cuts and all three s values pass. The Hamming adjacency also diagonalizes in W, with eigenvalue 9−4k at Hamming weight k.

**Basis matters.** A frequency label and a physical center can share a word while having different roles. Filling physical positions does not generally illuminate just the corresponding Walsh frequencies. The next test acts on physical occupation vectors directly. For example the first four tip-first centers have middle power 3 despite belonging to heights 0 and 1.

## 4. A unique intermediate zero in physical space

For a binary snapshot x, let nᵢⱼ be the number of occupied siblings with the first two digits fixed. Write mᵢ for the mean of the four nᵢⱼ at fixed i. Applying the two averages in D₂ gives

    (D₂x)ᵢⱼₗ = (nᵢⱼ − mᵢ)/4
    ||D₂x||² = (1/4) Σᵢⱼ (nᵢⱼ − mᵢ)².

The middle signal vanishes precisely when the four sibling counts agree inside every large region. Equivalently Ex = x. This test uses amplitudes and has no energy units.

**Proof for any ordering within each layer.** In each first-digit region, the four addresses with second digit zero occupy the lower two local layers, and the other twelve occupy the upper two. Here the four lower addresses vary in their last digit. Before the lower group fills, the other groups are empty. Once the lower group fills, its count stays at four. Equal counts within that region are therefore possible only when it is empty or full.

The region with first digit zero occupies heights 0 to 3. The other three regions all occupy heights 4 to 7. Once one of these three regions is full, the others must already have points from lower layers. They cannot be empty. Thus all must be full for the middle signal to vanish. The only tip-first zero inventories are 0, 16 and 64. Complementing a tip-first cut gives every permitted reverse cut. Since D₂ annihilates a constant, the face-first zeros are 0, 48 and 64. The script checks the possible count intervals at every cut independently of this argument.

If ordering is by Hamming weight alone, the four sites 000,010,020,030 can fill first, giving another zero at 4. This is a direct way to distinguish the ordering assumptions.

## 5. The proposed 192 boundary

Starting from the broad face gives cumulative center counts 27, 36, 45, 48, 57, 60, 63, 64. The first four layers are exactly the three nonzero first-digit regions. If each occupied center represents four filled child positions, the intermediate zero occurs at 48 × 4 = 192, leaving the 16 × 4 = 64 positions of the tip region. The three large regions are corner tetrahedra. Calling the remaining one a time face or throat is a model choice.

This differs from reserving one slot locally in all 64 quartets. In a four-child binary inventory at total 192, the large-region hypothesis predicts 48 quartet totals of four and 16 of zero. The distributed hypothesis predicts 64 totals of three. On the full 256 child positions the finest squared contrast is Σ n(4−n)/4, hence 0 for the first arrangement and 48 for the second. Both can have a silent middle signal on the parent totals. The finest differences distinguish them.

Neither 192 nor 16 has been identified with a nuclear mass number by this calculation. Mapping a quartet to nucleons, choosing an axis, and relating contrast power to binding energy remain separate assumptions.

## Reproduction

Run `python -B verify.py` with Python 3.10+ and NumPy, then `python -B diagram.py` with Matplotlib. The earlier [hexagram coordinates](https://github.com/fielddynamics/research/tree/main/research/exploratory/i-ching/tetb-coordinates) and [recursive read](https://github.com/fielddynamics/research/tree/main/proofs/recursive-field-closure-response/) provide the conventions. Orbit IDs inside tied layers are labels only. The study uses no nuclear data.
