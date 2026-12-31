# A two-mode throat and a graded determinant

**A conservative hybrid with the proposed determinant exists.** It requires an explicit choice of internal destinations. The construction below uses both rotating sectors in the same register. The [supplied synthesis](SYNTHESIS35.md) specifies a strictly exchange-even destination. This restricts the rank to 14 on G and 13 on Q. The present construction allows both exchange signs. We test the hybrid as a separate operator and keep the native bonds unchanged.

## What the obstruction actually says

Use the [Study 34](GATES34.md) paired-line coordinates, with the 64 states of an I Ching register decomposed as 1 ⊕ G ⊕ R₊ ⊕ R₋. Here G is the mean-zero part of Fix(R). Its basis is g(q) = Vq/√192 with Vq = 4·1[q·x = 0] − 1. The projective labels use last nonzero entry one. The proposed points (1,ω,ω²) and (1,ω²,ω) therefore appear as (ω,ω²,1) and (ω²,ω,1). Write X and Y for the normalized difference and sum of the associated gate columns. X = χ/√24 in the engine's Chinese Pascal convention. Write P = XX† + YY† and Q = P_G − P. G here is a gate space, distinct from a gravitational constant.

For σ alone, a map from G to R₊ that commutes with σ has rank at most min(9,7) + 2 min(6,7) = 19. This dimension count leaves at least two fixed-sector directions in its kernel. It does not identify X and Y. With the additional condition of exchange covariance, E maps G to itself and swaps R₊ with R₋. An equivariant map landing exclusively in R₊ consequently has zero image. This follows also for any real coupling to the two conjugate eigenspaces.

**The extension of parity matters.** Adopt the proposed sign for all three modes of each projective label, and +1 on the constant. Then σ, E and parity commute. Each entry below counts source and available target dimensions in a simultaneous eigenspace. The signs in the headings refer to E followed by parity.

| σ | ++ | +− | −+ | −− | Totals |
|---|---:|---:|---:|---:|---:|
| 1 | 4 → 5 | 2 → 2 | 3 → 5 | 0 → 2 | 9 → 14 |
| ζ | 3 → 6 | 1 → 1 | 2 → 6 | 0 → 1 | 6 → 14 |
| ζ² | 3 → 6 | 1 → 1 | 2 → 6 | 0 → 1 | 6 → 14 |

The counts follow by tracing the projectors (I + ζ⁻ᵐσ + ζᵐσ²)(I + eE)(I + sṠ)/12 on G and R₊ ⊕ R₋. In each block choose a matching orthonormal frame. Take conjugate frames in the last two rows. Their sum gives a real partial isometry L with L†L = P_G. Either L + L† or i(L − L†) gives a static Hermitian generator with gate return cos θ times the identity. This is a fourth option within one register if both targets are allowed. It requires freedom to mix projective labels. Extending parity by the identity outside G would instead leave the four odd gates without matching targets.

The native isolated corner Hamiltonian commutes with the simultaneous R rotation on the two chambers and the six axes. This **extra** symmetry blocks linear transfer from Fix(R) into either rotating sector. It does not commute with σ on the chamber A diagonal block, where the Frobenius norm of the commutator is 29.394. A full duplicate gate coupling between chambers preserves even R and gives a useful reference. The hybrid below purposely changes the dynamics.

## When the Pascal pair really is forced

Impose **projective label preservation** on internal mixing. A gate can now couple only to the two rotating columns of the same label. There are three σ-fixed labels. On (1,1,1), σ fixes both rotating columns. On each exceptional label the coordinate cycle multiplies the normal by a nontrivial field scalar. On its rotating plane σ therefore has eigenvalues ζ and ζ². A fixed gate has zero equivariant coupling into that plane. The other 18 labels occur in six triples and their partners can be chosen covariantly as below.

This proves the local 19 + 2 statement. A duplicate chamber supplies a compatible partner for each stranded mode. The throat is forced only if those partners are the only other allowed destinations and full attenuation is required. Label preservation is stronger than commuting with the three symmetries.

## An explicit hybrid without a numerical basis choice

For each of the 19 remaining labels choose a representative q′ whose coordinates sum to 1. If the sum vanishes, the three remaining such labels are binary doubles. Use those binary representatives as they stand. This rule respects the coordinate cycle and conjugation. Define the real Walsh column w(a) at site x by (−1)^Tr(a·x), using the field trace to the binary field.

    y(q) = [3 w(ωq′) − Vq] / √384
    L₁₉ = Σ over q in Q of y(q) g(q)†
    Hᵢ = i(L₁₉ − L₁₉†)
    H = gᵢ I₂ ⊗ Hᵢ + gₜ σᵧ ⊗ P

Each y(q) is the normalized contrast of three distinct Walsh columns with weights (2,−1,−1). Disjoint triples are orthogonal. Exchange sends x to ω x̄ and maps w(ωq′) to w(ω q̄′). Thus y transforms like g under σ and E and retains the same cube parity. Exactly half its power lies in each rotating sector. Together the real contrasts contain thirteen E-even and six E-odd directions.

The two terms of H annihilate one another in either order. The internal square on one chamber is Q + L₁₉L₁₉† and the throat square is I₂ ⊗ P at unit coupling. The imaginary Hermitian generator produces a real orthogonal ungraded evolution. The separate grading introduces complex phases. The test in hybrid35.py checks integer orthogonality and intertwining, then compares exponentiation in position and normalized Walsh bases.

## The determinant and its current

