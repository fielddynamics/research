# Sharp current ambiguity with equal site powers

For the isolated linear GFD64 cell, reversing **one** signed Pascal amplitude can separate two loop currents by as much as **1/√2 ≈ 0.707107** even when every site power agrees at every time. One pair attains this bound on all eight oriented loops simultaneously. The energy-6 example in [Five amplitudes](QUOTIENT.md) reaches √(3/8) ≈ 0.612372. A second visible mode at energy 2 supplies the missing contribution.

## Statement and conventions

Use the [Study 19 Hamiltonian](MODEL.md) on 132 coordinates at g = ω = 0. Take one of the two [signed Pascal patterns](CIRCULATION.md),

    s₅ = (χ,−χ,0),      s₁ = (χ,χ,0),      Hsₑ = e sₑ,      ‖sₑ‖² = 48.

Fix e = 5 or e = 1. Put S = sₑ/√48. Consider **any** two unit-norm inputs ψ± = z ± a S. The common part z can be complex and need not be visible to the parent read. A common phase makes a real and nonnegative. Assume their site powers agree on an open time interval. Evolution is by exp(−itH). For every time and each of the eight face loops,

    |Jℓ(ψ+,t) − Jℓ(ψ−,t)| ≤ 1/√2.

The parent amplitude histories coincide automatically because S has zero parent projection. The proof needs the site-power equality only on the 48 sites supporting S. Equality of those powers on finitely many samples alone is insufficient. The theorem concerns a difference of currents. Each member of the maximizing pair below reaches magnitude 1/(2√2).

## Two visible channels from local bonds

Use tile indices (f,c,u) as in [the model](MODEL.md). Define real patterns b and h with zero origin and opposite amplitudes on TetB relative to TetA.

    b_A = [f=c] (1 − 2[u=f]),       h_A = [f=c] (1 + 2[u=f]).

Here h is the energy-2 vector also denoted c in the two-mode construction. Direct application of H gives

    Hb = 6b,     Hh = 2h,     bᵀh = 0,     ‖b‖² = 32,     ‖h‖² = 96.

Let Jℓ(x + iy) = xᵀ Rℓ y, where Rℓ has entries −2Hᵢⱼ along the directed loop edges and opposite entries on the reversed edges. The TetA face-zero loop has the segment

    010 → 012 → 003 → 021 → 020.

The Pascal values on it are (0,−1,0,+1,0). Both b and h have values (0,0,+1,0,0). The two edges touching 003 each have −2Hᵢⱼ = 4. Thus the four contributions to bᵀ Rℓ s₅ and hᵀ Rℓ s₅ are 0,4,4,0. Cycling the three nonzero labels gives the next two segments. XOR translation preserves the signs on every face. Both patterns reverse sign together on TetB for e = 5. For e = 1 only the visible pattern reverses. Therefore

    bᵀ Rℓ sₑ = hᵀ Rℓ sₑ = 24 σℓ,

where σℓ = −1 on TetB when e = 1, and +1 otherwise. The normalized vectors B = b/√32 and C₂ = h/√96 have couplings σℓ√(3/8) and σℓ√(1/8) to S. The relative weight comes from their different norms despite identical active bond entries.

## Why no third mode can increase the separation

Let C select the 48 signed sites and put A = 2H. The largest H-invariant space whose amplitudes vanish at those sites is

    D = span{b, h, d₁, d₂}.

The two remaining modes have d_A = [f=c] w[f XOR u], opposite d_B and zero origin. Take w = (0,1,−1,0) and (0,1,0,−1). They satisfy Hd = 5d and dᵀ Rℓ sₑ = 0 for both signs. These four independent vectors vanish on the selected sites forever. Conversely the vertical stack of C Aʲ for j = 0 through 5 has rank at least 128, leaving at most four dimensions.

The harder case permits z to overlap S. Write z = x + iy. If a = 0 there is no separation. Otherwise equal site powers give the exact identity

    C Re[exp(−it(H−eI)) z] = 0.

