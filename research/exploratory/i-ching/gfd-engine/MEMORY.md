# GFD Field Lab v5 · What the children remember

**A parent tile needs a history and an initial condition for its hidden structure.** In a two-cell test the resulting history equation recovered all 72 complex parent amplitudes to within 7 × 10⁻¹⁵ in vector norm. The same parent readout can hide opposite, persistent loop currents. That limits what can be inferred even from an exact history of parent measurements.

Use **Experiments → Child memory** for the two predictions below. The first six entries in Experiments are new. The remaining six reproduce the [v4 baseline](EXPERIMENTS.md).

## Four predictions and their controls

| Question | Finding | Limit |
|---|---|---|
| [Inertia](INERTIA.md) | At unit resolved coupling, the parent band mass is 4.02270. Freezing the child response gives 3.81079. Its energy dependence raises that to 4.99379, matching the full lattice. | This is band curvature in model units. A parent band already has inertia. |
| [Persistent circulation](CIRCULATION.md) | A six-dimensional eigenspace at energy 5 is entirely hidden from the parent projection of one cell. A normalized complex superposition carries constant TetB TIME loop current ±1/10. At port 0 the resolved neighbor receives 1.8882% by time 1 and up to 21.914% through time 12. Uniform coupling blocks the same state. | Preparation sets the orientation. At zero nonlinearity, every real initial state has zero infinite-time mean oriented current on a finite real symmetric graph. |
| [Autonomous TIME selection](AUTONOMY.md) | A real unforced contrast produces 2.106% peak signed power, including 0.956% in the opposite signed mode. All four face currents stay equal. Moving a hidden label moves the preferred response. | Translation symmetry forbids selecting TIME from fully symmetric data. The trial's energy excludes complete conversion to the signed background. No autonomous clock follows. |
| [Source response](FEEDBACK.md) | Linear memory changes free propagation while the source effect remains zero. With the optional vacancy interaction, freeing the child degrees of freedom shifts the retained response by −2.12029 × 10⁻⁵ at 0° and −1.66662 × 10⁻⁴ at 90° at time 1. | Those are differences in normalized probe centroids on the 17-cell cluster. The phase dependence and boundary sensitivity preclude a universal force interpretation here. |

**The I Ching and Chinese Pascal connection goes beyond counting.** The 24 one-hit addresses selected by the reflected Yang Hui triangle give an alternating pattern χ. Within the isolated energy-5 space, the common kernel of the eight face-current forms is exactly the line spanned by (χ,−χ,0). Each form has rank four and the stacked matrix has rank five on a six-dimensional space. The [rational calculation](CIRCULATION.md) distinguishes this special pattern from other hidden modes capable of supporting a stationary current.

## 1. Which degrees of freedom are eliminated?

Retain the [existing GFD64 Hamiltonian](MODEL.md) with its two chambers, four origin coordinates and 16 subchannels on each of four faces. Following [Study 19](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer/refine.py), let E copy one parent amplitude to its four child tiles with coefficient 1/2. Leave the origin unchanged. This is an isometry. Its adjoint takes the normalized sum. Each group of four has three independent differences, the nonconstant columns of the four-point Walsh matrix.

One cell has 36 retained and 96 hidden complex amplitudes. The pair has 72 and 192. Define

    P = EE†,   Q = I − P,   p = E†ψ,   q = Qψ,   ψ = Ep + q.
    A = E†HE,  B = E†HQ,    C = QHQ restricted to the range of Q.

For zero depth term, A is the original coarse Hamiltonian. This identity holds for both [port laws](INTERFACE.md). The hidden-sector operators need not agree between the laws. For any Hermitian linear H, the component equations are

    i p′ = A p + B q
    i q′ = B† p + C q.

## 2. Exact effective law

Solving the second equation with initial detail q₀ gives

    q(t) = exp(−iCt)q₀ − i ∫₀ᵗ exp(−iC(t−s)) B† p(s) ds.

Substitute into the first equation to obtain

    p′(t) = −iA p(t) − iB exp(−iCt)q₀ − ∫₀ᵗ K(t−s) p(s) ds
    K(τ)  = B exp(−iCτ) B†.

The second term is a contribution from initial detail. It can be nonzero even when p(0) vanishes. The last term is the effect of amplitudes that leave the parent subspace and return. Its minus sign follows from two factors of −i. At time zero,

    K(0) = BB† = E†H²E − A² ≥ 0.

Thus for uniform children the first discrepancy from exp(−iAt) is −t²K(0)p(0)/2. This recovers the [v4 short-time result](FIELDS.md). Equivalently, outside the spectrum of C the stationary problem has operator A + B(λI − C)⁻¹B†. Its energy derivative is essential for [inertia](INERTIA.md). At an eigenvalue of C an independent hidden solution can exist with p identically zero.

