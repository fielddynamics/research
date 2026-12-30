# A long-wavelength test of GFD Field Lab v3

Open [the self-contained viewer](emergence/wave-packet.html) to compare the actual lattice evolution with a free Gaussian envelope. This supplement uses a copy of the v3 kernel at local commit 9c78eef. The interactive viewer replays precomputed lattice states.

## What emerged

The isolated bottom band near zero wave vector has positive, isotropic curvature. Removing its constant phase gives a free Schrödinger envelope to second order in wave number. The microscopic dynamics already assume a first-order complex Hamiltonian law. The emergent part is the scalar, nearly isotropic continuum equation and its effective mass, conditional on the model.

| Interface | Energy at zero | Gap there | D | Effective mass 1/(2D) |
|---|---:|---:|---:|---:|
| Resolved | −9.652515 | 0.673005 | 0.10012429 | 4.993793 |
| Uniform | −9.553612 | 0.532362 | 0.08719819 | 5.734064 |

The resolved rule increases D by 14.82%. The quadratic law itself also occurs under uniform coupling. The two rules predict different coefficients and direction dependence at shorter wavelengths. For the resolved rule at |k| = 0.8, the energy shift divided by |k|² is about 0.09815 along an edge and 0.09237 along a body diagonal. At |k| = 0.005 the two results differ by less than 0.0000002.

## Calculation

The [experiment](emergence/packet.py) asks the JavaScript engine for the five-cell star with unit coupling, no depth term and no nonlinear term. It repeats the actual four port matrices periodically on the overlapping-origin diamond lattice. Periodicity extends the finite demonstration. One primitive cell has two complete fields with 264 complex amplitudes.

With H the 132-coordinate local block and Mᵢ the four signed bond blocks extracted from the engine, the Bloch matrix has diagonal blocks H and off-diagonal blocks C(k) and its adjoint, where

    C(k) = Σᵢ Mᵢ exp(i k·sᵢ).

Near k = 0 the nondegenerate eigenvalue is analytic. Real hopping gives E(k) = E(−k). The tetrahedral symmetries forbid mixed quadratic terms and equate diagonal terms. Thus E(k) = E₀ + D|k|² + O(|k|⁴). For normalized zero-momentum eigenvectors uₙ, define Hₐ and Hₐᵦ as first and second derivatives of the Bloch matrix at zero. The code evaluates half the energy Hessian by second-order perturbation theory.

    Dₐᵦ = ½ ⟨u₀,Hₐᵦu₀⟩ + Re Σₙ₍ₙ≠₀₎ ⟨u₀,Hₐuₙ⟩⟨uₙ,Hᵦu₀⟩ / (E₀−Eₙ).

The tensor agrees with D times the identity to within 10⁻¹². Direct diagonalization along three directions cross-checks the curvature. After removal of the carrier phase the leading envelope obeys i∂ₜA = −D∇²A. In the model convention ℏ = 1, the corresponding band mass is 1/(2D). Neither a particle identity nor a physical unit conversion follows.

## Packet test

The packet is uniform in the two transverse coordinates, periodic across 384 x planes and prepared entirely in the lowest band. A Gaussian momentum amplitude exp[−σ²(k−k₀)²] multiplies the band eigenvectors with phases aligned to the zero-momentum eigenvector. The exact band dispersion evolves the amplitudes. The inverse transform includes the one-plane offset of the second sublattice. The recorded plane power sums all 132 internal squared magnitudes.

The continuum comparison uses the nominal starting σ and no fitted parameters from the evolving packet.

    Predicted center = 2 D k₀ t
    Predicted width = √(σ² + (Dt/σ)²)

At t = 360 with σ = 8, k₀ = 0 and resolved coupling, the lattice width is 9.184666 and the prediction is 9.181523. The difference relative to the prediction is 0.0342%. The initial lattice width is 8.005436 because the internal eigenvectors change with momentum. At k₀ = 0.18 and the same width, the center reaches 12.94085 against a prediction of 12.97611. All times and lengths are dimensionless.

The independent spatial check uses a sparse 50,688-coordinate matrix acting directly on the 384 planes. At t = 2 the norm difference from the Fourier calculation was below 3.1 × 10⁻¹⁴ for the moving σ = 4 packet under either law. This tests implementation consistency. The continuum comparison is internal to the same physical assumptions, with no empirical calibration. Generic localized preparations can populate multiple bands and require a separate analysis.

## Reproduction

Install Node 20+, Python 3.10+, NumPy and SciPy. From this folder run the following command.

    python -B emergence/packet.py

It rebuilds the viewer from its template, the [directional spectrum](emergence/dispersion.csv) and the [packet measurements](emergence/packets.csv). The total_variation column is half the sum of absolute differences of plane powers from the continuum density sampled at unit spacing. For the optional browser test install Playwright and Chromium, set CHROMIUM if needed and run the following command.

    python -B emergence/browser_check.py
