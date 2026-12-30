# The contact radius and the signed current

There is a geometric identity behind the two occurrences of **3/8** in the isolated cell. Two physical bonds select endpoints whose midpoint is the buried Pascal contact. The current response and its image under a half-period of the relative phase on a two-mode subspace have the same Gram matrix as those endpoints. Their symmetric and antisymmetric parts have squared lengths **3/8 and 1/8**. This comparison fixes the scale on both sides independently.

The identity uses the native hopping coefficients, the specified oriented loops and a choice of two visible modes. It does not imply a universal current bound or identify spatial distance with current in physical units.

## One pair of records gives two endpoints

Use the [Study 19 mesh](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer/refine.py) and the [GFD64 atlas](reference/gfd64/atlas.csv). The tetrahedron vertices vᵢ have Gram matrix 4I − J. A **flag** is an ordered permutation (i,j,k,f) of the four labels. The [Pascal sign](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/pascal-selection/selection.py) of the three-digit word ijk is its permutation parity with f appended. The corresponding tile is (f,i,j). Its partner is (k,i,j).

In the recursive construction, the word ijk followed by n−3 copies of f has position

    pₙ = vᵢ/2 + vⱼ/4 + vₖ/8 + (1/8 − 2⁻ⁿ)v_f
       = Pᵢⱼ − 2⁻ⁿ v_f,        Pᵢⱼ = (3vᵢ + vⱼ)/8.

Thus Pᵢⱼ is a limit. The depth-three position in the atlas still contains the last displacement. The sign partner has k and f interchanged. The original [contact table](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/tetb-transfer/contacts.csv) pairs these words.

In TetA the two lateral tiles have physical vertices {M,X,Y_f} and {M,X,Yₖ}. Direct midpoint subdivision gives

    M   = (vᵢ + vⱼ)/2,           X   = (3vᵢ + vⱼ)/4,
    Y_f = (vᵢ − v_f)/4,         Yₖ = (vᵢ − vₖ)/4.

The record tiles share the edge MX. For the preparations below, the active loop bond of (f,i,j) joins it to the base tile (f,f,k) along the edge M Y_f. Its partner uses M Yₖ. Thus the two active edges select Y_f and Yₖ as their noncommon endpoints. In TetB all physical vertices are negated, with the same formulas in chamber-local coordinates.

Because the four tips sum to zero, X = Y_f + Yₖ. The midpoint of the two selected endpoints and the midpoint of the segment from the origin to X therefore coincide. Write

    Pᵢⱼ = (Y_f + Yₖ)/2 = X/2,        Dᵢⱼ = (Y_f − Yₖ)/2 = (vₖ − v_f)/8.

Dᵢⱼ is parallel to the rescaled separation of the two recursive records. Both endpoints are perpendicular to vⱼ and have squared norm 1/2. Their dot product is 1/4. The triangle M Y_f Yₖ is equilateral with side 1/√2. Half-sum and half-difference are orthogonal, with squared lengths 3/8 and 1/8.

## Extract the response from the Hamiltonian

Take the isolated [linear GFD64 Hamiltonian](reference/gfd64/model.py) with g = ω = 0. Let w be +1 on TetA base children with f = channel and child ≠ f, and let d be +1 on the central base children with f = channel = child. Both are zero on other TetA tiles. Extend each with the opposite sign on TetB and zero on the origin. Set

    b = w − d,        c = w + 3d,       s = (χ,−χ,0),
    B = b/√32,        C = c/√96,        S = s/√48.

These three vectors are orthonormal after normalization. Their energies are 6, 2 and 5, respectively. Let V = span{B,C} over the reals. For each of the [eight loops](QUOTIENT.md) use the skew matrix Rₗ with entry −2Hₐᵦ on directed edge a → b. On a positive flag its active edge goes from base to record. A negative flag reverses both the edge and the sign of the record. In each chamber exactly six terms contribute 4 each, giving

    bᵀ Rₗ s = cᵀ Rₗ s = 24.

The unique vector L in V representing the mixed current functional x ↦ xᵀ Rₗ S is consequently the same on all eight loops,

    L = proj_V Rₗ S = √(3/8) B + √(1/8) C = w/√48.

Projection matters here. Components of Rₗ S outside V are not being compared to the contact. For a unit eigenmode x in V of energy e, launch (x ± S)/√2. The difference of the two currents at time t is (xᵀ L) sin((e−5)t). The energy-6 and energy-2 preparations have squared peak separations 3/8 and 1/8. Their signed values both reach the positive coefficient at t = π/2.

