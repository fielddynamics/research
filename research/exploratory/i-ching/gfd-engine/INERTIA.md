# Predicting band mass from the response of child tiles

The coarse engine assigns the same lowest-band mass to both port laws. The child tiles explain how the two answers separate. At κ = 1 a static correction to the parent Hamiltonian actually lowers the resolved mass from 4.023 to 3.811. Keeping the energy dependence of that correction raises it to **4.994**, in agreement with the full lattice.

| κ = 1 | Parent D | Frozen D | Parent power Z | Full D | Parent m* | Frozen m* | Full m* |
|---|---:|---:|---:|---:|---:|---:|---:|
| Resolved | 0.12429467 | 0.13120648 | 0.763105 | 0.10012429 | 4.02270 | 3.81079 | 4.99379 |
| Uniform | 0.12429467 | 0.11251580 | 0.774986 | 0.08719819 | 4.02270 | 4.44382 | 5.73406 |

Here D is the quadratic dispersion coefficient and m* = 1/(2D) in lattice units. These values describe the lowest band near zero momentum. The coarse band already has curvature, so memory accounts for a specific correction to an existing effective mass. The calculation leaves the physical units, port law and coupling undetermined.

## The retained and eliminated coordinates

We use the [Study 19 refinement](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer/refine.py), the [two interface rules](UNFOLDING.md) and the [periodic two-site Hamiltonian](SPECTRAL.md) with ω = g = 0. The question about retaining amplitudes follows [Study 10](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/coherent-memory/memory.py). The following Schur calculation applies to the refined periodic engine.

On each of 32 primary tiles per site, take the normalized sum (1,1,1,1)/2 and the other three orthogonal columns of the normalized Walsh matrix. Keep the sum and the four origin coordinates per site. The two-site pair then has 72 retained amplitudes p and 192 contrasts q. In that orthonormal basis write

    H(k) = [ A   B ]        H(k) [p] = E [p]
           [ B†  C ]             [q]     [q]

The A block agrees with the coarse engine for both laws, site by site and bond by bond. The uniform port transmits only the sums. Even so, internal couplings can transfer amplitude to the contrasts. Simply dropping them loses that response.

Eliminate q at a real energy outside the spectrum of C. With G = (E I − C)⁻¹,

    q = G B† p
    S(E,k) p = E p,       S = A + B G B†.

In time the same elimination gives

    i dp/dt = A p(t) + B exp(−iCt) q(0)
              − i ∫₀ᵗ B exp(−iC(t−s)) B† p(s) ds.

The past values of p matter because amplitude can return from q. This linear evolution is reversible. At Γ we solve λ_min(S(E,0)) − E = 0 below the first detail level. There the function is strictly decreasing since S_E = −B G² B† is negative semidefinite. A sign change verifies existence in each case. This procedure finds the lowest mode without using its full-lattice energy as input. Modes at poles of G require a separate treatment.

## Why the derivative predicts the correction

For a unit parent eigenvector u at the root E₀, the reconstructed vector has squared norm

    ||u||² + ||G B† u||² = u†(I − S_E)u = 1/Z.

Thus Z is exactly the fraction of the normalized mode's power in the parent sector, including origins. Freeze E at E₀ while allowing all blocks to vary with momentum. For the simple lowest eigenvalue λ of S, define D_frozen by λ(E₀,k) = E₀ + D_frozen k² + O(k⁴) along a unit ray. Real hopping makes the branch even about Γ. Expanding λ(E(k),k) = E(k), using λ_E = u† S_E u, yields

    D_full = Z D_frozen,        m*_full = m*_frozen / Z.

At κ = 1 the resolved and uniform masses increase by 31.0% and 29.0% respectively relative to freezing. The three curves in the experiment compare A alone, S at fixed E₀, and the self-consistent response. The frozen curve depends on momentum even though its energy argument is fixed.

To compute the derivatives, stack R = [I, G B†] vertically with I on top, and write W for the bottom 192 rows of H′R. At fixed energy the derivatives are

    S′ = R†H′R,      S″ = R†H″R + 2 W†G W.

For eigenpairs (λⱼ,uⱼ) of S(E₀,0) in increasing order with u₀ = u,

    D_frozen = u†S″u / 2 + Σⱼ>₀ |uⱼ† S′u|² / (λ₀ − λⱼ).

The parent result uses A in place of S. The [direct mass test](MASS.md) instead differentiates the entire 264-coordinate eigenproblem.

## Reproduction and independent checks

Run `python -B inertia.py` to recompute all curves and compare them with inertia.js. Add `--write` to refresh the dashboard. The calculation uses Node, NumPy and SciPy.

* Extract the blocks from separate fine and coarse five-site engine runs. Verify orthogonality, the retained site block and all four retained port blocks.
* At both laws and all ten κ values from 0.25 through 3, check the matrix energy derivative by a centered difference with step 10⁻⁵. Verify I − S_E = R†R, the reconstructed eigenpair and Z against a full eigenvector.
* Build a second Hamiltonian from the GFD64 reference and the integer interface table via [mass_audit.py](mass_audit.py). At κ = 1 compare all 264 eigenvalues at Γ and at k = 0.37(1,2,3)/√14, to absolute tolerance 10⁻¹⁰.
* For each coupling and law independently compute all three curvatures from energy differences along (1,2,3)/√14. Use steps 0.005 and 0.01 and Richardson extrapolation. This check uses the direct full Γ energy and a dense linear solve to evaluate the frozen operator. The maximum absolute discrepancy across 60 coefficients was 2.12 × 10⁻¹⁰ on the reference run, against a tolerance of 5 × 10⁻⁹.
