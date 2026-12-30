# Effective mass and transfer into the lowest mode

We measure two different quantities. The curvature of a dispersion band defines a dimensionless effective mass. The dynamics can also change the fraction of the field that occupies that band. A change in occupancy alone does not generate the curvature.

## Band curvature

Use the periodic two-site Hamiltonian [defined here](SPECTRAL.md), with the four port blocks of the [refined engine](MODEL.md). At Γ all four phases equal one. In units with ℏ = 1, write the lowest eigenvalue along a unit vector n as

    E(k n) = E₀ + D k² + O(k⁴),    m* = 1/(2D).

For the normalized real ground mode u, let H′u = i d and solve (H − E₀)z = d orthogonal to u, with derivatives at Γ. Differentiating the eigenvalue twice gives

    D = uᵀH″u / 2 − dᵀz.

The first term includes the second derivative of each bond phase. The second includes mixing with all other bands. In mass.js we compute u by shifted power iteration and z by projected conjugate gradients. Tetrahedral symmetry makes the quadratic term isotropic. The independent audit diagonalizes the reference matrix at displaced momenta along (1,2,3)/√14 and extrapolates from 0.005 and 0.01. Across ten couplings and two laws, the maximum absolute discrepancy in D was 2.12 × 10⁻¹⁰.

At κ = 1 the resolved value is **4.99379** and the uniform value is **5.73406**. Changing resolved κ to 0.95 and 1.05 gives about 5.148 and 4.853. This reproduces the earlier GFD Lattice Measurements curvature test. It gives no evidence that the value five is quantized.

## Can evolution populate this mode?

Use the resolved model at κ = 1, ω = 0. Repeat one 264-amplitude state periodically, so the trajectory stays in the Γ sector. In each preparation normalize the total squared norm to one. Measure f(t) = |u†ψ(t)|² every 0.05 through t = 8 for g = 0, 1 and 2. The probe always uses the same linear u. The nonlinear term uses the optional placement of the Study 22 vacancy law on disjoint contact pairs within each chamber.

| Preparation | Initial f (%) | Largest sampled f at g = 2 (%) |
|---|---:|---:|
| Scalar origins with u removed | ≈ 0 | 0.00380672 |
| Scalar origins | 3.9065 | 4.13915 |
| Equal tiles | 61.686 | 61.71575 |
| TetB contrast | ≈ 0 | < 10⁻²⁸ |
| Prepared u | 100 | 100 |

The orthogonal preparation subtracts u(u†ψ) before normalization. Linear evolution keeps the projection zero. With g = 2 its share rises and falls, ending at about **0.00007625%**. The transfer therefore depends on both the input and the interaction. These inputs do not test relaxation from a spatially localized packet.

## Energy bound for all times

For disjoint pairs (a,b), define r² = (|a|² + |b|²)/2. Unit norm implies Σr² ≤ 1/2. The expansion Wex(r) = Σₙ≥₃ rⁿ/n has nonnegative terms. For each n ≥ 3, Σrⁿ ≤ (Σr²)^(n/2). Hence at g ≥ 0 the total excess energy satisfies

    V = 4g Σ Wex(r) ≤ 4g Wex(1/√2) = Vmax.
    Einit ≤ E₀ f + Emax (1 − f) + Vmax
    f ≤ (Emax + Vmax − Einit)/(Emax − E₀).

Here Emax is the largest eigenvalue of the linear Γ Hamiltonian. With the orthogonal input at g = 2 the upper bound is **50.24848%**. This excludes total capture at any time under these assumptions. The bound is loose and says nothing about whether it can be approached. The separately prepared high-amplitude TIME orbit has a different norm.

## Validation

Run `python -B mass_audit.py`. The check rebuilds both Hamiltonians from the GFD64 reference and the port table, verifies the ground vector against a dense eigensolve, and integrates the complex nonlinear field with SciPy DOP853. It checks all 161 samples for each of 15 trajectories against predictions from conservation at g = 0 and against the independent integrator at g > 0. The largest discrepancy in occupancy was below 8 × 10⁻¹⁰ percentage points. The script also evaluates the energy ceiling from the reference spectrum.
