# Derivations and their boundaries

Identifiers refer to [equations, assumptions and package tests](GFD_ALGEBRA.md). Run `python -m unittest research.test_gfd_knowledge` for independent examples. A formalisation of a special case certifies that case.

## 1. From a magnitude premise to bounded chambers [T]

**FR-1 → HS-1, HD-1, GR-1.** Under (M) the squared lengths are c²>0. Equal off-diagonal products β give G=(c²−β)I+βJ. On the mean line the eigenvalue is c²+3β. On the three-dimensional zero-sum space it is c²−β. If the latter vanished every squared difference would be zero. Excluding collapse, rank at most three forces the mean eigenvalue to vanish. Thus β=−c²/3 and the squared length of the sum is zero. Dropping (M) permits three orthogonal unit legs and one zero leg with equal off-diagonal products.

Take c=√3. Put the four sign vectors of the [guide](GFD_BOOTSTRAP.md) in the columns of M. Then MᵀM=4P with P=I−J/4, and MMᵀ=4I. On the zero-sum space the inverse of x↦Mᵀx is v↦Mv/4. Uniform constraints vᵢ≤1 give vᵢ≥−3 by closure. Negation handles the opposite chamber. For every mixed sign vector σ the direction −Pσ has strictly negative signed coordinates, so the ray escapes. Intersecting the two bounded regions imposes all eight signed linear bounds, equivalent to ‖x‖₁≤1.

**FW-1 → CV-1.** For the oriented tetrahedron each vertex meets three edges and each pair shares one with opposite sign. Hence BBᵀ=4I−J. A face boundary has zero boundary, BD=0. For frames X,Y,Z of this Gram, XP=X. Then (ZYᵀ/4)(YXᵀ/4)=ZPXᵀ/4=ZXᵀ/4. Taking Z=X gives the orthogonal projector onto the source span. This explains path independence and why changing weights requires checking the Gram again.

## 2. Two ways to select the share [T within the stated classes]

**EX-1.** The endpoint removes the constant from a bilinear relation axμ+bx+cμ+d=0. Solving gives odds −bx/((a+b)x+c). Exchange closure requires access to arbitrarily large odds. A finite positive pole changes sign and a negative pole leaves bounded odds. On the admissible nonconstant branch the denominator is constant. Absorb the positive slope into a₀. Only now does the mirror drive become 1/x.

**EX-2 → EX-3.** Assume the mirror drive is 1/x and xⁿ(1−μ)ᵐ=μᵖ with positive exponents. At x=1 the mirror fixes μ=1/2, forcing m=p. Thus Ω=x^(n/m)=xᵏ. Both k=1 and k=2 obey exchange. For a spherical exterior with fixed enclosed mass, gμ=GM/r². In the deep limit g^(k+1)∼GMa₀ᵏ/r². Multiplication by r after taking the root gives

$$v^2=rg\sim(GMa_0^k)^{1/(k+1)}r^{(k-1)/(k+1)}.$$

The **speed** exponent is (k−1)/(2(k+1)). Flatness selects k=1 and v⁴∼GMa₀. This is the conclusion of [P18 Theorem 2](proofs/constitutive-law-tug-of-war/LEAN_AUDIT.md), also obtained by requiring acceleration strengths.

## 3. Work, variation and inversion

**CS-1 → CS-3 [T].** A continuous identical face-local map preserving zero sums is odd on (t,−t,0,0) and additive on (s,t,−s−t,0), hence linear. A nonlinear response needs extra structure. In P27 set T=Mᵀ/2, z=Tx and R=‖x‖=‖z‖. The shared vacancy q=(1−‖q‖)z gives ‖q‖=R/(1+R). The response fraction is 1/(1+R), so the complementary flux is μ(R)x.

Minimise ‖x‖²/2−x·p−b−ln(1−b) for b=‖p‖<1. Alignment minimises the linear term. The remaining derivative is −R+b/(1−b) and the second derivative is (1−b)⁻². Substitution yields R²/2−R+ln(1+R). At zero the solution is p=0. Choosing the work coupling and identifying the drive with ∇Φ/a₀ are premises.

**AQ-1, AQ-2 [T].** Independently put u=√t in the energy integral. Then

$$F(y)=\int_0^y\mu(\sqrt t)\,dt=2\int_0^{\sqrt y}\left(u-1+\frac1{1+u}\right)du=y-2\sqrt y+2\ln(1+\sqrt y).$$