The joint norm ‖p‖² + ‖q‖² is conserved. The parent norm can decrease or increase. A finite Hermitian C gives a superposition of oscillatory terms, with no assumption of exponential decay. Treating the hidden part as a permanent sink would require extra physics. This derivation extends the retained-amplitude idea in [Study 10](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/coherent-memory/memory.py) to the specific refined tile projection.

## 3. How the solver predicts a held-out trajectory

The browser implements an equivalent sampled law. For h = 0.05 take U = exp(−ihH) and form the matrices and drive

    Lⱼ = E† U (QU)ʲ E,        dₙ = E† U (QU)ⁿ q₀.
    pₙ₊₁ = dₙ + Σⱼ₌₀ⁿ Lⱼ pₙ₋ⱼ.

Iterating qₙ₊₁ = QU(Epₙ + qₙ) proves the formula. L₀ already includes excursions that return within the same sample. It generally differs from exp(−ihA). Five previous lags means j = 0 through min(5,n), retaining the whole initial drive. These are sampled return matrices, not point samples of K.

In memory.js each column starts with a lifted unit parent. After each engine step the parent readout is stored and removed from the impulse before the next step. The trial has no role in constructing these matrices. A separate projected propagation supplies dₙ if needed. The solver then uses only prior parent vectors, matrices and drive. Full history is exact up to numerical propagation and rounding. Storage and work grow with horizon. This implementation favors auditability over speed and limits the impulse solver to one or two cells and 240 steps.

Both cases use normalized launches in cell 0 with port 0, unit resolved hopping, g = ω = 0, 61 samples and final time 3. The chart reports the receiving **parent** power as a percentage of total initial power. Errors below are maximum Euclidean distances over all retained coordinates and sample times.

| Launch | Direct and full history at 3 | Five lags at 3 | Baseline at 3 | Peak errors for full / five / baseline |
|---|---:|---:|---:|---:|
| Uniform-child TetB contrast | 5.32458% | 0.12411% | 2.81560% from A | 6.89 × 10⁻¹⁵ / 0.82467 / 1.01428 |
| Opposite signed [Pascal shell](CIRCULATION.md) | 0.15386% | 0.32634% | 0% without dₙ | 6.56 × 10⁻¹⁶ / 0.02271 / 0.05855 |

The signed launch starts with p₀ = 0. Suppressing its drive removes all excitation from the effective equation. By contrast, an isolated cell can have nonzero detail with dₙ = 0 for all n. The circulation test constructs two such states with opposite measured currents.

## 4. Nonlinear law and its scope

Write iψ′ = Hψ + N(ψ), with the optional pair force [defined here](MODEL.md). Let nₚ = E†N(Ep+q) and nᵩ = QN(Ep+q). The exact equations become

    q(t) = exp(−iCt)q₀ − i ∫₀ᵗ exp(−iC(t−s)) [B†p(s) + nᵩ(s)] ds
    p′(t) = −iAp(t) − iB exp(−iCt)q₀ − ∫₀ᵗ K(t−s)p(s) ds
            − i nₚ(t) − ∫₀ᵗ B exp(−iC(t−s)) nᵩ(s) ds.

The history is now implicit because the contact force depends on q itself. Given a parent path and q₀ the first equation determines q locally below the capacity boundary. The second is the effective equation with that functional substituted. The linear impulse solver rejects nonzero g. For nonlinear predictions the engine evolves the coupled system or its tangent equation. The constrained control projects the entire nonlinear velocity at every stage. These choices preserve the distinction between a direct contact effect on the parent and a delayed return from the children.

## 5. Reproduction and falsification

Run `python -B memory_audit.py` with Node, NumPy, SciPy and SymPy. The [full release audit](README.md) also exercises desktop and mobile viewport sizes in Chromium and the upstream research comparisons. See [the measured log](verification.txt).

* Rebuild the reference matrix from GFD64 plus exact triangle counts. Compare a single impulse bank against uniform-child and mixed complex launches on two resolved ports and one uniform port. Check four full impulse matrices and complete retained trajectories with a dense eigensolve.
* Evaluate the continuous integral independently at t = 0.1, 1 and 3 by 48-point Gauss quadrature. Verify the short-time coefficient. At g = 1 check the nonlinear child and parent equations by 80-point quadrature of an independently integrated DOP853 trajectory through time 0.75.
* Verify the hidden modes and current with rational arithmetic, compare the opened pair with a second eigensolve, and verify all 64 addresses against the archived atlas. The upstream option also checks the I Ching and Pascal concordance.
* The strongest next test is to approximate K with a smaller Hermitian set of retained child modes. Choose them from the operator alone, fix the reduction before the launch, and test unseen pulses, phase changes and multiple ports. Include exact hidden current modes if the required output is a current. Parent accuracy alone cannot certify that observable.
