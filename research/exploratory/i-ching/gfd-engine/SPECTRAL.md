# Spectral experiments · light, spin and geometric phase

The two experiments probe the periodic extension of the existing GFD cell. **The crossing tested here is a line of paired modes.** Its lowest mode picks up a geometric phase of π on a linked loop. Two discrete half-turns of the physical lattice act as the identity. The phase and the rotation answer different questions.

## From the finite model to the periodic experiment

The experiment follows the Bloch construction of [Hadamard–Flower dynamics, §6](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/UNIFIED_HADAMARD_FIELD_DYNAMICS.md) using the [GFD64 cell](reference/gfd64/model.py) and the [refined port derivation](UNFOLDING.md). It extends the earlier GFD Lattice Measurements tests of four high-symmetry momenta and the X–W line. The refined port is conditional on the section model documented there.

We extract the central 132-coordinate cell block h and the four signed intercell blocks Mᵢ from a five-cell star in engine.js. We verify h against GFD64 and all four Mᵢ against the independent triangular area counts in interface_audit.py. For both interface choices, hopping is one and the optional depth and vacancy terms are zero. Repeating the four bonds periodically gives a 264-dimensional Hermitian Bloch matrix in the physical-position convention.

    C(k) = Σᵢ Mᵢ exp(i k·sᵢ)
    H(k) = [ h      C(k) ]
           [ C(k)†  h    ]

Here sᵢ ranges over the four sign triples with product +1. All units are dimensionless. The dashboard uses precomputed cuts and loops from this matrix. It does not infer a bulk band structure from the time history of a finite open pair.

## Light propagation

**At zero momentum.** The lowest energy shift grows quadratically in |k|. The displayed power is the base-2 logarithm of the ratio of shifts at 1/30 and 1/60 along x. It is about 2 for both laws. The straight guide simply matches the endpoint. No wave speed was fitted. The group velocity of this band tends to zero at the origin.

**At a meeting of two bands.** The test point is k* = (π/2, 0.36, 0). The gap between the lowest two eigenvalues vanishes there. Project the three first derivatives of H into that doublet. For each axis the difference of the two projected eigenvalues gives the one-sided slope of the gap, verified with a displacement of 0.0001.

| Interface | x slope | y slope | z slope |
|---|---:|---:|---:|
| Resolved | 0.493962 | 0 | 0.158722 |
| Uniform | 0.407705 | 0 | 0.152614 |

The tangent gap stays zero. The two energies can still move together along y. Even in the transverse plane the two splitting rates differ. This is incompatible with an isolated isotropic linear doublet at this point. A spectral gap slope alone does not measure signal speed, polarization or a causal front.

**Broader scan.** At each of Γ, X, L, W, k* and 24 more momenta drawn with seed 73 in the extended zone [−π/2, π/2]³, we diagonalize all 264 bands. Consecutive energies within 10⁻⁸ are grouped. For each group with multiplicity greater than one, subtract the trace per state from each projected derivative. The rank is the dimension of the real span of the three resulting Hermitian matrices, using singular-value cutoff 10⁻⁸. The counts below refer to groups at sampled momenta. The same band can appear at several points.

| Interface | Rank 0 | Rank 1 | Rank 2 | Rank 3 |
|---|---:|---:|---:|---:|
| Resolved | 238 | 66 | 264 | 0 |
| Uniform | 286 | 61 | 250 | 0 |

Rank three is necessary for splitting in every direction to first order. A synthetic three-Pauli-matrix cone returns rank three, which tests the detector. Higher-dimensional crossings at untested momenta remain open.

**An exclusion beyond the scan.** P exchanges the two sublattices and the two chambers and changes the sign of the three polar origin components. K denotes complex conjugation. PK commutes with H(k) at every k, is independent of k in this convention, and squares to +I. Hence PK also commutes with all first derivatives. On an isolated doublet we can choose an orthonormal PK-real basis by taking the invariant real and imaginary parts of basis vectors and orthogonalizing over the reals. In this basis the projected Hermitian derivatives are real symmetric. Their traceless parts lie in a two-dimensional space. Consequently, **no isolated doublet in this unperturbed model can split linearly in every spatial direction**, including at unscanned momenta. This argument leaves higher multiplicity and different symmetry classes open.

## Spin and topology

The discrete half-turn R about y applies XOR 2 to each of the three address digits and reverses the x and z polar components. Let Z be +I on the first sublattice and −I on the second. On k = (π/2, q, 0), the half-turn shifts the wave vector by (−π, 0, 0), reversing every bond phase. Multiplication by Z restores the signs, so U = ZR commutes with H there. As U anticommutes with PK, each U eigenstate has a partner of opposite sign and identical energy. The coefficient identities are tested before applying Bloch phases using the signed permutation matrices and integer-valued couplings after scaling by 36.

R² = +I on all 264 amplitudes. A spin-½ half-turn would square to −I. The code tests the conventional −iσᵧ as a separate control. Observing sign reversal from parallel transport in momentum space does not establish the spinor transformation law under physical rotations. Discrete rotations alone also do not construct a continuous rotation representation.

We circle k* in the x–z plane. For the lowest eigenvector vⱼ on the circle we measure

    |arg ∏ⱼ [⟨vⱼ,vⱼ₊₁⟩ / |⟨vⱼ,vⱼ₊₁⟩|]| / π

including the closing link. Independent phase changes on the eigenvectors cancel, and reversing the path conjugates the product. Both properties are checked numerically. A linked fixed-radius loop gives π, and a loop of radius 0.05 shifted by 0.15 along x gives zero. Twice around a linked loop gives unity in the phase factor.

**Symmetry-breaking test.** Add δZ to H. This external diagnostic breaks PK. At δ = 0.01 the gap at k* opens to 0.012067 for resolved and 0.014556 for uniform coupling. At the same offset the absolute phases in units of π are

| Interface | Radius 0.05 | Radius 0.025 | Shifted control |
|---|---:|---:|---:|
| Resolved | 0.2993 | 0.1216 | 0.0032 |
| Uniform | 0.2165 | 0.0763 | 0.0052 |

The dashboard has 32 line segments per circle. Repeating the linked radius-0.05 loop with 64 segments at offsets 0, 0.005 and 0.01 gives differences below 0.005π. This sets a useful precision check on the detuned values. A local gap and the loss of phase quantization do not prove that all crossings elsewhere have disappeared.

## Reproduce

Run **python -B spectral.py** with Node, NumPy and SciPy installed. The default mode recomputes both experiments, checks the symmetry identities and numerical controls and compares the results with spectral.js. Use **python -B spectral.py --write** to regenerate the data, then **python bundle.py** to include the new numbers in the offline app.
