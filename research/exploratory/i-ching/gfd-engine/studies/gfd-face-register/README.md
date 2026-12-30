# Four faces and 64 GFD addresses

Run `python check.py` with Python 3 to rebuild `GFD-4-faces-64.csv`. Read lower_bits, upper_bits and Pascal_word as text to retain leading zeros. The integers face, channel and subchannel each run from 0 to 3. Face 0 is the TIME convention in this comparison. The slot number is a local index, 4 times channel plus subchannel.

## From paired lines to a face

Pair each lower trigram bit with the corresponding upper bit, in bottom-first order. The first bit of each pair has weight two. This gives three digits i,j,k. Assign (face, channel, subchannel) = (i XOR j XOR k, i, j). The inverse recovers k by XOR of the three output digits.

On the 24 distinct triples the face is the omitted vertex. The footprint centroid has barycentric weights (13,7,4)/24 on i,j,k. The first weight exceeds one half, placing the point in the corner child at i. Undo that child's affine map. The new weights (2,14,8)/24 put the point in the corner at j. Thus the centroid fixes both child labels. For the other 40 rows the XOR rule is a proposed reversible extension. The coordinates label tiles, without identifying their stored amplitudes with chamber variables.

## What cancels

The pointing sign changes for each central child, whose label equals the face. Each face has ten positive and six negative tiles. Its 16-dimensional pointing matrix Q has trace four. Thus 1 + trace(I + sQ) = 17 + 4s. Both members at each aperture contact have positive pointing, even though their permutation signs are opposite. A weight depending only on pointing and a common s cancels in their signed sum. A face-dependent phase can separate them. This calculation does not derive such a phase.

## Sources

- [Recursive Triforce, theorems 1–4 and 6](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/proofs/recursive-triforce-closure)
- [Study 21 footprint](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/tetrad-comparisons)
- [Input atlas](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/field-closure/05-closure/cube/atlas.csv)