This is twice the eliminated work. Expanding the logarithm cancels the first two powers of u, leaving 2u³/3−u⁴/2+O(u⁵). For the derivative of μ(x) times a vector of norm x, tangential eigenvalues are μ and the radial eigenvalue is μ+xμ′. Their ratio is (x+2)/(x+1) for x>0. A bounded ratio still permits both to vanish at zero.

**SS-1 [D].** Use the SST reading in which curvature supplies y and the extra term supplies F−y. The static Lagrangian density is −a₀²F/(8πG)−ρΦ. Varying y gives 2∇Φ·∇δΦ/a₀². At fixed boundary, integration by parts leaves (div(μ∇Φ)/(4πG)−ρ)δΦ. The positive energy convention reverses both signs. With Φ in length²/time² both density terms are energy per volume. [P08](proofs/aqual-energy-functional/LEAN_AUDIT.md) and [P13](proofs/sst-quasi-static-limit/) have different scopes.

**BI-1 and NF-1.** Spherical integration yields b=g_bar/a₀=x²/(1+x). For b>0 the positive root is x=(b+√(b²+4b))/2, so x/b=ν(b). At b=0 take x=0. The inverse gradient is the derivative of the convex dual. A general divergence equation can admit a solenoidal difference of fluxes. The pointwise formula also predicts g−g_bar→a₀ at high g. The net-field assignment therefore matters even at high acceleration.

## 4. Time leg and escape surface [D with mathematical substeps]

**SS-2 → KH-1.** In a static lapse N=exp(Φ/c²), c²∂ᵢln N=∂ᵢΦ. The acceleration of a unit timelike leg is orthogonal to it, making c⁴a·a/a₀² nonnegative. In the weak static limit use the spatial norm. For a physical acceleration magnitude a and x=a/a₀, differentiating a₀²(F(x²)−x²) gives 2a(μ−1)=−2a₀μ. The second derivative is −2/(1+x)². Hence af″−f′=2a₀x²/(1+x)²≥0. This checks the specified stability inequalities only.

**MO-1, CL-1.** Sweeping a source to a boundary while preserving the exterior potential leaves the residual with zero exterior potential. That property does not select the boundary. In a near-circular rotating frame take Φ_eff=−GM/r−Tx²/2+ν_z²z²/2. Here x is a length. On the radial axis stationarity gives GM/r²=Tr for T>0. Substitution gives E_c=−3GM/(2r_J). The Coriolis force does no work. With Jacobi energy below E_c an orbit initially inside cannot exit through either neck. A choice to register there is additional physics. As T tends to zero the neck recedes without bound.

## 5. Proof 26 from read to source

Read [the manuscript](proofs/recursive-field-closure-response/PROOF_26.md), [audit by theorem](proofs/recursive-field-closure-response/LEAN_AUDIT.md) and [optional incidence appendix](proofs/recursive-field-closure-response/APPENDIX_PROJECTIVE_GEOMETRY.md) separately. Reproduce with `verify_proof26.py` and `verify_projective_pencil.py` from that folder.

**T1–2 [T].** Given feasible sets C_y, a blind common choice exists iff their intersection is nonempty. For a specified selection S, equality of reads must imply equality of selections. Conversely define the decoder on each occupied read value by choosing any preimage. The implication makes the answer independent of the choice. At a smooth stationary branch differentiate E_x(S(y),y)=0. Invertibility gives S′=−Hxx⁻¹Hxy. T1 is formalised. The implicit-function argument is separate. The choice of the physical register (P2) remains open.

**T3–4 [T].** A two-bit character table H₄ obeys H₄²=4I. Each normalised factor h=H₄/2 acts on one of three tensor slots. The factors commute, and W=h⊗h⊗h=H₆₄/8 is its own inverse. For the subset matrix S, (SDSᵀ)ₐᵦ sums (−2)^card(c) over subsets c of a∩b. By the binomial theorem this is (−1)^card(a∩b), the unnormalised Walsh entry. A triangular sweep alone omits both weights and reverse accumulation.

**T5–6 [T].** Simultaneously cycle the nonzero symbols. At prefix depth d only the all-zero word is fixed. The other words come in threes. Thus the fixed-space dimensions are 1+(4ᵈ−1)/3, namely 1,2,6,22. Consecutive differences are 1,4,16. Before imposing invariance the differences are 3,12,48.