Let D project onto all modes of the four odd labels. Set I_s = I + (s−1)D. Write U = exp[−i(tH + φ I₂ ⊗ I_s)] and T_A for its compression to G_A. The grade commutes with the constructed H, and P is entirely even. With cᵢ = cos(gᵢt) and cₜ = cos(gₜt),

    T_A = (cᵢ Q + cₜ P) exp(−iφ I_s) restricted to G_A
    det T_A = cᵢ¹⁹ cₜ² exp[−iφ(17 + 4s)]
    |det T_A|² = (cᵢ²)¹⁹ (cₜ²)²
    −∂φ arg det T_A = 17 + 4s       where det T_A ≠ 0.

At equal coupling and θ = gt the modulus squared is (cos² θ)²¹. It measures retained gate volume squared. Total crossing probability is a separate observable. Choosing cos² θ = α gives 1.338049 × 10⁻⁴⁵ using the engine's nominal α. The parameter choice is an input. The ratio of phase speeds 17/13 compares two gradings at s = 0 and −1. It is a separate readout. To multiply it by the volume requires an additional physical rule.

For the projector P_A onto all of chamber A, the current out of A per unit time is

    J = −i[H,P_A] = gₜ σₓ ⊗ P.
    ⟨J(t)⟩ = gₜ sin(2gₜt) ‖Pψ‖²   for an initial state ψ in G_A.

The current starts at zero and can reverse. A swap changes the sign of the throat generator. A chamber rephasing turns σᵧ into σₓ. There is no persistent preferred flow from this sign alone.

For the ungraded generator with zero energies on the receiving modes, the eliminated self-energy is (gᵢ² Q + gₜ² P)/z at nonzero complex frequency z. Isotropy at all frequencies requires **equal coupling magnitudes**. Matching a single time can also happen by recurrence. For example gᵢ = 1 and gₜ = 2 give identical return amplitudes at t = 2π/3. With distinct bath spectra one must compare their full frequency-dependent self-energies.

## A discriminating phase experiment

An input phase alone multiplies the determinant of *any* invertible return by the same phase factor. Even disconnected chambers would pass this test. An unequal-coupling control (1, 0.5) retains the ratio 17/13 too. This explains why the ratio cannot show that the couplings match.

Test a simultaneous perturbation instead. In the 134-coordinate native linear corner model choose the identity grade on the six extra sites and the same projective grade in both chambers. Differentiate exp[−i(tH + φ I_s)] at φ = 0 using the matrix exponential's Fréchet derivative. The odd weight below is the measured change of phase speed per unit s. The ratio is (21 − weight)/(21 − 2 weight).

| Time | Effective odd weight | Simultaneous ratio | Input-only ratio |
|---:|---:|---:|---:|
| 0.37 | 4.101884 | 1.320554 | 1.307692 |
| 1.00 | 4.637139 | 1.395467 | 1.307692 |
| 1.50 | 4.091193 | 1.319185 | 1.307692 |

The simultaneous ratio varies. This result is conditional on the chosen extension to the core. Neither experiment derives a gravitational scale.

## Test the unmodified chamber bonds

With direct hopping B = H_BA and normalized gate frame F, the two exact squared singular spectra have the following multiplicities. Zeros count input directions in the kernel.

| Map | 0 | 4 | 9 | 12 | 18 | 36 | Rank |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF | 13 | 2 | 0 | 4 | 1 | 1 | 8 |
| F†BF | 13 | 2 | 1 | 4 | 0 | 1 | 8 |

There is a striking near match. All 21 diagonal entries of F†BF are ±1. Keeping only the same-label bonds gives equal coupling magnitudes in a reduced two-chamber model. The full matrix also has **80 off-diagonal entries of magnitude one**. Those carry 80/101 of the squared matrix norm in the gate readout. Dropping these bonds is a major intervention. In particular, the isolated two-label corner has rows (−1,1) and (1,−1). Its off-diagonal terms double the signed hopping to −2 and cancel the symmetric hopping exactly. A successful mechanism would have to account for that interference.

The audit checks an annihilating polynomial and five moments of each Gram matrix using exact integers. Each of the 19 bulk columns has positive direct transmission into B. For an orthonormal basis launch summed over G, their leading power coefficient is 106 and the Pascal pair's is 4, out of 110 total. Rank eight therefore refers to independent output directions. No change of basis makes the entire direct map rank two.

In the full linear corner cell the signed states X_A and X_B span an invariant block with rows (3,−2) and (−2,3). The B power is sin²(2t), all through direct bonds. Cutting those bonds eliminates signed transfer. At t = 1 its B power is 0.826822, versus 0.375548 for Y, of which just 0.170846 lies in the designated B pair. In the [recursive 3+1 test](DEPTH35.md), the matched X and Y amplitudes start at orders t and t³ respectively.

Uniform retention α would require cos²(2t) = α on X. The audit enumerates all 30 solutions through t = 24. At each one the largest squared singular value of the native G_A return exceeds 0.995, far above α ≈ 0.007297. This finite-window test rules out uniform retention in that model. It allows an accidental scalar determinant match from unequal singular values.

## What three sweeps guarantee

Cyclic conjugation permutes the factors of a sweep product. The product need not commute with σ. For a doublet with σ = diag(1,ζ), conjugate a Pauli-X pulse of angle θ by the three powers of σ. The first-order terms cancel by 1 + ζ + ζ² = 0. The transition probability of the product is sin⁶ θ. The commutator norm at θ = 0.37 is 0.115829. A cyclic drive can have time-shift covariance without a commuting one-period propagator. A specific drive therefore needs an independent check.

Run python -B hybrid35.py and python -B schur35.py. Numerical tables are in data35/hybrid.json and data35/schur.json.
