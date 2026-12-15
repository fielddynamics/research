# Invariants, covariance and conservation

The identifiers below point to [source and verifier pairs](GFD_ALGEBRA.md). Each row specifies which transformation one may actually apply. All mathematical statements are [T] under the indicated conditions. Physical uses inherit the premises in [the derivations](GFD_DERIVATIONS.md).

| Source | Operation and domain | What survives | What can change |
|---|---|---|---|
| FR-1, RT-1, GR-1 | Under (M), replace a spatial frame M by QM for Q orthogonal | MᵀM, lengths and unsigned angles | Orientation reverses for det Q=−1. The cross Gram with a fixed reference changes sign under Q=−I. |
| RT-1 | Replace e by Λe with ΛᵀηΛ=η | eᵀηe | det e changes sign for improper Λ. Choosing a time orientation matters. |
| GR-2, TS-1 | Permute all three frame slots together | Symmetric and alternating lower-pair subspaces of dimensions 40 and 24 | Individual coefficients and triangular representatives change. The two 12-line torsion orbits carry opposite stabiliser signs. |
| HD-1, WA-1 | Translate bit labels by XOR with a fixed word | Each Walsh line, its squared coefficient and the total norm | A coefficient acquires its character sign. Permuting axes permutes equal-weight modes. Only an isotropic kernel needs equal eigenvalues within each grade. |
| HO-1 | Move the starting vertex of an invertible closed transport | The product changes by conjugation, preserving its trace and rotation angle | Reversing travel under the prescribed chiral rule can switch the two angles. Uniform transport is a separate rule. |
| VO-1 | Multiply a stationary complex wave by a common phase for a Hermitian hopping matrix | Bond currents proportional to Im(conj(ψᵢ)Hᵢⱼψⱼ), node intensities and zero net current at each vertex | For real hopping, conjugation reverses every bond current. A real standing wave can have zero current. |
| FW-1, CV-1 | Reverse any edge basis with the corresponding sign in both incidence maps | BBᵀ, DᵀD and BD=0 | Entries change. A change of relative edge weights need not preserve the Gram. |
| EX-1, EX-2 | Reciprocal drive x↦1/x for the selected family, x>0 | μ(x)+μ(1/x)=1 and Ω(x)Ω(1/x)=1 | σ changes sign. Every positive power k passes this test. |
| AQ-1, AQ-2 | Orthogonal rotation of a dimensionless gradient | F and the tangent spectrum | Flux rotates. At zero the direction is undefined and the tangent degenerates. |
| CS-1, CS-2 | Permute zero-sum face drives, or change orthonormal read basis while conjugating the coarse projector | Coarse drive norm and vacancy | Total leaf norm alone cannot determine the projected norm. |
| TR-1, RD-5 | Simultaneously cycle nonzero symbols at every address position | Prefix spaces, actual pointing and orbit-constant functions | Independent rotations of different digits can break equality tests between digits. |
| RD-3, RD-6 | Orthogonal read W on a complete record | Squared norm, with inventory obtained from the constant coefficient | Unnormalised H multiplies squared norm by 64. Detail energy alone loses inventory. |
| RD-7, NR-1 | Conjugate a finite graded operator, carrying the grading along | Trace, determinant and characteristic polynomial | A nilpotent shear may be invisible to the eigenvalues. It can still affect singular values. |
| RD-8, RD-12 | T↦UTV† with unitary U,V | T†T changes by unitary similarity. Its trace, determinant and singular spectrum survive | Grade-specific gains require the grade decomposition. Symmetry alone cannot choose a source. |
| RD-10 | Shift admissible field and Dirichlet data by C with a linear source | Gradient energy and total owned charge | The registered energy shifts by C times that charge. This is covariance. |
| CL-1 | Evolve in the autonomous rotating Hill model | Jacobi energy, because v·(Ω×v)=0 | Inertial energy of a subsystem need not be conserved. A time-dependent tide invalidates this argument. |
| IS-1, SH-1 | Relabel within fixed A, or reflect paired shell steps for the specified correction features | Model outputs within the corresponding feature class | Measured binding can vary, yielding a residual lower bound. |

## A sign test that rules out an identification

For fixed i the two later digits each offer three unequal choices and one equal choice. Pointing is positive when both agree with i or neither does. Thus 4(1+9)=40 leaves are positive and 4(3+3)=24 are negative. Under the simultaneous cycle only the all-zero leaf is fixed, in the positive sector. The invariant counts are 1+39/3=14 and 24/3=8.

The constant unit vector has components √(40/64) and √(24/64) in the two normalised sector means. Swap them and negate one to obtain the perpendicular unit vector. Its signed quadratic form is 24/64−40/64=−1/4. Compression to mean-zero invariant functions therefore gives 13 positive unit eigenvalues, seven negative unit eigenvalues and one eigenvalue −1/4. An involution with signs 17 and 4 cannot be this compression. See [P23](proofs/recursive-triforce-closure/) and [P26 §4](proofs/recursive-field-closure-response/PROOF_26.md). Reproduce with `test_pointing_compression`.
