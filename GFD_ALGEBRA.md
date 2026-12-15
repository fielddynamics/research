# GFD algebra by result

Generated from [the claim registry](GFD_THEOREMS.json). Edit the registry and run `python research/knowledge/index.py --write`. [T] identifies mathematics and [D] marks conditional physical deductions. Test links open package suites. See each Lean audit for the precise subset formalised.

J denotes the all-ones matrix unless redefined. M has the four sign vectors as columns in the frame entries. All counts and normalised shares are dimensionless.

## FR-1 · Forced Gram [T]

`G=(c²−β)I+βJ, β=−c²/3`

Four legs, not all identical, in R³, common off-diagonal product and common norm c>0 under (M). Do not infer the magnitude reading from Lorentz signature alone.

[P03_forced_frame · The Forced Gram Matrix](proofs/forced-tetrahedral-frame/forced_tetrahedral_frame.tex) · [test 1](proofs/forced-tetrahedral-frame/verify_forced_tetrahedral_frame.py)

Inputs · stated premises only

Used by · HS-1, HD-1

Lean · [`forced_gram`](proofs/forced-tetrahedral-frame/lean/ForcedTetrahedralFrame.lean#L268)

## HS-1 · Bounded signs [T]

`v=Mᵀx, sum v=0, σᵢvᵢ≤1`

Centred spanning sign frame with columns of length √3. Only the two uniform sign choices are bounded. Their overlap is the unit l¹ ball.

[P01_half_space · Four Planes](proofs/half-space-two-bounded-regions/half_space_two_bounded_regions.tex) · [test 1](proofs/half-space-two-bounded-regions/verify_half_space_two_bounded_regions.py)

Inputs · FR-1

Used by · RT-1, VO-1, TR-1

Lean · [`classification`](proofs/half-space-two-bounded-regions/lean/HalfSpaceTwoBoundedRegions.lean#L211) · [`mixed_unbounded`](proofs/half-space-two-bounded-regions/lean/HalfSpaceTwoBoundedRegions.lean#L186)

## RT-1 · Orientation roots [T]

`det e=±√(det g/det η)`

Real invertible tetrad, η=diag(−1,1,1,1), fixed time orientation. Parity exchanges orientation classes. The metric does not select a physical second sector.

[P02_tetrad_scheme · The Tetrad Equation Is Quadratic](proofs/tetrad-scheme-two-bounded-regions/tetrad_scheme_two_bounded_regions.tex) · [test 1](proofs/tetrad-scheme-two-bounded-regions/verify_tetrad_scheme_two_bounded_regions.py)

Inputs · HS-1

Used by · GR-1

Lean · [`two_roots`](proofs/tetrad-scheme-two-bounded-regions/lean/TetradScheme.lean#L145)

## HD-1 · Cube frame [T]

`H=[1ᵀ; M], HHᵀ=4I`

Magnitude reading (M), c=√3, axes chosen along cube coordinates. H/2 is orthogonal. Arbitrary rotations need not preserve the sign alphabet.

[P04_hadamard_frame · The Frame Is a Hadamard Matrix](proofs/hadamard-cube-frame/hadamard_cube_frame.tex) · [test 1](proofs/hadamard-cube-frame/verify_hadamard_cube_frame.py)

Inputs · FR-1

Used by · HO-1, VO-1, WA-1, ALG-001, RD-3, CS-2, VR-1

Lean · [`HhatT_Hhat`](proofs/hadamard-cube-frame/lean/HadamardCubeFrame.lean#L84) · [`normalise_hadamard`](proofs/hadamard-cube-frame/lean/HadamardCubeFrame.lean#L226)

## GR-1 · Cross Gram [T]

`MᵀM=4I−J, Mᵀ(−M)=−4I+J`

Matched labels, (M), real antipodal frames. A single Gram cannot recover the orientation.

[P06_gram_matrix · Part I](proofs/gram-matrix-tetrad-equation/gram_matrix_tetrad_equation.tex) · [test 1](proofs/gram-matrix-tetrad-equation/verify_gram_matrix_tetrad_equation.py)

Inputs · RT-1

Used by · GR-2, HO-1, CV-1, ALG-001

Lean · [`lemma1`](proofs/gram-matrix-tetrad-equation/lean/GramMatrixTetradEquation.lean#L44) · [`lemma2`](proofs/gram-matrix-tetrad-equation/lean/GramMatrixTetradEquation.lean#L48)

## GR-2 · Connection split [T]

`4×10+4×6=64`

Four frame labels, symmetric and alternating combinations of the lower pair. The components depend on basis. Coordinate torsion alone cannot label the two frames.

[P06_gram_matrix · Part IV](proofs/gram-matrix-tetrad-equation/gram_matrix_tetrad_equation.tex) · [test 1](proofs/gram-matrix-tetrad-equation/verify_gram_matrix_tetrad_equation.py)

Inputs · GR-1

Used by · TS-1

Lean · [`lemma6`](proofs/gram-matrix-tetrad-equation/lean/GramMatrixTetradEquation.lean#L519) · [`cautions`](proofs/gram-matrix-tetrad-equation/lean/GramMatrixTetradEquation.lean#L572)

## TS-1 · Regular character [T]

`χ(id)=24, χ(σ≠id)=0`

(M) and simultaneous permutation of the frame slots in V⊗Λ²V. The sign representation of label permutations differs conceptually from spatial inversion.

[P05_torsion_s4 · The Regular Representation](proofs/torsion-regular-representation/torsion_regular_representation.tex) · [test 1](proofs/torsion-regular-representation/verify_torsion_regular_representation.py)

Inputs · GR-2

Used by · no further indexed step

## HO-1 · Chiral loop [T]

`cos Θ ∈ {−4639/6561,−5983/6561}`

Prescribed chiral transport on Hamiltonian cube cycles. Uniform transport returns identity in SO(3). A change of starting point only conjugates the loop.

[P10_chiral_holonomy · Chiral Transport](proofs/chiral-holonomy-closed-frame/chiral_holonomy_closed_frame.tex) · [test 1](proofs/chiral-holonomy-closed-frame/verify_chiral_holonomy_closed_frame.py)

Inputs · HD-1, GR-1

Used by · no further indexed step

## VO-1 · Axis node [T]

`ψ(gv)=ωψ(v), gv=v ⇒ ψ(v)=0`

Order-three axis, nontrivial character ω, complex amplitudes. A node alone cannot certify nonzero circulation. Conjugation reverses the current of a real hopping model.

[P16_vortices · General lemmas](proofs/vortices-of-the-stellated-octahedron/vortices_of_the_stellated_octahedron.tex) · [test 1](proofs/vortices-of-the-stellated-octahedron/verify_vortices_stellated_octahedron.py)

Inputs · HS-1, HD-1

Used by · VR-1

## WA-1 · Cube spectrum [T]

`Lχ_S=2 card(S) χ_S`

Unweighted cube, Walsh sign products, L=3I−A. Translation symmetry diagonalises a kernel. Full grade degeneracy additionally needs coordinate symmetry.

[P17_walsh_eigenmodes · The Walsh functions](proofs/walsh-eigenmodes-of-the-cube/walsh_eigenmodes_of_the_cube.tex) · [test 1](proofs/walsh-eigenmodes-of-the-cube/verify_walsh_eigenmodes.py)

Inputs · HD-1

Used by · no further indexed step

Lean · [`cube_graph`](proofs/walsh-eigenmodes-of-the-cube/lean/WalshEigenmodes.lean#L229)

## TR-1 · Pointing [T]

`ε(i,j,k)=(−1)^([j=i]+[k=i])`

Three ordered four-way addresses with the manuscript labelling. There are 40 positive and 24 negative leaves. The depth sign is a separate operator.

[P23_triforce_closure · Addresses and pointing](proofs/recursive-triforce-closure/recursive_triforce_closure.tex) · [test 1](proofs/recursive-triforce-closure/verify_recursive_triforce_closure.py)

Inputs · HS-1

Used by · FW-1, RD-3, OR-1, OR-2

Lean · [`pointing_counts`](proofs/recursive-triforce-closure/lean/RecursiveTriforceClosure.lean#L214) · [`invariant_pointing_counts`](proofs/recursive-triforce-closure/lean/RecursiveTriforceClosure.lean#L451)

## FW-1 · Boundary incidence [T]

`BBᵀ=DᵀD=4I−J, BD=0`

Oriented tetrahedral vertex-edge incidence B and consistently oriented face boundaries D, equal weights. Opposite edge orientations must be changed in both maps. This identifies a frame, without fixing dynamics.

[P24_flywheel_geometry · The independent flywheel read](proofs/flywheel-tetrad-geometry/proof_body.tex) · [test 1](proofs/flywheel-tetrad-geometry/verify_flywheel_tetrad.py)

Inputs · TR-1

Used by · CV-1

Lean · [`incidence_gram`](proofs/flywheel-tetrad-geometry/lean/FlywheelTetradGeometry.lean#L180) · [`cycle_gram`](proofs/flywheel-tetrad-geometry/lean/FlywheelTetradGeometry.lean#L186) · [`boundary_boundary`](proofs/flywheel-tetrad-geometry/lean/FlywheelTetradGeometry.lean#L192)

## CV-1 · Frame transport [T]

`U_YX=YXᵀ/4`

XᵀX=YᵀY=4I−J, real frames restricted to their column spans. Isometry on the spans. Unequal weights can change the Gram and break this conclusion.

[P25_flywheel_convergence · Exact convergence](proofs/tetrad-flywheel-convergence/proof_body.tex) · [test 1](proofs/tetrad-flywheel-convergence/verify_convergence.py)

Inputs · FW-1, GR-1

Used by · no further indexed step

Lean · [`transport_apply`](proofs/tetrad-flywheel-convergence/lean/TetradFlywheelConvergence.lean#L140) · [`transport_composition`](proofs/tetrad-flywheel-convergence/lean/TetradFlywheelConvergence.lean#L146)

## ALG-001 · Graded coupling polynomial [T]

`1 + s*K + K**2`

Ranks 0,1,2 with weights 1,s,1. Sector labels s=1,0,−1 and K=4 for GFD. Dimensionless. Algebraic extension to other K does not establish other physical sectors.

[T3_coupling_polynomial · Eq(5)–(11)](llms.txt) · [test 1](research/gfd_algebra.py) · [test 2](research/test_gfd_knowledge.py)

Inputs · HD-1, GR-1

Used by · BB-1, NR-1, RD-7, AP-1, HR-1

| Sector | s | f(4,s) |
|---|---:|---:|
| TetA | +1 | 21 |
| Field Origin | 0 | 17 |
| TetB | −1 | 13 |

Write A = 1+K². The two outer values A±K have difference 2K, sum 2A and product A²−K² = 1+K²+K⁴. At K=4 the product is 273 and the origin-to-TetB ratio is 17/13. The product counts block matrix entries for sizes 1, 4 and 16. It does not count the nonzeros of the subset matrix.

## BB-1 · Cyclotomic row [T]

`f(K,1)=Φ₃(K), f(K,0)=Φ₄(K), f(K,−1)=Φ₆(K)`

Cyclotomic polynomials over the integers. Shared factors in the BBP ladder do not constitute a physical derivation of π.

[P11_bbp_ladder · The Coupling Polynomial](proofs/bbp-coupling-polynomial-ladder/bbp_coupling_polynomial_ladder.tex) · [test 1](proofs/bbp-coupling-polynomial-ladder/verify_bbp_coupling_polynomial_ladder.py)

Inputs · ALG-001

Used by · no further indexed step

## NR-1 · Exponential determinant [T]

`det(α^M)=α^tr(M)`

α>0, finite matrix exponential, unipotent tensor powers with the prescribed grading. Trace is blind to the nilpotent part. Equality of characters cannot identify the operator.

[P12_g_null_rotation · The Character](proofs/g-null-rotation/g_null_rotation.tex) · [test 1](proofs/g-null-rotation/verify_g_null_rotation.py)

Inputs · ALG-001

Used by · no further indexed step

## RD-1 · Sufficient read [T]

`R(y)=R(z) ⇒ S(y)=S(z)`

Exact single-valued settlement on admissible environments. For set-valued feasibility, blind choice instead requires nonempty common intersection.

[P26_closure_response · Theorem 1](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · stated premises only

Used by · RD-2

Lean · [`blind_closure`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L26) · [`read_factorization`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L32)

## RD-2 · Susceptibility [T]

`dS/dy=−Hxx⁻¹Hxy`

Smooth stationary branch and nonsingular internal Hessian. A singular branch needs a new analysis.

[P26_closure_response · Theorem 2](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · RD-1

Used by · RD-9

## RD-3 · Three sweeps [T]

`W=(H₄/2)⊗³`

64 addresses with two bits per digit, orthonormal convention. Reversible basis change does not determine a transmission law.

[P26_closure_response · Theorem 3](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · HD-1, TR-1

Used by · RD-4, RD-5, RD-6

Lean · [`three_sweeps`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L72) · [`sweeps_commute`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L77)

## RD-4 · Subset factorisation [T]

`H=S diag((−2)^popcount) Sᵀ`

Unnormalised Walsh order and Boolean subset zeta matrix S. The triangular matrix alone is not the orthogonal read.

[P26_closure_response · Theorem 4](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · RD-3

Used by · no further indexed step

Lean · [`sierpinski_four`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L104) · [`sierpinski_sixtyfour`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L109)

Formal scope · Sizes 4 and 64

## RD-5 · Invariant details [T]

`rank Δ_d^g=4^(d−1), d=1,2,3`

Simultaneous cycling of the three nonzero symbols, prefix averaging. Remove the constant once. Independent digit rotations give a different count.

[P26_closure_response · Theorem 5](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · RD-3

Used by · RD-7, RD-8, RD-11, VR-3, SH-1

Lean · [`invariant_directions`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L189) · [`grade_counts`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L171)

## RD-6 · Inventory [T]

`c₀=A, Σ_{k≠0}cₖ²=A(64−A)`

Binary occupancy, unnormalised Walsh coefficients. Completed prefixes kill nonzero suffix frequencies. A full cycle still carries mass inventory.

[P26_closure_response · Theorem 6](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · RD-3

Used by · no further indexed step

Lean · [`binary_detail_energy`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L303) · [`binary_accounting`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L272)

## RD-7 · Abstract depth [T]

`D=diag(I₁,−I₄,I₁₆), tr D=13`

Invariant detail grades with stipulated middle sign. The ratio 17/13 is inherited. Projective incidence is optional.

[P26_closure_response · Theorem 7](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · RD-5, ALG-001

Used by · GD-1

Lean · [`graded_traces`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L329) · [`coupling_values`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L336)

## RD-8 · Volume response [T]

`det(T†T)=abs(t₁)^2 abs(t₂)^8 abs(t₃)^32`

Scalar complex gain on each invariant detail grade. A volume multiplier. Symmetry also permits a trace.

[P26_closure_response · Theorem 8](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · RD-5

Used by · GD-1, RD-12

Lean · [`collective_determinant`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L352)

Formal scope · Real grade gains

## GD-1 · Conditional Newton coupling [D]

`G_tree=(17/13) α^21 ħc/mₑ²`

P3 source selection, common intensity α, T11 long-wave action, κ>0, decaying boundary. [D] The loop multiplier lies outside this result. Source selection and calibration remain open.

[P26_closure_response · Theorem 11](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · RD-7, RD-8

Used by · no further indexed step

## RD-9 · Fixed branch response [T]

`u′(0)=2k/(1−hk), k=42815/290521`

Specified vortex sector, fixed geometry, invertible A, hk≠1. Rank-one feedback produces a pole. It does not fix the gain to α.

[P26_closure_response · Theorem 9](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · RD-2

Used by · no further indexed step

Lean · [`susceptibility_values`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L382)

Formal scope · Arithmetic certificate at the specified values

## RD-10 · Registration shift [T]

`W_D[f+C]−W_D[f]=C∫_Dρ`

Disjoint interiors, matching traces, shift-closed classes, gradient energy plus linear source. Charge adds once. A total alone loses the tidal response stored in the boundary functional.

[P26_closure_response · Theorem 10](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · stated premises only

Used by · no further indexed step

Lean · [`two_child_registration`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L389)

Formal scope · Finite two-child quadratic witness

## RD-11 · Source selection [T]

`S(p)=c ∏ pᵢ`

Independent intensities, multi-affinity, zero on each coordinate hyperplane and S(1)=c. A single common gate need not obey independence. Analyticity alone permits extra factors.

[P26_closure_response · testable complete-frame source selection](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · RD-5

Used by · no further indexed step

## RD-12 · Symmetry counterexample [T]

`L=tr(T†T)/21, D=det(T†T)`

Any linear transmission on the invariant contrast space. D(1+L)/2 agrees with D at identity and on singular maps but differs for a partial uniform gain.

[P26_closure_response · symmetry does not select](proofs/recursive-field-closure-response/PROOF_26.md) · [test 1](proofs/recursive-field-closure-response/verify_proof26.py)

Inputs · RD-8

Used by · no further indexed step

Lean · [`trace_versus_determinant`](proofs/recursive-field-closure-response/lean/RecursiveFieldClosureResponse.lean#L367)

Formal scope · Trace and determinant comparison for real uniform gain

## AP-1 · Optional incidence ratio [T]

`tr Qπ / tr Q_B = 17/13`

Puncture PG(2,16) at one point, use unweighted pencil and Baer partition indicators. The 272 remaining points form 17 pencil fibres of size 16. The Baer classes have sizes 20 and twelve times 21. No source law follows.

[P26_closure_response · Appendix A3](proofs/recursive-field-closure-response/APPENDIX_PROJECTIVE_GEOMETRY.md) · [test 1](proofs/recursive-field-closure-response/verify_projective_pencil.py)

Inputs · ALG-001

Used by · no further indexed step

## CS-1 · Collective vacancy [T]

`q=z/(1+R), R=‖z‖`

Zero-sum face drive, aligned q=(1−‖q‖)z with positive vacancy. The norm of q is the share. Its fraction of the drive is the complement for R>0.

[P27_collective_settlement · §4](proofs/collective-tetrad-settlement/PROOF.md) · [test 1](proofs/collective-tetrad-settlement/test_collective_settlement.py)

Inputs · stated premises only

Used by · CS-2, CS-3

## CS-2 · Work flux [D]

`Tᵀ(z−q)=Rx/(1+R)`

z=Tx, TᵀT=I, dimensionless drive x, work conjugacy. [D] Interpreting x as acceleration requires a physical identification.

[P27_collective_settlement · §5](proofs/collective-tetrad-settlement/PROOF.md) · [test 1](proofs/collective-tetrad-settlement/test_collective_settlement.py)

Inputs · CS-1, HD-1

Used by · no further indexed step

## CS-3 · Eliminated work [T]

`E_eff(R)=R²/2−R+ln(1+R)=F(R²)/2`

Unit-ball internal cost −b−ln(1−b), b=‖p‖, Euclidean drive. The equality fixes the normalisation only after work conjugacy has been imposed.

[P27_collective_settlement · §5](proofs/collective-tetrad-settlement/PROOF.md) · [test 1](proofs/collective-tetrad-settlement/test_collective_settlement.py)

Inputs · CS-1

Used by · no further indexed step

## EX-1 · Degree-one exchange [T]

`Ω=μ/(1−μ)=x`

Nonconstant physical share on positive drives with zero endpoint, exchange closure, bidegree (1,1), scale absorbed into a₀. Higher degrees admit Ω=xⁿ. Exchange closure alone does not specify the mirror acceleration.

[P07_exchange_symmetry · The Unique Law](proofs/constitutive-law-exchange-symmetry/constitutive_law_exchange_symmetry.tex) · [test 1](proofs/constitutive-law-exchange-symmetry/verify_constitutive_law_exchange_symmetry.py)

Inputs · stated premises only

Used by · AQ-1, NF-1

Lean · [`unique_law`](proofs/constitutive-law-exchange-symmetry/lean/ConstitutiveLaw.lean#L81) · [`need_A`](proofs/constitutive-law-exchange-symmetry/lean/ConstitutiveLaw.lean#L296)

## EX-2 · Screening power [T]

`μ=xᵏ/(1+xᵏ)`

Mass-action screening and reciprocal exchange in the stated class, x>0. Acceleration strengths or a flat deep-field rotation curve select k=1.

[P18_tug_of_war · Exchange turns screening](proofs/constitutive-law-tug-of-war/constitutive_law_tug_of_war.tex) · [test 1](proofs/constitutive-law-tug-of-war/verify_constitutive_law_tug_of_war.py)

Inputs · stated premises only

Used by · EX-3

Lean · [`theorem1`](proofs/constitutive-law-tug-of-war/lean/TugOfWar.lean#L125)

## EX-3 · Deep-field slope [T]

`v² ∝ r^((k−1)/(k+1))`

Fixed enclosed mass, spherical scalar flux, x≪1 and k>0. The speed exponent is half this value. At k=1, v⁴=GMa₀ asymptotically.

[P18_tug_of_war · Theorem 2](proofs/constitutive-law-tug-of-war/constitutive_law_tug_of_war.tex) · [test 1](proofs/constitutive-law-tug-of-war/verify_constitutive_law_tug_of_war.py)

Inputs · EX-2

Used by · no further indexed step

Lean · [`deep_field`](proofs/constitutive-law-tug-of-war/lean/TugOfWar.lean#L187)

## AQ-1 · Energy [T]

`F(y)=y−2√y+2 ln(1+√y)`

y=‖∇Φ‖²/a₀²≥0, F(0)=0, F′(y)=μ(√y). The deep term comes from cancellation. The energy is dimensionless.

[P08_aqual_functional · The Kinetic Function](proofs/aqual-energy-functional/aqual_energy_functional.tex) · [test 1](proofs/aqual-energy-functional/verify_aqual_energy_functional.py)

Inputs · EX-1

Used by · AQ-2, BI-1, SS-1, KH-1

Lean · [`hasDerivAt_F`](proofs/aqual-energy-functional/lean/AqualEnergy.lean#L64) · [`series_small`](proofs/aqual-energy-functional/lean/AqualEnergy.lean#L192)

## AQ-2 · Ellipticity [T]

`λᵣ/λₜ=(x+2)/(x+1)`

Flux derivative at x=√y>0. Both eigenvalues vanish at zero. Bounded ratio does not imply uniform ellipticity.

[P08_aqual_functional · Convexity and Ellipticity](proofs/aqual-energy-functional/aqual_energy_functional.tex) · [test 1](proofs/aqual-energy-functional/verify_aqual_energy_functional.py)

Inputs · AQ-1

Used by · BI-2, AN-1

Lean · [`hessian`](proofs/aqual-energy-functional/lean/AqualEnergy.lean#L360)

## BI-1 · Dual response [T]

`ν(b)=1/2+√(1/4+1/b)`

Positive dimensionless dual magnitude b=xμ(x), specified two-potential coupling. Legendre inversion in the stated BIMOND reduction does not supply a Hassan–Rosen law.

[P09_bimond_energy · Legendre Duality](proofs/bimetric-two-potential-energy/bimetric_two_potential_energy.tex) · [test 1](proofs/bimetric-two-potential-energy/verify_bimetric_two_potential_energy.py)

Inputs · AQ-1

Used by · BI-2

Lean · [`nu_eq`](proofs/bimetric-two-potential-energy/lean/BimondInteraction.lean#L171) · [`xOf_yOf`](proofs/bimetric-two-potential-energy/lean/BimondInteraction.lean#L146)

## BI-2 · Dual radial curvature [T]

`Q″(b)/(Q′(b)/b)=(x+1)/(x+2)`

x>0, b=xμ(x), Q′=2x at the matching pair. This ratio is reciprocal to AQ-2 at matched arguments. Do not compare the two at the same numerical input.

[P09_bimond_energy · Corollary 2](proofs/bimetric-two-potential-energy/bimetric_two_potential_energy.tex) · [test 1](proofs/bimetric-two-potential-energy/verify_bimetric_two_potential_energy.py)

Inputs · BI-1, AQ-2

Used by · no further indexed step

Lean · [`cor2`](proofs/bimetric-two-potential-energy/lean/BimondInteraction.lean#L642)

## HR-1 · Locked potential [T]

`β=(1,0,16,0,1)`

Specified Hassan–Rosen reduction with K=4. The lock fails to yield the required screening law. A deformation test does not establish a new action.

[P15_bimetric_lock · Part A](proofs/bimetric-lock-constitutive-law/bimetric_lock_constitutive_law.tex) · [test 1](proofs/bimetric-lock-constitutive-law/verify_bimetric_lock_constitutive_law.py)

Inputs · ALG-001

Used by · no further indexed step

## SS-1 · Quasi-static reduction [D]

`div(μ∇Φ)=4πGρ`

Lemma 1 curvature supplies y, correction F−y, static weak fields, fixed boundary values. [D] Local algebraic inversion requires symmetry or control of the solenoidal part.

[P13_sst_quasi_static · The Field Equation](proofs/sst-quasi-static-limit/sst_quasi_static.tex) · [test 1](proofs/sst-quasi-static-limit/verify_sst_quasi_static.py)

Inputs · AQ-1

Used by · SS-2

## SS-2 · Time leg [D]

`c²aᵢ=c²∂ᵢ ln N=∂ᵢΦ`

Static lapse N=exp(Φ/c²), aligned unit time leg. [D] The covariant scalar c⁴a·a/a₀² reduces using the spatial metric. This is no general dynamical stability result.

[P14_sst_time_leg · Theorem 2](proofs/sst-covariant-time-leg/sst_covariant_time_leg.tex) · [test 1](proofs/sst-covariant-time-leg/verify_sst_covariant_time_leg.py)

Inputs · SS-1

Used by · KH-1

## NF-1 · Drained tail [T]

`g−g_bar=μa₀`

Scalar drained branch with g_bar=μg. Applying this to an isolated stellar field leaves a high-field tail. The drain criterion is an additional premise.

[P19_net_field_rule · A drain around every star fails](proofs/net-field-rule/net_field_rule.tex) · [test 1](proofs/net-field-rule/verify_net_field_rule.py)

Inputs · EX-1

Used by · MO-1

Lean · [`tail_forced`](proofs/net-field-rule/lean/NetFieldRule.lean#L207)

## KH-1 · Khronon stability [T]

`f′=−2a₀μ, f″=−2/(1+x)²`

f=a₀²(F−y), x=a/a₀>0, stated stability test. f′≤af″≤0 does not remove the stellar tail.

[P20_sst_khronon · Theorem 3](proofs/sst-khronon-preferred-frame/sst_khronon_preferred_frame.tex) · [test 1](proofs/sst-khronon-preferred-frame/verify_sst_khronon_preferred_frame.py)

Inputs · AQ-1, SS-2

Used by · no further indexed step

Lean · [`gfd_stable`](proofs/sst-khronon-preferred-frame/lean/KhrononPreferredFrame.lean#L112)

## MO-1 · Ownership [T]

`ρ=ρ_swept+(ρ−ρ_swept)`

Boundary sweep preserving exterior Newtonian potential, least-energy settlement. The exterior equivalence holds for an admissible chosen surface. It does not choose that surface.

[P21_sst_mountain_scale · Theorem 6](proofs/sst-mountain-scale/sst_mountain_scale.tex) · [test 1](proofs/sst-mountain-scale/verify_sst_mountain_scale.py)

Inputs · NF-1

Used by · no further indexed step

Lean · [`ownership_split`](proofs/sst-mountain-scale/lean/MountainScale.lean#L108) · [`nested_telescope`](proofs/sst-mountain-scale/lean/MountainScale.lean#L171)

## CL-1 · Jacobi neck [T]

`r_J³=GM/T, E_c=−3GM/(2r_J)`

Near-circular rotating Hill model, T=4Ω²−κ²>0, vertical restoring tide. An energy barrier does not derive registration at that level.

[P22_closure_surface · Theorem 1](proofs/closure-surface/closure_surface.tex) · [test 1](proofs/closure-surface/verify_closure_surface.py)

Inputs · stated premises only

Used by · no further indexed step

Lean · [`stagnation_radius`](proofs/closure-surface/lean/ClosureSurface.lean#L27) · [`critical_level`](proofs/closure-surface/lean/ClosureSurface.lean#L40) · [`coriolis_no_work`](proofs/closure-surface/lean/ClosureSurface.lean#L47)

## IS-1 · Isobar floor [T]

`min_c max_i abs(Bᵢ−c)=(max B−min B)/2`

One prediction per fixed A on a nonempty finite labelled sample. [O] The numerical AME2020 floor depends on coverage. Z-dependent rules escape the theorem.

[P28_isobar_error_floors · Sharp floors](proofs/isobar-error-floor/proof.tex) · [test 1](proofs/isobar-error-floor/verify_isobar_error_floor.py)

Inputs · stated premises only

Used by · SH-1

## AN-1 · Angular modes [T]

`−Δ_(S²) Yℓm=ℓ(ℓ+1)Yℓm`

Linearisation about a regular spherical vacuum background on an annulus. The common angular basis does not determine the radial Hamiltonian. A dipole sources a second-order quadrupole.

[P29_aqual_angular_geometry · §1](proofs/aqual-angular-geometry/PROOF.md) · [test 1](proofs/aqual-angular-geometry/verify_aqual_angular_geometry.py)

Inputs · AQ-2

Used by · AN-2, OR-1, OR-2

## AN-2 · Radial sign obstruction [T]

`(r²AU′)′=ℓ(ℓ+1)μU`

Positive radial and tangential coefficients on a regular exterior, ℓ≥1, positive inner value and decay. An interior negative minimum contradicts the equation. A zero minimum contradicts ODE uniqueness. Hydrogenic radial nodes cannot follow from angular agreement.

[P29_aqual_angular_geometry · §1](proofs/aqual-angular-geometry/PROOF.md) · [test 1](proofs/aqual-angular-geometry/verify_aqual_angular_geometry.py)

Inputs · AN-1

Used by · no further indexed step

## OR-1 · Uniform refinement [T]

`‖torsion‖²/‖lift‖²=1/4`

Equal-weight isometric four-child lift on the specified nonzero off-diagonal modes. Proper rotation equivariance alone retains trace and axial cancellation but need not retain this fraction.

[P30_orbital_connection_refinement · §2](proofs/orbital-connection-refinement/PROOF.md) · [test 1](proofs/orbital-connection-refinement/verify_orbital_connection_refinement.py)

Inputs · AN-1, TR-1

Used by · no further indexed step

## OR-2 · Variable torsion share [T]

`τ=abs(γ)²`

A₄-equivariant parent-local isometry, balanced off-diagonal modes and Euclidean labels. Both sectors have the same τ, which can span [0,1]. Axial cancellation requires the common coefficient.

[P30_orbital_connection_refinement · §5](proofs/orbital-connection-refinement/PROOF.md) · [test 1](proofs/orbital-connection-refinement/verify_orbital_connection_refinement.py)

Inputs · TR-1, AN-1

Used by · no further indexed step

## VR-1 · Signed return [T]

`−JRJ=H₄/2`

R=2P−I with P the mean projector, J=diag(−1,1,1,1), constructed 15-site Hamiltonian at π. The local return does not select universal physical couplings.

[P31_hadamard_vortex_return · exact propagator](proofs/hadamard-vortex-return/README.md) · [test 1](proofs/hadamard-vortex-return/verify_return.py)

Inputs · HD-1, VO-1

Used by · VR-3

## VR-2 · Identical chamber obstruction [T]

`exp(−itH)v=exp(−itd)v for Hv=dv`

Equal chamber energies and equal centre and incidence strengths on the prescribed graph. The opposite chamber means and the paired details require opposite return phases at one energy. A global phase cannot fix this.

[P31_hadamard_vortex_return · §4](proofs/hadamard-vortex-return/proof.tex) · [test 1](proofs/hadamard-vortex-return/verify_return.py)

Inputs · stated premises only

Used by · no further indexed step

## VR-3 · Relative reversal [T]

`U=I−2D₂, D₂=P₂−P₁`

Nested orthogonal prefix projectors, normalised gather and scatter, third details restored. Traces 21,17,13 on invariant contrasts require cycle-invariant weights. The relative sign does not measure the shear.

[P31_hadamard_vortex_return · §5](proofs/hadamard-vortex-return/proof.tex) · [test 1](proofs/hadamard-vortex-return/verify_return.py)

Inputs · VR-1, RD-5

Used by · VR-4

## VR-4 · Static recovery [T]

`Tx=8[v(4x)/2−v(x)]`

Bound induction dual, radii 1,2,4,8, x nonnegative and no lateral transfer. T=4P₁+2P₂+I. Recover U by spectral interpolation. One probe gives a vector, not the full operator.

[P31_hadamard_vortex_return · §6](proofs/hadamard-vortex-return/proof.tex) · [test 1](proofs/hadamard-vortex-return/verify_return.py)

Inputs · VR-3

Used by · no further indexed step

## SH-1 · Reflection obstruction [T]

`U(k)=k(6−k)/6=U(6−k)`

One common forecast on six specified shell steps, equal-weight prefix reads, fixed address order. The half-gap bound applies to paired residuals after the prescribed subtraction. Changing the input class can evade it.

[P32_shell_reflection_obstruction · Theorem 1](proofs/shell-reflection-obstruction/shell_reflection_obstruction.tex) · [test 1](proofs/shell-reflection-obstruction/verify_shell_reflection_obstruction.py)

Inputs · RD-5, IS-1

Used by · no further indexed step
