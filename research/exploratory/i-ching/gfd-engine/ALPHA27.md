# Does a local transmission determine α?

[Paper 07 v7, Result 5 and the rate argument](https://github.com/fielddynamics/research/blob/main/papers/07-dual-tetrad-topology-field-origin/v7/Dual_Tetrad_Gravity_And_The_Field_Origin.tex#L1306-L1466) proposes

    1/α_P = 1 + 2k(k² + 1) + 1/[k(k+d)] = 137 + 1/28 = 3837/28.

Here k = 4 and d = 3 from the tetrahedron. The paper counts an Origin, eight sites with 16 transition entries plus one existence condition each, and an additive cycle fraction. In the usual matrix space, requiring a nonzero determinant selects an open subset. It does not add a coordinate.

**α_P = 0.00729736773521 exceeds the reciprocal of [CODATA 2022](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv) by 2.078956 ppm.** The inverse misses 137.035999177(21) by −0.000284891286, about 13,566 quoted standard uncertainties. No theoretical uncertainty is assigned here. Evaluating (c/rₑ)/(mₑc²/h) divided by 2π with CODATA quantities gives 137.035999175. Since rₑ = αℏ/(mₑc), that check reuses α through the radius. It cannot independently validate the count.

## A conditional geometric reconstruction

Using the isolated engine, take all 128 surface coordinates, the eight distinct nonzero row directions of the surface–Origin coupling W as probes of the four Origin coordinates, and one scalar Origin probe. This is a proposed mapping of the counts. The surface tiles have no established identification with vierbein matrix entries.

The two sets of four unit directions form orthonormal bases. Consequently the 137-row measurement matrix R satisfies RᵀR = diag(I₁₂₈, 3, 2, 2, 2). Its trace is 137 and its rank is **132**. Repeated readings carry extra weight. They supply no extra independent linear state coordinates.

As a separate candidate for 28 channels, form all unordered pairs of these eight directions. Normalize their squared inner products by the sum over pairs. Twelve same-basis pairs have weight zero and sixteen cross-basis pairs have weight 1/16. The mean is 1/28 for *any* normalized distribution over 28 entries. These pairs differ from the paper's geometric elements. Adding that mean to the trace reproduces the proposal exactly. Choosing to add them, and then reciprocating, requires an extra rule.

## A direct test without a fitted time or gain

In the isolated linear cell at unit coupling, let K(t) take the 128 surface inputs to the four Origin outputs of exp(−itH). An equal incoherent mixture of unit surface launches delivers Tr(KK†)/128. Since WᵀW = 8I, this mean starts as t²/4 + O(t⁴). The power eigenvalues are those of K†K, including at least 124 zeros.

| Time | Single eigenvalue | Triply repeated eigenvalue | Mean Origin power | Mean scalar power |
|---|---:|---:|---:|---:|
| 0.1 | 0.075640 | 0.076637 | 0.002387 | 0.000591 |
| 0.5 | 0.744815 | 0.846606 | 0.025661 | 0.005819 |
| 1 | 0.725368 | 0.830840 | 0.025140 | 0.005667 |

The mean passes through α_P between the first two times by continuity. Selecting that time from the desired value would calibrate the result. The signed launch (χ,χ,0) is an exact eigenvector at energy one and sends zero power into the Origin at all times. This rules out a universal positive transmission for that detector over all surface launches. The cell alone supplies no electromagnetic identification or unique clock for this read.

Run `OPENBLAS_NUM_THREADS=1 python -B alpha27.py` for the numerical values and checks of the Gram matrix, dark launch and unitarity. The TeX source examined had blob ID `e0e51757dc4fcc2fa7c67fb5ce0926a78775e949`.