For a complete prefix, summing any nontrivial character over its free suffix gives zero. Only suffix details disappear. For binary occupation b with A ones, c=H₆₄b satisfies c₀=A and ‖c‖²=64A. Remove the mean to obtain A(64−A). At A=64 this is zero although the normalised mean coefficient is 8. Identifying detail energy with accumulated mass fails at this endpoint.

**T7–8 [T].** On the invariant details choose signs (+,−,+). Traces of I, (I+D)/2 and D are 21,17,13. For a grade-scalar transmission, T†T has eigenvalue pⱼ=|tⱼ|² with multiplicity 1,4,16 respectively. Their product is p₁p₂⁴p₃¹⁶. The Lean determinant statement uses real gains. The Hermitian extension follows here by taking conjugates.

**What could select that product?** Independent variables, a multi-affine polynomial and vanishing whenever any one input vanishes eliminate every monomial missing an input. Normalising at all ones fixes the last coefficient. For analytic functions the same zeros only imply divisibility by the product. The extra factor may vary. A joint gate need not expose independent variables. See RD-11 and RD-12.

**T9–10 [T with limited formal scope].** In the specified fixed-geometry sector put w=A⁻¹b_* and k=f b_*ᵀG_m w. Substituting x′=w/(1−hk) into (A−hf b_*b_*ᵀG_m)x′=b_* cancels the same factor. Thus u′=2k/(1−hk). The Lean arithmetic certificate does not prove the branch exists. In a disjoint decomposition minimise each child's energy at fixed shared traces, then minimise the sum over those traces. Varying a shared trace cancels opposite fluxes when there is no sheet source. A constant shift C leaves gradients unchanged and adds C∫ρ to the energy. Lean covers a finite two-child witness.

**T11 [D].** Use q for the manuscript's dimensionless source coefficient g to avoid confusing it with acceleration. Posit

$$E=\hbar c\int\left[\frac{\kappa}{8\pi}|\nabla\phi|^2+q\frac{\rho}{m_e}\phi\right]d^3x.$$

Here φ has inverse-length units and κ>0. At a decaying boundary stationarity gives Δφ=4πqρ/(κmₑ). Since Δ(1/r)=−4πδ, a source m gives −qm/(κmₑr). Integration by parts at stationarity leaves half the source term. The two cross terms cancel that half after removing self energies. The separated energy is −G_eff m₁m₂/r with G_eff=(ħc/mₑ²)q²/κ. The units are length³/(mass·time²).

Only **if** P3 selects q²/κ=(17/13)det(T†T), each pⱼ=α and P4 supplies this continuum action does G_tree=(17/13)α²¹ħc/mₑ² follow. The proposed loop factor 1+α/(2π) is external. The appendix supplies an incidence construction, with no physical requirement to project. The continuum argument is outside Lean.

## 6. When a representation forces an error [T]

**IS-1 → SH-1.** For a fixed A, write the observed extremes as l,h. The triangle inequality gives h−l≤2 maxᵢ|Bᵢ−c|. The midpoint attains equality. The median minimises absolute loss and the mean minimises squared loss. [P28](proofs/isobar-error-floor/) applies these separately to each isobar class.

For [P32](proofs/shell-reflection-obstruction/), subtract the known neighbours and any fixed symmetry contribution first. Reflection preserves k(6−k)/6. The specified three prefix differences also agree at every reflected step. Any function of these same inputs must give each pair the same correction. The half-range argument now applies to each residual pair. Sharpness additionally requires enough freedom to attain the pair midpoints. P32 proves this for its shared-load class. A common fitted coefficient couples the pairs, so optimise the maximum of their absolute affine gaps before halving. Neither result is a universal error floor on binding models.

## 7. The same middle sign from two constructions [T within the specified models]

[Proof 31 §§4–6](proofs/hadamard-vortex-return/proof.tex) uses P04's sign convention and P16's graph. Its corner return R=2P−I fixes the common mode and negates the three details. The required phases come from a constructed spectrum. For identical chambers the opposite common modes and equal paired details share one energy d but require opposite signs. Their common phase exp(−itd) cannot implement both. A successful asymmetric construction still needs an independently selected physical time scale.

**VR-3.** For three digits use prefix averages Pⱼ and differences Dⱼ=Pⱼ−Pⱼ₋₁. Gathering the final digit with factor 1/2 and scattering with 1/2 implements the four-way mean. On the middle digit, R therefore gives 2P₁−P₂. Restore the held detail I−P₂ to obtain I−2D₂. Nested orthogonal projectors make D₂ idempotent. Hence U²=I. The weighted version needs the corresponding weighted inner product. Rotation-invariant weights preserve the grade counts.

