# A detector restricted to adjacent lines

**The two increasing routes differ in the dependence they require between trigram lines.** If an octal digit contributes a sum of two functions of adjacent line pairs, 1456 can be read and 1236 cannot. This gives a selection rule within an explicit measurement class. The class itself has yet to be derived from GFD evolution.

## Independent engine test

Run `python -B exposure.py`. It obtains every physically admissible three-port trace directly from `CoreClock.chain`. All 36 runs start with the signed transfer. The 28 immediate backtracks are excluded by setting their read to zero. Each run integrates the same four-cell geometry with its specified sequence of connections. These are separate experiments, with no changes of wiring inside a run.

Let Z(a,b,t) be the complex projection onto the far cell's C₂ profile, where a and b are trigrams and the three port labels are formed from their successive bit pairs. At t=6.05 the reference r(t)=Z(1,2,t) on ports 012 has the largest sampled magnitude of that reference on the 0 to 8 scan. Round the real part of Z(a,b,t)/r(t) there to obtain the signs. Over all 161 time samples, the maximum absolute complex residual from that signed multiple of r(t) was 6.05 × 10⁻¹⁸. This agrees with the [port permutation proof](CHAIN_PHASE.md).

For d in 0,…,7 arrange the measured signs in C(a,d) using b=(a+d) mod 8. Give every start vertex the same digit weights g. The outgoing signal at a, after summing over d, is r(t) times w(a)=(Cg)(a). Keep these eight outputs distinct. Summing them would cancel the entire read. The measured C has rank five and its columns span the same space as the [six route divergences](SEVEN_READ.md). The XOR replacement has rank two and misses the BBP vector.

## An exact locality criterion

Write d=4z+2y+x, with z the bottom line, y the middle and x the top. Assume

    g(d) = h(x,y) + k(y,z).

Each binary pair function expands into a constant, two single-line terms and their product. Equivalently expand a general quadratic gate

    g(d) = A + B x + C₁ y + D z + E xy + F xz + G yz.

The adjacency restriction is F=0. For the measured matrix, A and B have no effect. The five remaining coefficients map invertibly onto the five-dimensional space of zero-sum reads silent at 0 and 7. In vertex order 1 through 6 the rows of this map on (C₁,D,E,F,G) are

    −2   1  −1   0   0
     0  −2  −1  −1  −1
     0   0   0  −1   0
     0   0   0   1  −1
     2   1   1   1   2
     0   0   1   0   0

In particular w(3)=−F. Directly, w(3)=−g(2)+g(3)+g(6)−g(7) compares the effect of changing the top line between two settings of the bottom line with the middle held solid. This vanishes for any additive adjacent-pair read. Conversely every closed TIME-silent read with w(3)=0 has such a realization.

Of the six shortest dual routes with weights 4,2,1, only 1456 and 2465 leave slot 3 empty. Requiring increasing slot order leaves **1456**. This argument uses the ordered line convention and the chosen route family. It does not require evaluation against π. It excludes the mirror 1236 because its slot 3 carries −1.

## Realizing the coefficients

In vertex order 0 through 7 set b=(0,4,0,0,−2,−1,−1,0). To realize w=4b, both adjacent interactions are required. The least nonnegative quadratic solution is

    g = 7 + 4x − 7y − 2z − 4xy + 8yz
      = (7,11,0,0,5,9,6,6) in digit order.

Other quadratic solutions shift all even digits by a common constant and all odd digits by another. Each parity class already reaches zero. The [unrestricted solution](OCTAL_TRAFFIC.md) can reduce g(0) from seven to zero because column zero vanishes. Doing so introduces a cubic term. Seven here is a consequence of choosing a quadratic implementation and a nonnegative normalization. It gives no evidence for interpreting the original source as seven times π.

Summing the actual complex traces with these weights before rounding or scaling gives 4b r(t), with maximum absolute residual 5.35 × 10⁻¹⁷ over the tested interval. This reproduces coefficient ratios. It does not supply the BBP series denominator, sampling clock or attenuation.

## Controls

* Equal exposure gives zero. Digit counts of the first 332 octal steps, applied uniformly to every starting vertex, give (0,21,1,5,−6,−16,−5,0). No nonzero prefix histogram through 332 gives a multiple of b. A single walk from vertex 3 is a different measurement.
* A geometric digit weight g(d)=qᵈ gives w(3)=q²(q−1)(1−q⁴). For positive q it cannot produce b, since q=1 gives zero.
* If forward and reverse digits have equal weights, g(d)=g(−d mod 8), then w(a)=w(7−a) by complement symmetry of the sign. The complement-odd part of b has squared norm 15, while b has squared norm 22. The sharp relative error in Euclidean norm is therefore at least √(15/22), attained by averaging the designed gate with its reversal. Directional weighting is essential.