## An isometry that exchanges the endpoints

On V define the reflection

    K = (H − 4I)/2 = −i exp(−iHπ/4).

The equality holds on V because K has eigenvalues +1 on B and −1 on C. The relative phase changes by π in time π/4. The vectors L and KL are linearly independent, and the two ordered pairs satisfy

    Gram(L, KL) = Gram(Y_f, Yₖ) = [ 1/2   1/4 ]
                                  [ 1/4   1/2 ].

The current side uses the native factor −2Hₐᵦ and unit input vectors. The geometric side uses the mesh vertices. No coefficient was fitted to match the two. For each flag there is a unique linear isometry J into the plane perpendicular to vⱼ with J L = Y_f and J K L = Yₖ. It follows that

    J [(I + K)L/2] = Pᵢⱼ,         J [(I − K)L/2] = Dᵢⱼ.

Equivalently J B = √(8/3) Pᵢⱼ and J C = √8 Dᵢⱼ. The central base profile d/√8 maps to √(2/3)(Y_f − 2Yₖ) = √(8/3) Pₖⱼ. Thus the map matches the two energy projectors to endpoint averaging and differencing, beyond matching a single norm. A standalone vector does not encode a choice of contact.

## Symmetry and orientation

For a coordinate-free description, consider functions z on **all 24 flags** taking values in three-dimensional space with

    z(g·flag) = O_g z(flag),       z(i,j,k,f) · vⱼ = 0,

where O_g is the orthogonal transformation taking each vᵢ to v_{g(i)}. Give these functions the average dot product over the flags. A value on one flag determines all others because the permutation action is free and transitive. The resulting space has dimension two.

The right slot swap τ exchanges the last two slots k and f. It commutes with the left action that relabels every digit. The sections Y_f and Yₖ span this space and τ interchanges them. Combining the flagwise maps gives the unique isometry satisfying J L = Y_f and J K = τ J. This is a relation between the Hamiltonian reflection and a **swap of records**. Under actual spatial relabeling B and C are both invariant. Neither carries the three-dimensional standard spatial representation.

To choose one flag per ordered contact, take χ = +1. All proper tetrahedral rotations preserve this choice. An odd permutation requires exchanging the representatives at the destination, which reverses D and preserves P. With this convention P transforms as a polar vector and D as an axial vector. An assignment of D as a polar vector on ordered pairs alone would fail under the transposition fixing i,j and exchanging k,f. Keeping both flags avoids the ambiguity.

## A tight frame over the twelve contacts

Put the twelve vectors of each type in the rows of a matrix, using the positive representatives. The products are

    PᵀP = (3/2) I₃,       DᵀD = (1/2) I₃,       PᵀD = 0,
    Y_fᵀY_f = YₖᵀYₖ = 2 I₃,                    Y_fᵀYₖ = I₃.

One proof uses the proper tetrahedral rotations. An invariant matrix must be diagonal by the three coordinate half-turns and have equal diagonal entries by cyclic permutation of the axes. Its trace then fixes the coefficient. Orthogonality of Pᵢⱼ and Dᵢⱼ makes the mixed trace zero.

For any x,y in V this gives

    Σᵢ≠ⱼ (Jᵢⱼ x)(Jᵢⱼ y)ᵀ = 4 ⟨x,y⟩ I₃.

Every unit response therefore gives a tight spatial frame of bound 4. A spatial vector r is recovered from its twelve projections by summing (r · Jᵢⱼ x) Jᵢⱼ x and dividing by 4. The twelve planes also satisfy Σᵢ≠ⱼ Jᵢⱼ Jᵢⱼᵀ = 8 I₃. Each of the four possible normal directions occurs three times. Summing over all 24 flags doubles these bounds.

## Verification and scope

Run `python -B contact_frame.py`. The script compares the native engine with the GFD64 matrix and uses its loop order. It checks the atlas, integer triangle vertices and ordered bonds on all 24 flags, both chambers' mixed currents, the two-mode Hamiltonian action, every flag Gram matrix, all 576 permutation comparisons and the twelve-contact frame products. The identities use integral coordinates after clearing known denominators.

This construction is conditional on the chosen Hamiltonian, measurement and endpoint assignment. Changing the relative onsite energies or routing can change the current Gram matrix while the same geometric midpoint remains. The isometry does not supply a physical law sending a position to a current, select a TIME face, or assign units to either quantity.
