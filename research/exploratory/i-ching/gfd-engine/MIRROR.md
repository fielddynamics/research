# Can a cell distinguish the two balanced paths?

**Yes, with a specified circulation read.** Run `python -B mirror_test.py` to check the identities with integer matrices and replay 24 preparations in the JavaScript engine. The experiment uses one isolated linear cell, with three occupied tiles per chamber.

## Counting and orientation

Use the bit order in [the line study](LINE_ORBITS.md). An antipodal pair of trigrams labels one **unsigned** axis. Set u₄ = u₃ = x, u₂ = u₅ = y, u₁ = u₆ = z, and u₀ = u₇ = 0. The 64 signs satisfy

    χ(a,b) = −(1,1,1) · (uₐ × uᵦ).

Complementing one trigram acts by two disjoint swaps on the four digit values, preserving χ. A signed octahedral axis therefore needs a compensating sign for each complemented argument. On singleton bits the formula follows by checking (4,2), cycling positions and swapping the two arguments.

Choose four strictly increasing values from 1 through 6, two of each bit parity. Require all three successive pairs to have a common nonzero χ. The exhaustive list has two entries.

| Path | Paired digit words | Tile indices | χ |
|---|---|---|---|
| 1456 | 102, 301, 312 | 52, 44, 13 | −1 |
| 1236 | 012, 031, 132 | 49, 35, 7 | +1 |

Swapping the bottom and middle line positions in both trigrams exchanges these paths and preserves every missing face. The paths describe simultaneous preparations. The three successive pairs need not be time steps of the Hamiltonian.

## A current sensitive to the swap

Place the three real amplitudes a,b,c at the listed tiles of both chambers. Either relative chamber sign works. Normalize by √(2S) where S = a² + b² + c² > 0. In each chamber the four initial derivatives of the engine's oriented ring currents are

    J′(0) = −χ · 3(c², 0, b², a²) / S.

This holds for every permutation of the three line positions, with χ computed after permutation. For a direct check let X contain the three unnormalized two-chamber launches as columns, A = 2H, and R be the real skew matrix defining the engine loop J = xᵀ R y. Real launch implies y′(0) = −Hx. For M = −Xᵀ R A X the code verifies M + Mᵀ = −24χ times the diagonal indicator of the columns belonging to that face. All mixed terms cancel.

With (4,2,1) the result is ±(1,0,4,16)/7. With (1,1,1) it is ±(1,0,1,1). Positive summed slope selects 1456 in the specified frame, independently of these weights. Reversing every loop interchanges the outcomes. A preparation rule favoring that sign remains to be explained. Projecting real launches to the [folded subspace](FOLDED.md) removes the slope, as Gᵀ R A G is skew on each face.

For equal chambers and weights (4,2,1), the first three energy moments are (42,756,−436)/42 versus (42,756,−484)/42. The resolved parent power starts at 1/4 and the coefficients of t² are 19/21 versus 16/21. Equal weights instead give 7/6 for both coefficients. The script checks these Taylor terms and compares initial currents and parent power to a step of size 0.0001.

## Can free propagation implement the four-line return?

For each of the six signed TIME words, retaining only signed intermediate words and alternating lower and upper flips returns to TIME after four changes by R(a,b) = (b,a XOR b). Three such circuits restore the input. This R is the digit permutation (1 3 2), independent of the loop matrix above.

The same permutation applied to both chambers and corresponding origin axes commutes with H. Consequently U(t) = exp(−itH) compressed to the three orthogonal tiles of such an orbit is circulant. It is also symmetric because H is real symmetric. Its diagonal is a common α and all off-diagonal entries are a common β. Compression of a unitary is contractive, so |α + 2β| and |α − β| are at most 1. Subtraction gives |β| ≤ 2/3. Thus **both return directions have equal transition power, at most 4/9**, even allowing leakage outside the three tiles. The argument also holds for identical normalized chamber combinations at all three addresses. Implementing a deterministic oriented return requires more than waiting in the isolated linear cell. Adaptive selection of surviving line changes supplies such an extra operation.