This follows by expanding the difference of the two squared magnitudes at each signed site and dividing by 4a Sᵢ. Analyticity extends the identity to all t. Set K = 2(H−eI). The even derivatives at zero force C K²ʲ x = 0. The odd derivatives force C K²ʲ⁺¹ y = 0. The following lower bounds are ranks of the cumulative row stacks.

| Blocks added in order | j = 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| C Aʲ | 48 | 83 | 110 | 123 | 127 | 128 |
| e = 5, even | 48 | 94 | 116 | 126 | 127 | 128 |
| e = 5, odd | 47 | 90 | 112 | 122 | 123 | 124 |
| e = 1, even | 48 | 88 | 116 | 126 | 127 | 128 |
| e = 1, odd | 47 | 87 | 115 | 125 | 126 | 127 |

All rows are integral. Elimination modulo the prime 1009 certifies nonzero minors over the rationals. Each final bound is attained because the following subspaces already lie in the respective kernels.

* Both even kernels contain D and so equal D.
* The odd kernel at 5 contains span{b,h} plus the entire six-dimensional energy-5 eigenspace, including d₁,d₂. The total dimension is eight.
* The odd kernel at 1 contains D plus the one-dimensional energy-1 eigenspace. The total dimension is five.

Every vector in the equal-energy eigenspace has zero bilinear pairing with S on all eight loops, by the [common-kernel calculation](QUOTIENT.md) and the independent rational check below. The two disjoint d modes also pair to zero. Thus even for complex z only B and C₂ can affect the **difference** of the currents. No assumption about spatial symmetry of z was used.

## Sharpness and a preparation

Rotate both fields by exp(iet) so S is real and stationary. Write y(t) = Im[exp(−it(H−eI)) z]. Then

    ΔJℓ(t) = 2a Sᵀ Rℓ y(t)
    |ΔJℓ(t)| ≤ 2a ‖z‖ √(3/8 + 1/8) ≤ 1/√2.

The first inequality uses the orthonormal channels and the exclusions above. Adding the two norm constraints gives a² + ‖z‖² = 1. Equality requires equal power in the common and reversed parts, with the common quadrature aligned with the two couplings at the measurement time.

Choose W = (√3 B + C₂)/2 = (3b + h)/(2√96). This is simply +1/√24 on TetA sites f=c≠u, −1/√24 on the corresponding TetB sites and zero elsewhere. Take ψ± = (W ± S)/√2. The support of the evolving W never overlaps S. All initial currents and all infinite-time mean currents are zero. The exact oriented separation is

    ΔJℓ(t) = σℓ [3 sin((6−e)t) + sin((2−e)t)] / (4√2).

For the opposite Pascal pattern at energy 5 this becomes sin³(t)/√2 on all eight loops. At t = π/2 both frequencies contribute with the same sign. The equal-chamber pattern at energy 1 also attains the bound in magnitude, with the TetB sign reversed. Replacing W by B gives the earlier separation σℓ√(3/8) sin((6−e)t). Thus √(3/8) is optimal when the common part must be a single eigenmode, while the full disjoint invariant space permits the larger value.

## Scope and verification

The one-sign assumption matters. Reversing (s₅ + s₁)/√96 instead of one S, with the same W, yields separation 1 on TetA and 0 on TetB at π/2. The site powers still agree. The theorem also assumes this exact Hamiltonian and loop convention. It supplies no bound for general nonlinear or coupled-cell dynamics.

Run `python sharp_bound.py` with NumPy, SciPy and SymPy, assertions enabled. The script rebuilds H from [the independent GFD64 reference](reference/gfd64/model.py), checks the segment terms on all loops, certifies the ranks and evaluates the equal-energy kernels over the rationals. It then evolves all 132 amplitudes by an independent eigensolve, checking the parent amplitudes, site powers and all eight currents at 241 times for both visible preparations and both signs. The final check covers the two-sign counterexample.
