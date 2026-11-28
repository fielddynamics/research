# Verification and claim register

**28 November 2026 — consolidation audit**

The original numerical and symbolic models were not retuned. The research claims in this volume were checked against the source-derived H36 matrix and the earlier EM and exploratory studies. The checks do not amount to experimental validation or a rerun of the entire upstream repository.

## Executions

| Execution | Outcome | Evidence |
|---|---|---|
| Earlier full test library | 273/273 passed | [fresh pytest log](verification/previous-library-pytest.log) |
| Included standalone exploratory suite | 50/50 passed; raw observations regenerated | [standalone log](verification/exploratory-standalone.log), [raw data](studies/exploratory-field-dynamics/results/) |
| Twelve initial EM algebra studies | All completed, exit zero | [EM verifier log](verification/em-algebra.log) |
| Paired-face exact verifier | All checks completed, including all 144 Origin resolvent entries | [paired verifier log](verification/paired-face.log) |
| New independent synthesis suite | 11/11 passed | [pytest log](verification/pytest.log) |

The 50 standalone cases are included in the earlier 273 cases, so do not add them to obtain a count of distinct tests. The EM study and paired verifier contain multiple assertions each; neither count represents independent discoveries. The historical 150 DFP test-class index is not a record of executing those classes. No new Lean build was attempted.

## New synthesis test-by-test register

| ID | Question and independent method | Acceptance / scope |
|---|---|---|
| 01 | Reconstruct H36 from paired analytical block formulas versus the triangle-incidence generator | Every matrix entry agrees exactly; 128 bonds. Conditional graph result. |
| 02 | Relabel four pairs in every permutation and transform the polar triplet | Full H preserved, inversion commutes and has trace −2. No unique TIME face chosen. |
| 03 | Compare projected full propagator moments through order 12 with the reduced chains | Entrywise agreement within stated numerical tolerance. Complements exact Lanczos proof. |
| 04 | Compute exact rational Krylov ranks and test closure under H | Ranks 15 and 26, nested row spaces and invariant complements. Isolated model only. |
| 05 | Evaluate all transfer entries at three complex spectral values | Agreement with independent linear solve. Complements symbolic rational identity. |
| 06 | Compute the static projected response and derivative via a Hermitian pseudoinverse | Both static entries 1/8, distinct derivatives −59/192 and −21/64. Not the full inverse of H. |
| 07 | Compress the chamber sign to full degenerate eigenspaces; verify exchange isometry and simulate full matrix exponential | Five exact 0↔2 doublets; q(t)=cos(2t) for prepared equal superposition. Not physical charge. |
| 08 | Select scalar and polar eigenmodes using spectral projections and evolve over a full slow beat | Analytic polar bilinear agrees with full evolution; constant Origin intensity. No physical clock unit. |
| 09 | Calculate two-cell matrix powers independently for both interface kernels and every face | Leading cubic block is rank one and equal for both kernels; earlier powers vanish. No finite causal speed inferred. |
| 10 | Transform phase-dependent polar and axial reads under proper and improper rotations | Correct covariance, orthogonality and capacity inequality for these particular reads. Not general Maxwell identities. |
| 11 | Compare geometric triangle ownership with paired-port ownership, including exact dark eigenspaces | Signs differ on the eight central tiles; agree on both five-dimensional dark eigenspaces. The port-side read also has vanishing energy-eigenspace compression numerically. |

Every test includes a docstring, source-derived fixture or independent calculation, and numerical tolerances where needed. Tests 01, 04 and 07 include exact integer or rational calculations; symbolic paired verifier independently checks the reduced-chain intertwining and full characteristic polynomials. Test 07 checks the dephasing numerically in addition to the exact EM04 result. The previous standalone exploratory tests assert numerical integrity, not scientific outcomes.

## Corrections discovered in this pass

1. **Port-side versus geometric ownership:** the original paired derivation grouped three lateral tiles and a central triangle by apex-normal port. The central tile originates in the opposite geometric tetrahedron. All paired block formulas remain valid in that indexing. Chapter 01 documents the eight actual indices; Chapter 04 separates Q and Q_port. The archived originals are retained with a navigation note directing the reader to the corrected dictionary.
2. **Static response is not dynamical equivalence:** equal zero-frequency projected response does not identify the scalar and polar modes. The derivatives are different and have been independently recomputed.
3. **Slow interference is not a clock derivation:** the ~905.348-unit envelope is verified on a deliberately coherent pair of eigenmodes. It is a result for this preparation, not a universal oscillation.
4. **Identical dimensions are not identical spaces:** the 21 dark dimensions, the recursive 21 reader count and Proof 26's 21-dimensional contrast flag are not identified. No map between them has been derived.

## Scope of the EM synthesis

- Maxwell from the SST is conditional on the inherited action; the Clifford cube gives a representation of Maxwell, not an independent derivation from H36. The previous upstream notes were read, not copied or rerun. EM01–EM12 were rerun in this package.
- The Berry curvature, signed cube holonomy and graph gauge current are distinct mathematical objects pending a native electromagnetic dictionary.
- Fine-structure and electroweak numerical comparisons retain the earlier stated benchmark inputs; no latest-data claim. The G expression is the framework's derived formula [D], with its premises stated in the root README; this volume establishes no new normalization.
- Stage VII nonlinear loading is a separate model; the finite-window crossover was reproduced by the exploratory suite, not established as a bifurcation.
- Neither the physical TIME face nor a conserved microscopic electric charge, photon polarization map, three-sweep controller or fully covariant coupled-cell dynamics is derived in this volume.

The source register and individual chapter links identify the underlying research. The 273-case suite is not included in full (only its 50 exploratory cases are bundled), but the fresh execution log is preserved.
