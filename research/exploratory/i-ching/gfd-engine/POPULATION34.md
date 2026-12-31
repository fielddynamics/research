# When does the cell generate a missing sector?

**One pure sector stays pure. Two sectors can excite the third through the existing nonlinear contact law.** A single A012 launch already has one third of its initial power in each sector, even though all its initial currents vanish.

## Whole-cell convention

Let ζ = exp(2πi/3). Use the [I Ching register](WALK32.md) rotation R(a,b) = (b,a XOR b), implemented by 0 → 0, 1 → 3 → 2 → 1 on each base-four digit. On TIME it cycles the three signed Pascal tiles A012 → A031 → A023. The sector m satisfies z(Ri) = ζᵐ z(i), i.e. a positive phase step for m = +1. Expressed as a permutation of basis vectors rather than a pullback this eigenvalue is conjugated.

Each 64-tile chamber has one fixed address and 21 triples, giving dimensions (22,21,21). Rotate each signed axial triple X → Z → Y so that the corner incidence follows the tetrahedral labels. The whole isolated cell therefore has dimensions (46,44,44) including both chambers and the six-site core. At every index project with

    (Pₘ z)(i) = [z(i) + ζ⁻ᵐ z(Ri) + ζᵐ z(R²i)]/3.

All reported fractions use ‖Pₘ z‖² divided by the initial whole-cell power. This avoids confusing transfer to the core with sector loss.

## Why pure sectors persist

The rotation commutes with the linear Hamiltonian. It permutes the nonlinear contact pairs, preserving their two-site radii, and the force commutes with an overall phase. Thus for a pure input the rotated trajectory and the trajectory multiplied by ζᵐ solve the same initial-value problem. Uniqueness forces them to coincide while the contact radii stay below capacity. The code verifies every matrix entry and contact pair under the permutation. In the invariant sector the two triples of equal axial amplitudes preclude directed current around any triangle. This argument concerns an isolated symmetric cell. An incident signal at a specific port may break its symmetry.

## Exact onset of nonlinear mixing

Superpose the normalized 0 and + modes with equal coefficients on the TIME orbit. With total amplitude A = 0.75 the three entries are A(1+ζʲ)/√6, j = 0,1,2. The paired tiles are empty and the three occupied-site contact radii are 2r,r,r with r = A/√12. For h(r) = r/(1−r) and unit contact strength the common term h(r)z stays within sectors 0 and +. The extra term [h(2r)−h(r)]z₀ on just the first site projects one third of its squared norm into sector −. Since the linear Hamiltonian cannot populate − at first order, the leading missing fraction is

    ‖P₋ z(t)‖² / A² = (2/9)[h(2r)−h(r)]² t² + O(t³).

The predicted coefficient is 0.05278507544. Stepping to 0.0001 gives 0.05278506790 for the fraction divided by t².

## Numerical controls

Run `node population34.js` from the engine folder. The full corner cell starts empty outside chamber A. Normalize each launch to power 0.5625. Sample 400 times at intervals of 0.02 through t = 8. The table gives final fractions.

| Initial mode amplitudes (0,+,−) | Contact strength | Invariant | Positive | Negative |
|---|---:|---:|---:|---:|
| (1,1,1) single A012 | 1 | .337979 | .340689 | .321333 |
| (1,1,0) | 1 | .495566 | .493907 | .010528 |
| (1,1,0) | 0 | .500000 | .500000 | 0 |

Each pure input retained its sector, with leakage below 10⁻²⁸. Perturbing the invariant launch with a + amplitude of 10⁻³ or 10⁻⁶ gave peak rotating power about 1.046 times its initial rotating power in both trials. The perturbation remains small in this window. This does not settle long-time stability. Halving the step between observations changed the two-mode final fractions by less than 10⁻¹². The tests check energy and total projected power against launch values.
