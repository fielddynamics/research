# Seven orientations and two different invisible planes

The seven binary orientations in the [I Ching research](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/ORIENTATION_CHARACTER_AND_SEED_DUAL.md) have a direct test in the GFD engine. One particular two-dimensional subspace disappears from both shared-zone observations. A different two-dimensional subspace disappears from the parent variables of a chamber-even cell. They share the signed Pascal direction. We can measure the difference in the engine.

This seven counts binary planes. The [seven constants](SEVEN_READ.md) count rational directions of slot sums. No identification of those two bases is assumed.

## From the hexagrams to the four exterior planes

Represent a hexagram by lower and upper trigrams a,b in the binary cube. Write R(a,b)=(b,a XOR b), and let J exchange the two trigrams. R fixes (0,0) and has 21 triples. Of those triples, seven have a zero or repeated argument and are fixed as sets by J. The other fourteen pair up under exchange. Thus the R-invariant space has 22 dimensions and the J-odd part has seven.

For each nonzero binary normal n take the three nonzero trigrams perpendicular to n, using the binary dot product. Put +1 on a cyclic ordering of these three points, −1 on its reverse and zero elsewhere. This gives seven disjoint, orthogonal columns Yₙ. Orient the exterior columns to agree with the Pascal sign χ. For the other three use the ascending cycle.

| Normal n | Three trigrams | Relation to the marked axis |
|---|---|---|
| 1 | 2,4,6 | Exterior |
| 2 | 1,4,5 | Exterior |
| 3 | 3,4,7 | Contains Heaven |
| 4 | 1,2,3 | Exterior |
| 5 | 2,5,7 | Contains Heaven |
| 6 | 1,6,7 | Contains Heaven |
| 7 | 3,5,6 | Exterior |

The [shared-zone construction](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/SHARED_ZONE_HEXAGRAM_READ.md) takes the 40 addresses where at least one of a, b, a XOR b is Earth or Heaven. Outside, a and b are children on different unsigned axes. These are exactly the 24 directed octahedral edges, hence the one-hit Pascal shell. Equivalently, an exterior plane has n·111=1. This selects 1,2,4,7.

    χ = Y₁ + Y₂ + Y₄ + Y₇
    X₀ = Y₇

X₀ means the signed shell restricted to missing face zero. More generally the four X columns classify by missing face. Their intersection with the four Y exterior columns has dimension two, since together the eight columns have rank six.

## Exact shared-zone null space

Write Q for restriction to the 40 addresses and W for the normalized symplectic Walsh matrix with entries (−1)^(a·d+b·c)/8 for row (a,b), column (c,d). On the 22 orbit directions the stacked measurements Q and QW have rank 20. The two invisible directions in the [Walsh study](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/SHARED_ZONE_WALSH_ROTATION.md) therefore have an explicit basis in the engine's atlas.

    Wχ = −2X₀,      WX₀ = −χ/2
    ker[Q, QW] = span(χ, X₀)  on the R-invariant space.

Both columns vanish on the shared addresses before and after Walsh. Yet that alone says nothing about how the native Hamiltonian propagates them.

## The physical read distinguishes them

Place each 64-vector in both chambers with the same or opposite sign, with the four origin amplitudes zero. Use one isolated linear cell at zero rotation. Observe all 36 parent amplitudes, consisting of normalized sums over each quartet of children and the four origin coordinates. A state is dark to this read if these amplitudes vanish for all time. With H the native matrix and L the parent observation, the stacked rows LHᵏ give cumulative ranks on the seven Y columns.

| Chamber sign | k=0 | through 1 | through 2 | through 3 | through 4 | through 5 | All-time kernel within Y |
|---|---:|---:|---:|---:|---:|---:|---|
| Equal | 1 | 2 | 3 | 4 | 5 | 5 | χ, G₀ |
| Opposite | 1 | 2 | 3 | 4 | 5 | 6 | χ |

Here G₀ is the [integral folded TIME column](FOLDED.md). In equal chambers,

    G₀ = Y₃ + 2Y₄,      HG₀ = 5G₀ − 2χ,      Hχ = χ.

In opposite chambers Hχ=5χ. These identities and zero initial parent reads prove that the displayed kernels persist for all time. The finite ranks exclude any additional dark directions within these seven. Restricting to the four exterior columns alone leaves only χ in each chamber convention. The second equal-chamber dark direction requires the interior plane {3,4,7}. Its particular pairing with {1,2,3} uses the engine’s bottom-first bit order and child hierarchy.

For a quantitative comparison take D=4X₀−χ, orthogonal to χ. The projection onto the entire folded dark quartet in equal chambers is (χ−2G₀)/4. It contains exactly **1/12** of D's power. In either chamber convention the normalized parent power starts at (4/3)t² + O(t⁴), since ‖LHD‖²/‖D‖²=4/3. The real launch and real Hamiltonian make the power even in time.

| Unit launch | Parent power at t=1 |
|---|---:|
| D, equal chambers | 0.086061686 |
| D, opposite chambers | 0.227879196 |
| G₀, equal chambers | below 10⁻³⁰ |
| χ, equal chambers | below 10⁻³⁰ |

Run `OPENBLAS_NUM_THREADS=1 python -B orbit_engine.py` for exact integer rank, Walsh and projection certificates. The script independently compares the live JavaScript solver with the spectral exponential at four times. The tests establish an observation-dependent distinction in this model. They do not assign a historical interpretation or a fundamental physical meaning to a hidden mode.
