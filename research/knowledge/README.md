# Verification and coverage · 15 December 2026

The source checkout was [4ed7f85664f0313dc08c01c81bc6f154f594e397](https://github.com/fielddynamics/research/commit/4ed7f85664f0313dc08c01c81bc6f154f594e397) on main. The corrections in this change apply on top. The older source_revision in the DAG describes its own provenance. It is not the checkout tested here.

## What is covered

- **32 registered packages.** All primary Python suites passed, with 2,336 reported checks. Counts include overlapping cases, numerical comparisons and repeated identities. They are not counts of independent results. Proof 26's 568 optional projective checks passed separately.
- **18 formalised packages.** All 19 source files compiled directly with Lean 4.36.0 and the Mathlib dependency of the pinned forced-frame project. The extra module is TetrahedralAngle. This shared build checks the sources together. It does not exercise every package's independent Lake configuration or CI workflow.
- **[Formal dependency graph](formal.jsonl).** 662 theorem or lemma declarations and 292 other named declarations with 2,997 links. The exporter read elaborated types and proof bodies. Every source declaration matched a file and line. Axiom collection across exported theorems found only propext, Classical.choice and Quot.sound or subsets thereof. Compiler helpers are traversed to the first located declarations. External Mathlib dependencies are outside this graph. The 954 declarations are not 954 independent mathematical results.
- **[Selected claims](../../GFD_THEOREMS.json).** 57 results and 63 guide dependencies, with 51 links to Lean witnesses across 31 results. These edges describe the exposition. A package dependency can supply context without appearing in the algebraic proof. Empty witness lists mean no witness mapped here. The package Lean audit remains authoritative.
- **[Coverage inventory](coverage.jsonl).** Each line identifies one package in dependency order. Paths are relative to its proof folder. File hashes cover 398 tracked artifacts. The index records section headings, claim candidates, display line ranges, Python functions and Lean declarations. The 299 display matches include alternate renderings and ancillary material. Inline and unlabelled mathematics can be missed. The inventory is a source locator. Hashing, extracting text and passing tests do not certify a line-by-line review. **No package is marked exhaustively studied.** The remaining review is to reconcile every manuscript passage and appendix with its tests and formal scope, starting with the P03 alternative transcription hypotheses and then P01. Retain unresolved cases explicitly.

## Reproduce and resume

Run from the root with Python 3.12, NumPy, SciPy, SymPy, mpmath and pytest. The first two queries demonstrate how to go from a conditional claim to a related formal statement.

```sh
python research/knowledge/query.py GD-1
python research/knowledge/query.py RecursiveFieldClosureResponse.collective_determinant
python research/knowledge/query.py P26
python research/knowledge/passages.py P26 --contains "symmetry does not select"
python proofs/verify_gfd_dag.py
python research/gfd_algebra.py
python -m unittest research.test_gfd_knowledge
python research/knowledge/index.py
python research/knowledge/formal.py
python research/knowledge/checks.py
```

For source text, `python research/knowledge/passages.py all` emits 1,100 passages across 119 Markdown and TeX files. A reconstruction check compared every nonblank source line in sequence. Each result carries its source range, section and delimited maths. This includes historical and optional material. Repeated formulae, TeX macros and inline variables are not distinct theorem claims. Use the node and file together to identify authority.

The index check compares the tracked proof contents and generated handbook to disk. Review changed hashes, claims, scope and downstream links before regenerating. Use `python research/knowledge/index.py --write` to rebuild the index and handbook. For Lean changes install the pinned toolchain and run `bash research/knowledge/build_lean.sh`. This uses a temporary directory, downloads the Mathlib cache and regenerates the formal graph. Recheck the handbook links afterwards. The checked-in shell wrapper consolidates the direct compilation and export commands used in this run.

The graph verifier checks 65 nodes, 127 resolved dependencies, nondecreasing tiers, status ancestry, 20 direct Lean imports and 49 research artifact references. Direct dependent counts are 11 for the polynomial, 8 for P04, 7 each for P23 and P08, 6 for P07 and 5 each for P06, P26 and P13. The count measures graph usage. It cannot establish logical necessity. See [open dependency questions](../../GFD_FRONTIER.md).

## Primary runs

The [check log](checks.jsonl) preserves verifier labels, including repeated parameter cases and historical terminology. These are recorded outputs, not independent evidence for every assertion in their wording. The default checks.py command compares saved counts to the manifest. Use `python research/knowledge/checks.py --run` to rerun the primary and appendix suites and replace the log only after all counts agree. Each command below runs from the linked folder. All listed check counts were compared with output. The first P19 and P27 attempts lacked pytest. Both passed after temporary installation. P22 exceeded a 240-second limit and passed on a full unrestricted-duration rerun. No orbit settings were changed.

| Package | Command | Passed | Lean audit | Selected results |
|---|---|---:|---|---|
| [P03](../../proofs/forced-tetrahedral-frame/README.md) | `python verify_forced_tetrahedral_frame.py` | 36 | [built](../../proofs/forced-tetrahedral-frame/LEAN_AUDIT.md) | FR-1 |
| [P01](../../proofs/half-space-two-bounded-regions/README.md) | `python verify_half_space_two_bounded_regions.py` | 29 | [built](../../proofs/half-space-two-bounded-regions/LEAN_AUDIT.md) | HS-1 |
| [P04](../../proofs/hadamard-cube-frame/README.md) | `python verify_hadamard_cube_frame.py` | 25 | [built](../../proofs/hadamard-cube-frame/LEAN_AUDIT.md) | HD-1 |
| [P02](../../proofs/tetrad-scheme-two-bounded-regions/README.md) | `python verify_tetrad_scheme_two_bounded_regions.py` | 39 | [built](../../proofs/tetrad-scheme-two-bounded-regions/LEAN_AUDIT.md) | RT-1 |
| [P23](../../proofs/recursive-triforce-closure/README.md) | `python verify_recursive_triforce_closure.py` | 214 | [built](../../proofs/recursive-triforce-closure/LEAN_AUDIT.md) | TR-1 |
| [P16](../../proofs/vortices-of-the-stellated-octahedron/README.md) | `python verify_vortices_stellated_octahedron.py` | 81 | — | VO-1 |
| [P06](../../proofs/gram-matrix-tetrad-equation/README.md) | `python verify_gram_matrix_tetrad_equation.py` | 76 | [built](../../proofs/gram-matrix-tetrad-equation/LEAN_AUDIT.md) | GR-1, GR-2 |
| [P24](../../proofs/flywheel-tetrad-geometry/README.md) | `python verify_flywheel_tetrad.py` | 65 | [built](../../proofs/flywheel-tetrad-geometry/LEAN_AUDIT.md) | FW-1 |
| [P05](../../proofs/torsion-regular-representation/README.md) | `python verify_torsion_regular_representation.py` | 36 | — | TS-1 |
| [P10](../../proofs/chiral-holonomy-closed-frame/README.md) | `python verify_chiral_holonomy_closed_frame.py` | 32 | — | HO-1 |
| [P17](../../proofs/walsh-eigenmodes-of-the-cube/README.md) | `python verify_walsh_eigenmodes.py` | 47 | [built](../../proofs/walsh-eigenmodes-of-the-cube/LEAN_AUDIT.md) | WA-1 |
| [P25](../../proofs/tetrad-flywheel-convergence/README.md) | `python verify_convergence.py` | 297 | [built](../../proofs/tetrad-flywheel-convergence/LEAN_AUDIT.md) | CV-1 |
| [P11](../../proofs/bbp-coupling-polynomial-ladder/README.md) | `python verify_bbp_coupling_polynomial_ladder.py` | 61 | — | BB-1 |
| [P12](../../proofs/g-null-rotation/README.md) | `python verify_g_null_rotation.py` | 41 | — | NR-1 |
| [P26](../../proofs/recursive-field-closure-response/README.md) | `python verify_proof26.py` | 532 | [built](../../proofs/recursive-field-closure-response/LEAN_AUDIT.md) | RD-1, RD-2, RD-3, RD-4, RD-5, RD-6, RD-7, RD-8, GD-1, RD-9, RD-10, RD-11, RD-12, AP-1 |
| [P27](../../proofs/collective-tetrad-settlement/README.md) | `python -m pytest -q test_collective_settlement.py` | 90 | — | CS-1, CS-2, CS-3 |
| [P07](../../proofs/constitutive-law-exchange-symmetry/README.md) | `python verify_constitutive_law_exchange_symmetry.py` | 34 | [built](../../proofs/constitutive-law-exchange-symmetry/LEAN_AUDIT.md) | EX-1 |
| [P15](../../proofs/bimetric-lock-constitutive-law/README.md) | `python verify_bimetric_lock_constitutive_law.py` | 64 | — | HR-1 |
| [P18](../../proofs/constitutive-law-tug-of-war/README.md) | `python verify_constitutive_law_tug_of_war.py` | 42 | [built](../../proofs/constitutive-law-tug-of-war/LEAN_AUDIT.md) | EX-2, EX-3 |
| [P08](../../proofs/aqual-energy-functional/README.md) | `python verify_aqual_energy_functional.py` | 24 | [built](../../proofs/aqual-energy-functional/LEAN_AUDIT.md) | AQ-1, AQ-2 |
| [P09](../../proofs/bimetric-two-potential-energy/README.md) | `python verify_bimetric_two_potential_energy.py` | 39 | [built](../../proofs/bimetric-two-potential-energy/LEAN_AUDIT.md) | BI-1, BI-2 |
| [P13](../../proofs/sst-quasi-static-limit/README.md) | `python verify_sst_quasi_static.py` | 26 | — | SS-1 |
| [P14](../../proofs/sst-covariant-time-leg/README.md) | `python verify_sst_covariant_time_leg.py` | 16 | — | SS-2 |
| [P28](../../proofs/isobar-error-floor/README.md) | `python verify_isobar_error_floor.py` | 33 | — | IS-1 |
| [P32](../../proofs/shell-reflection-obstruction/README.md) | `python verify_shell_reflection_obstruction.py` | 40 | — | SH-1 |
| [P19](../../proofs/net-field-rule/README.md) | `python -m pytest -q verify_net_field_rule.py` | 122 | [built](../../proofs/net-field-rule/LEAN_AUDIT.md) | NF-1 |
| [P29](../../proofs/aqual-angular-geometry/README.md) | `python verify_aqual_angular_geometry.py` | 24 | — | AN-1, AN-2 |
| [P31](../../proofs/hadamard-vortex-return/README.md) | `python verify_return.py` | 49 | — | VR-1, VR-2, VR-3, VR-4 |
| [P30](../../proofs/orbital-connection-refinement/README.md) | `python verify_orbital_connection_refinement.py` | 38 | — | OR-1, OR-2 |
| [P20](../../proofs/sst-khronon-preferred-frame/README.md) | `python verify_sst_khronon_preferred_frame.py` | 32 | [built](../../proofs/sst-khronon-preferred-frame/LEAN_AUDIT.md) | KH-1 |
| [P21](../../proofs/sst-mountain-scale/README.md) | `python verify_sst_mountain_scale.py` | 36 | [built](../../proofs/sst-mountain-scale/LEAN_AUDIT.md) | MO-1 |
| [P22](../../proofs/closure-surface/README.md) | `python verify_closure_surface.py` | 16 | [built](../../proofs/closure-surface/LEAN_AUDIT.md) | CL-1 |

## Separate suites

- P11's independent [lattice reduction test](../../proofs/bbp-coupling-polynomial-ladder/extensions/) passed nine checks with fpylll and cysignals.
- P26's `verify_projective_pencil.py` passed 568 checks. The seven inherited verifiers in `sources/` also ran successfully. Their results overlap and are excluded.
- The unregistered flywheel AQUAL draft returned 64 main and 45 supplement passes. Proof 35 returned 56 main, 19 referee and 10 revision passes, and its guide verifier passed. Proof 36 returned 28 exact checks under Node. None is included in the primary total.

## Fresh-session acceptance

Use only [the bootstrap](../../GFD_BOOTSTRAP.md) and follow its references. Record the closed-book answers before opening the derivations. Require a counterexample for every claimed uniqueness step and an explicit distinction between the real Lean determinant, the Hermitian identity and the physical assumptions. The independent algebra tests are reproducible. A blind evaluation by a new session remains outstanding.