**VR-4.** In the no-lateral-transfer model, integrate r²[(q/r²)²/2+2(q/r²)^(3/2)/3] between a and b for q≥0. Differentiation gives E′(q)=(1/a−1/b)q+ln(b/a)√q. In E′(4q)/2−E′(q) the square root cancels. The successive intervals [1,2], [2,4], [4,8] then give T=4P₁+2P₂+I after multiplication by 8. On P₁,D₂,D₃ the eigenvalues are 7,3,1. The polynomial (7−t)(t−1)/8 picks out only the middle value. Applying it to T yields D₂. The radial law here is the bound induction dual used in P31. Substituting the drained BIMOND dual BI-1 would require a new calculation.

**Separate check on the sign.** On invariant contrasts, reversing an entire grade subtracts twice its dimension from 21. Obtaining 13 requires a negative subspace of dimension four. Among complete grades of sizes 1,4,16 this singles out the middle one. Among arbitrary subspaces the trace cannot select it. The identity provides no measurement of the shear parameter in P12.

## 8. Which ratio survives a change of representation?

For **BI-2**, b=xμ(x), so db/dx=μ+xμ′ and the matching scalar dual has Q′(b)=2x. Divide Q″ by Q′/b to obtain μ/(μ+xμ′). This inverts the AQ-2 ratio only at the matched pair. In particular the primal ratio tends to two in the deep field while the dual tends to one half.

For **AP-1**, the [optional appendix](proofs/recursive-field-closure-response/APPENDIX_PROJECTIVE_GEOMETRY.md) deletes a point of PG(2,16). The pencil partitions 272 survivors into 17 blocks of 16. The Baer partition has one block of 20 and twelve of 21. For either incidence matrix C the nonzero disjoint rows make CCᵀ diagonal and invertible. Cyclicity of trace gives tr(Cᵀ(CCᵀ)⁻¹C)=rank C. The ratio of ranks is 17/13. The earlier norm compression instead gives eigenvalues 1 twenty times and 12/13 once, hence trace 272/13 and ordinary mean 272/273. Dividing that trace by 16 is an extra operation. No equality of physical operators follows from equality of ratios.

## 9. Why the dimension requirement matters [P03, T]

The [manuscript](proofs/forced-tetrahedral-frame/forced_tetrahedral_frame.tex) and [formal proof](proofs/forced-tetrahedral-frame/LEAN_AUDIT.md) reach FR-1 by different routes. The rank argument in §1 has a useful general form. For K≥2 let a=c²−β. Noncollapse makes a>0. In any linear dependence ∑λᵢvᵢ=0, taking the product with vⱼ gives aλⱼ+β∑λᵢ=0. Subtract two such equations. Every coefficient is the same. Hence any nonzero dependence already implies closure and β=−c²/(K−1).

| Ambient dimension | Existence and necessity |
|---|---|
| D<K−1 | Impossible. The zero-sum subspace alone has rank K−1. |
| D=K−1 | A dependence exists and is unique up to scale. The projected coordinate vectors c√(K/(K−1))(eᵢ−1/K·1) realise the Gram in the zero-sum hyperplane. |
| D≥K | Equal orthogonal vectors satisfy the magnitude and relation requirements without closing. More generally the mean eigenvalue a+Kβ may be any nonnegative value compatible with the diagonal. |

Thus the dimension of interest is where a realisation **exists and is forced**. For K=1 the noncollapse premise is impossible. Equal full-rank Grams determine a unique orthogonal map on the ambient space because Uλ↦Vλ is well defined by equality of squared norms and the columns span. If the span is smaller, the map on its complement need not be unique.

The necessity examples separate the premises. Without equal relation a centred square suffices. Without noncollapse all columns may coincide. Without (M), even requiring every column nonzero is insufficient. Take the four columns (−1,0,0), (1,1,1), (1,−1+√2,−1−√2), (1,−1−√2,−1+√2). Their Gram has diagonal 1,3,7,7 and every off-diagonal entry −1. This has rank three. It retains equal pair relation but violates closure. Reproduce with `test_frame_counterexamples`. The general proof is in `cor2_exists_iff` and `cor2_forced_iff`. The finite dimension sweep in Python is illustrative.
