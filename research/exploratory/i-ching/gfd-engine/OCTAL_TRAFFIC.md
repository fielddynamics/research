# When octal carries matter to the signed chain

**Summing the signed chain signal by starting vertex produces a five-dimensional space under addition modulo 8 and a two-dimensional space under XOR.** The first spans exactly the zero-sum reads silent at Heaven and Earth. In particular the BBP row can be synthesized, but the actual first 332 octal digits of π fail to select it.

## One hexagram, one possible chain

Use the [π walk](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/PI_WALK_FWHT.md) beginning at vertex 3. At each step, a digit d moves vertex a to b=(a+d) mod 8. For comparison also try b=a XOR d. Pair corresponding bits of a and b, bottom line first, with port digit 2aᵢ+bᵢ. Let X(a,b) be the permutation sign of the three ports followed by their XOR. Repetition gives zero.

We consider an ensemble of separate, identically prepared [four-cell transfer experiments](CORE_TEAM.md). In each, measure the far-end C₂ projection at the same elapsed time. The [symmetry check](CHAIN_PHASE.md) gives X times one common complex response. Of the 64 records, 24 give three distinct ports and 12 use the same first and last port, with zero projection. The remaining 28 would backtrack immediately. We mask them to zero and do not claim a physical open chain for them. A chronological walk through successive digits is a schedule for selecting experiments. It does not establish a continuously evolving chain with switched couplings.

| Increment d | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Octal, valid open chain | 2 | 4 | 6 | 5 | 4 | 5 | 6 | 4 |
| Octal, signed | 0 | 4 | 4 | 2 | 4 | 2 | 4 | 4 |
| XOR, valid open chain | 2 | 4 | 8 | 4 | 4 | 8 | 4 | 2 |
| XOR, signed | 0 | 4 | 4 | 4 | 4 | 4 | 4 | 0 |

Every column contains equal numbers of each nonzero sign. For octal increments, the map (a,b) → (7−b,7−a) preserves the digit and reverses X. For XOR simply reverse the endpoints. Hence every function solely of the digit is orthogonal to X under the uniform pair measure. Keeping only the summed **power** distinguishes the two address rules. At digit 7 and all eight starts, the octal sum is four times the template power, while the XOR sum is zero.

The Walsh spectrum makes the distinction visible. With H[k,a]=(−1)^popcount(k AND a), H X H has six nonzero coefficients. The entries at (3,5), (5,6), (6,3) are −16 and the reverse entries are +16. All six are disjoint from the 16 nonzero entries of H D H for D(a,b)=(b−a) mod 8. The arithmetic digit decoder and the signed chain observe different directions.

## Keep the starting vertex

Let C(a,d)=X(a,(a+d) mod 8). A digit exposure vector g applied equally at every start gives y=Cg. Equivalently run the same schedule from each of eight initial vertices and pool by the vertex immediately before each transition. Every prefix translates the eight starts bijectively, so g is just the digit histogram. Use vertex order 0 through 7 throughout.

Both TIME rows vanish, and all columns sum to zero. The submatrix with row and column labels 1 through 5 has determinant 4. This proves rank 5 and identifies the image with **every** TIME-silent zero-sum read, the same space spanned by the [six dual route divergences](SEVEN_READ.md). The nullspace consists of arbitrary offsets on each of three disjoint digit sets, {0}, {2,4,6}, {1,3,5,7}. Each corresponding indicator is killed by C and they span by dimension. The parity classes arise because, at fixed start, summing over either parity of endpoint gives zero.

For the XOR table, complementing the start complements both endpoints and preserves X. Thus output coordinates coincide on each complementary pair, making BBP impossible. The resulting three independent child-pair slots obey one zero-sum constraint, and two columns are independent. Its rank is 2.

### An integer constraint on BBP synthesis

Let b=(0,4,0,0,−2,−1,−1,0), in vertex order. For any integer exposure vector the identity

    y₁ + 2y₂ + y₃ − y₅ = 4(g₁ − g₇)

forces divisibility by 4. This congruence is also sufficient among integer TIME-silent zero-sum vectors. The submatrix determinant gives an index-four sublattice after dropping the redundant sixth child, and the congruence alone also has index four. For b the left side is 5, so the least positive integer multiple is 4b. The unique componentwise smallest nonnegative exposure realizing it is

    g = (0,11,0,0,5,9,6,6).

Multiplication verifies the result. Each of the three kernel classes has a zero at that minimum, so no other nonnegative solution lowers any coordinate. Each class also has pairwise distinct entries, so even signed solutions need five active digits. This is an engineered 37-step histogram. **The ability to encode the BBP vector does not predict its occurrence.**

For the first 332 octal digits after the point, the histogram is (43,48,35,37,45,47,40,37). The eight-start output is (0,21,1,5,−6,−16,−5,0). Sorting or reversing those digits preserves this output exactly. In a single walk from vertex 3, summing all signs with multiplicity gives 8 in the original order, 17 reversed and 3 sorted. These controls distinguish order-sensitive data from digit exposure. They do not imply special statistical properties of π.

## What information about the previous vertex is necessary?

Encode a before seeing d, and require a decoder that returns the exact X for any d. The minimum number of labels is the number of distinct rows of the response table. Octal needs **seven** because 0 and 7 have identical zero rows and all six children differ. XOR needs four, one per antipodal pair.

With a promise that X is nonzero, two starts conflict only when some common digit yields opposite signs. Among the six children the octal conflict graph is complete except for the pair (1,6), requiring five labels. The XOR graph is complete except for the three complementary pairs, requiring three. For a streaming device tracking arbitrary digit strings, even 0 and 7 must be separated in octal. Digit 1 moves them to 1 and 0, whose responses to digit 1 differ. Thus all eight states are necessary and sufficient. The XOR complement classes remain closed under the update, so four suffice. These are mathematical memory counts for this specified task.

Run `python -B octal_traffic.py` to reproduce the table, memory tests, lattice calculation and engine digit controls.
