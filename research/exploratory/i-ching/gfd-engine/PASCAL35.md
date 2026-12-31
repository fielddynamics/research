# The 13-dimensional response of the Pascal pair

**Two input directions in one chamber excite exactly thirteen independent frequency modes in the isolated linear corner cell.** They give an exact reduced evolution for those preparations and a stringent test of the proposed throat. Every one of these modes has positive cube parity under the extension used here. This distinguishes the dimension 13 from the trace 17 − 4 in the supplied [synthesis](SYNTHESIS35.md).

## Four scalar response functions

Use the normalized signed shell X and symmetric partner Y from the [Schur audit](SCHUR35.md). For each u = X,Y form (u_A ± u_B)/√2. Let r(z) be the expectation of (zI − H)⁻¹ in this unit state. Write r = N/D with monic denominator. In the engine's undriven linear corner model the exact results are

| Input | Chamber sign | Dimension | Response |
|---|---|---:|---|
| X | + | 1 | 1/(z − 1) |
| X | − | 1 | 1/(z − 5) |
| Y | + | 6 | N₊/D₊ |
| Y | − | 5 | N₋/D₋ |

    N₊ = z⁵ + 7z⁴ − 30z³ − 84z² + 132z + 268
    D₊ = z⁶ + 4z⁵ − 61z⁴ − 32z³ + 720z² − 64z − 2032
    N₋ = z⁴ − 6z³ + 32z − 24
    D₋ = z⁵ − 9z⁴ + 8z³ + 88z² − 176z + 48

For each starting vector v the code verifies D(H)v = 0 by integer products. In this calculation the only accessible core direction is the uniform scalar. On the two surfaces and that scalar, twice the Hamiltonian has integer entries. At each step the omitted vector and remaining axial components receive exactly zero input. Integer products also verify R invariance and zero projection onto every odd gate in both chambers. The constant and the core carry sign +1.

The first moments ⟨v,Hᵏv⟩ determine N by multiplying the expansion of r at infinity by D. The polynomial pairs are coprime over the rationals and the four denominators are pairwise coprime. As H is Hermitian, all poles are real and simple. This proves minimality and independence of the four cyclic spaces. The reduced time evolution agrees with direct 134-dimensional exponentiation through t = 24 at the four audited times to a norm tolerance of 10⁻¹⁰.

For each chamber sign the survival amplitude is the sum over roots λ of D of exp(−iλt) N(λ)/D′(λ). Half the difference between the two signs gives the matched B amplitude from a unit A input. The lab uses this formula. At t = 1 the matched powers are 0.826822 for X and 0.170846 for Y. Other directions in B carry additional Y power. The signed block never enters the core.

## The effective throat depends on frequency

Eliminate all coordinates except the two chamber copies of Y. The effective eigenvalues in chamber parity are h₊(z) = z − D₊/N₊ and h₋(z) = z − D₋/N₋. The effective hopping is

    g_Y(z) = (h₊ − h₋)/2
           = (D₋N₊ − D₊N₋)/(2N₊N₋)
           = −18/z² + O(z⁻³).

The signed channel has a constant hopping −2 and onsite value 3. The leading high-frequency contrast explains why the matched Y transfer first occurs at order t³. To reproduce both the signed onsite value and the same hopping up to a sign would require the unordered pair of Y eigenvalues to be {1,5}. For either assignment (a,b) = (1,5) or (5,1), the exact polynomials

    D₊ − (z − a)N₊     and     D₋ − (z − b)N₋

have greatest common divisor 1. Hence no common frequency away from poles achieves this full matching. Equality of hopping magnitudes alone at a particular frequency is a weaker test.

## The isolated nonlinear reduction is also exact

An additional check in contact35.py asks whether nonlinear contacts eject a state from this space. In each chamber separately, the projection of all thirteen generating columns onto the 24 incident records lies in the span of the constant contact column and the signed Pascal column. Both contact columns supported in that chamber already belong to the thirteen-dimensional space. The audit proves these inclusions by rank over the rational numbers.

On each of the twelve contact pairs the two entries consequently have the form a + b and a − b, up to exchange, with the same complex a and b throughout a chamber. The contact radius is √(|a|² + |b|²). Every pair in that chamber receives the same nonlinear multiplier. This preserves the space. If V is its orthonormal frame and Cⱼ projects onto the two normalized contact columns in chamber j in reduced coordinates, the full nonlinear evolution there is

    i q̇ = (V† H V) q + Σⱼ [g rⱼ/(1 − rⱼ)] Cⱼ q
    rⱼ = ‖Cⱼ q‖/√24.

The formula applies up to capacity. It gives a closed 13-coordinate nonlinear system. The pole replay above describes its linear limit. The six axial amplitudes remain equal, so these isolated preparations have no internal axial bond current. The Python solver integrates this reduced system at g = 1 and compares every field amplitude with the JavaScript engine at eight times through t = 8. For signed, symmetric and relative-phase mixed launches with norm 0.75, the largest state error was below 1.1 × 10⁻⁹.

## What escapes when cells connect

Initialize only the center of the five-cell corner cluster. Test the direct sum of one isolated 13-dimensional subspace per cell. Empty neighbors receive their first derivative through the native interface. The table gives exact coefficients of t² in power divided by initial power, summed over the four neighbors.

| Input | Neighbor power | Outside local subspaces | Fraction outside |
|---|---:|---:|---:|
| X | 4/9 | 1/3 | 3/4 |
| Y | 1/12 | 1/16 | 3/4 |

The audit recovers the integer numerators of all interface weights with denominator nine and projects the outgoing fields using rational orthogonalization. This proves that the direct sum is not invariant, even at the first step. Both full-shell inputs had zero detected local winding across all five cells at the 400 measurements through t = 8. The equal-phase TIME triple in the main experiment occupies just three records and excites additional directions. A nonzero escape fraction alone is insufficient to predict winding.

## Comparing the two appearances of 13

On this invariant space the grade is the identity for every s. Its determinant phase speed is always 13 and the ratio between the two grade settings is one. On the full 21-dimensional gate frame, the imposed grade has phase speeds 17 and 13. The first result cannot supply the second ratio by itself.

The pole formulas apply to an isolated linear corner cell. The nonlinear and spatial tests above use the same underlying corner geometry. [Recursive refinement](DEPTH35.md) independently checks the leading orders of transfer under the 3+1 mesh law. It does not assert the same pole count at greater depth. Run python -B pascal35.py for the exact polynomial checks and the frequencies and weights saved in data35/pascal.json.
