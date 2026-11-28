# Exploratory findings

**50 experiments · 50,121 recorded rows · ten reproducible figures**

The objective of this edition is to examine the mathematical objects already present in GFD, rather than prescribe what a future physical mechanism must do. The findings below refer to the inherited dimensionless models. None is a new observational validation of GFD, a physical calibration, or a modification of an existing proof.

## 1. Four neighbour phases select different Origin responses

![Neighbour phase response](figures/02-neighbour-phase-selection.svg)

E12–E15 and E20 reveal a particularly clean pattern. With total initial norm fixed to one, exciting one, two, three and four equal-phase leaves in the full overlap model gives the following peaks over the 24-unit window:

| In-phase neighbours | Scalar Origin power | Directional Origin power |
|---:|---:|---:|
| 1 | 0.07129 | 0.14951 |
| 2 | 0.14257 | 0.09967 |
| 3 | 0.21386 | 0.04984 |
| 4 | 0.28514 | numerical zero |

The peaks of the common sign pattern and each of the three Walsh contrast patterns isolate scalar and directional sectors respectively. A quadrature pattern `(1,i,-1,-i)` produces a peak axial magnitude of 0.19934 in the full case, 0.15978 in the filtered case. No nonlinear central response was imposed on H36; these are linear graph dynamics and quadratic observables. The axial read is `-i conj(v) × v`, not a measured angular momentum or a new core vortex.

The data motivate an explicit symmetry reduction of the *coupled* Hamiltonian: derive common and contrast transfer functions on the tetrahedral star, then test them on larger open patches and different launch shapes. That is a discovery question, not an acceptance criterion.

## 2. Nonlinear loading has a sharp finite-window crossover

![Nonlinear load](figures/04-nonlinear-loading.svg)

E22 explores the inherited Stage VII balanced stationary vortex. Add a real coherent trial amplitude on inner TetB tile 0, evolve the existing nonlinear Hamiltonian, and measure the gain, core moment, point occupancy and minimum projective fidelity to the starting balanced state. The total initial norm is also held at its baseline value in a separate control.

| Added amplitude | Added-amplitude protocol: min gain / min fidelity | Fixed-norm protocol: min gain / min fidelity |
|---:|---:|---:|
| 0.050 | 0.767 / 0.9962 | 0.774 / 0.9963 |
| 0.055 | −1.461 / 0.7254 | −1.461 / 0.7323 |
| 0.100 | −1.458 / 0.7339 | −1.458 / 0.7326 |

This sharp change survives normalization. It is not merely the extra total norm; the preparation changes the state's shape and energy. The apparent threshold is specific to the 12-unit observation window and chosen perturbation. It could be a separatrix crossing, resonance, or delayed excursion; finer phase/amplitude scans, return maps and long-time integration are appropriate next investigations. It is not yet an established bifurcation, physical matter threshold, or clock effect.

![Stationary branch](figures/03-stationary-branch.svg)

E21 finds a separate structural feature: the candidate top branch requires negative squared norm at sampled gains through 0.32, so those points do not correspond to positive-norm states on that branch. On its positive-norm portion the reduced growth indicator changes sign between 0.82 and 0.87. Explore whether the finite-window crossover is connected to this reduced branch structure; the present data do not establish that connection. E24 also finds no chamber asymmetry for corresponding symmetric trial loads.

## 3. The interaction ledger is structured, but not in a predetermined chronological order

![Ledger hierarchy](figures/05-ledger-hierarchy.svg)

For the four-leaf quadrature launch, the half-owned pair-energy ledger's time-integrated squared norm has approximately 6.38% common, 22.32% channel and 71.30% pair detail in the full-overlap case. Face-detail power is below numerical resolution in that preparation. This is not a statement about a geometric Triforce ledger: the actual recorded indices are local face, local tile and facing remote tile.

The face grade is populated in the two-leaf launch. For that launch, E36 finds maximum face/channel, face/pair and channel/pair cross-correlations at zero lag in the tested ±6-unit window. This observation neither establishes nor rules out the proposed three physical sweeps. It suggests examining phase-conditioned temporal grade structure rather than prescribing the read order.

![Ledger rank](figures/06-ledger-empirical-rank.svg)

The 64-entry time histories have a low *empirical* dimension: 2–7 principal components capture 99% of centered variance across the six tested launch/overlap combinations. PCA is performed on each observed trajectory, not an ensemble of arbitrary microscopic states; this is not a universal sufficient statistic or a new invariant rank. The low dimension invites a follow-up comparing trained subspaces across launches and independent configurations.

![Held-out compression](figures/07-ledger-compression.svg)

E37 trains a ranking of fixed-basis coefficients on the first half of a single trajectory and measures power retained on the second half. The Walsh basis retains 80.19%, 96.72% and 97.31% at 13, 17 and 21 coefficients; coordinate selection retains 94.30%, 95.41% and 95.80%. Other counts are shown in the curve. No special 21 cutoff is established. This is within-trajectory holdout, not cross-preparation generalization.

## 4. Interface choice changes the collective spectrum substantially

![Bloch bands](figures/08-bloch-bands.svg)

The isolated H36 has 14 numerical eigengroups, including the previously studied two fivefold dark groups at E=0 and 2. E03 maps scalar Origin weight to three eigengroups and directional Origin weight to four triply degenerate eigengroups. E19 finds 58 distinct eigengroups in the open full-overlap star and 45 in the filtered star.

E43 samples 100 momenta in a fixed reciprocal-coordinate cube: 48 ordered eigenvalues have sampled width below 10⁻⁸ under filtered overlap, compared with 8 under full overlap. These are observed flat ordered eigenvalues over the sampled points, not proofs of globally flat bands or localized eigenfunctions. E48 shows that at body-diagonal momentum magnitude 0.7, the ten E=2 eigenvalues at the filtered endpoint move outside the 10⁻⁸ window at the first 5% interpolation step toward full overlap. The interpolation is a sensitivity experiment, not a candidate physical gain law.

![Interface-sensitive degeneracy](figures/10-interface-sensitive-degeneracy.svg)

![Continuum stiffness](figures/09-continuum-stiffness.svg)

Both overlap models retain the inherited low-momentum isotropic ground stiffness (0.124295 and 0.105094 at k=.005), while their wider spectra differ. The scalar resolvent dominates the directional resolvent at the lowest band edge in E47. This suggests separately examining the full mode structure and not just the scalar continuum limit. It does not infer gravity or a physical propagation speed.

## 5. Next exploratory investigations

1. **Derive the common/contrast star transfer matrices** from tetrahedral symmetry and compare their predictions with the actual native spectral projectors, then extend the scan to more connected cells.
2. **Map the nonlinear crossover** using a fine phase/amplitude grid, time-to-first-gain-reversal, longer windows and an independent integrator. Investigate whether the selected stationary branch separates the observed trajectories.
3. **Compare ledger subspaces across independent preparations**, including excitation within the central cell and multiple distinct tile modes. Calculate generalization rather than choosing a target rank.
4. **Track Bloch eigenspaces through degeneracies** with projector overlaps, compare Wannier localization and response under exact full or filtered links, and only then investigate larger lattices.

These are invitations to explore patterns the current results suggest. No target value is treated as a law the system must reproduce. See [all 50 individual experiments](EXPERIMENT_REGISTER.md) for the full data, including less striking and null observations.
