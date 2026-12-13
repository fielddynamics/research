# Test 67 · The energy grid of quadratic signs

[Plan](TASK.md) · [Ten Python tests](test_quadratic.py) · [Nearest possible grid points](lattice.csv)

## Hypothesis and method

Do repeated address and Walsh sign layers remove the arithmetic restrictions in [Test 66](../test-66-walsh-energy/)? Use both bases, with no intermediate measurement. Move orthogonal transformations backwards onto the two [Test 48](../test-48-mode-routing/) probes. In units of integer vectors use $u$ and $v=(u+w)/2$. Their Gram matrix has diagonal 12 and off-diagonal 6. For overlaps $a,b$ the measured power is

$$
P=(a^2-ab+b^2)/9 .
$$

This follows by inverting that Gram matrix. The numerator is the hexagonal lattice norm. This describes the two probes and does not establish a spatial shape of matter.

## Derivation

Write $D$ for an address sign and $WDW$ for its spectral counterpart. Multiplication of the flat sign codes from [Test 65](../test-65-walsh-keys/) generates all 512 invariant quadratic signs. For the separable mask $D_0$, $D_0 W D_0 W D_0=-W$. Thus one may use $W$ and address signs as generators up to overall sign.

Quadratic signs convert any bit translation to a translation times a signed Walsh character because the first difference of a quadratic is affine. Modulations commute with the signs. Walsh conjugation exchanges translations and modulations. A product of such layers therefore normalizes the real signed translation and modulation group. The cubic control in test 05 violates this property.

For clarity, a column of the product is fixed by the conjugates of the 64 signed modulations that fix its starting basis vector. If the shifts of this conjugated group span $r$ bits, the kernel contains $2^{6-r}$ distinct signed modulations with independent constraints of rank $6-r$. Their common positive eigenspace is supported on one affine coset of size $2^r$. Translations act transitively there and all magnitudes are $2^{-r/2}$. All matrix entries are dyadic rationals since every primitive has denominator dividing 8. Hence $r$ is even and every entry remains a multiple of $1/8$ at any finite depth.

For raw load $y$ take $k=1$. For stored $Ky$ take $k=30$ so $30K$ is integral. With $d=\|Ky\|^2$, the normalized contribution belongs to

$$
\frac{A^2-AB+B^2}{9(8k)^2d},\quad A,B\in\mathbb Z.
$$

The table finds the closest norm in this superset using $4N=3A^2+(2B-A)^2$. It makes no claim that the closest norm is reachable.

## Observations and findings

The closest raw grid point across all placements still misses the [Test 49](../test-49-reset-symmetry/) comparison by at least 1.49295 eV. Stored grid gaps can be below 0.01 eV. The raw scale of the mass uncertainty is around 0.6 eV in [Test 44](../test-44-oxygen-screening/). The grid test alone does not settle statistical compatibility. More strongly, multiplying the target ratio by $9(8k)^2d$ leaves an odd factor in the denominator in every case. Even arbitrary finite binary sign sequences, which need not retain the eighth-grid property, cannot equal the exact published central decimal under this convention. This last observation is a statement about rational arithmetic at finite precision.

Run **python -B test-67-quadratic-mixing/test_quadratic.py** from the lab root. The following studies test actual attainability.
