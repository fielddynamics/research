# Five amplitudes determine eight hidden currents

**Five complex coordinates suffice for the entire sector invisible to parent histories.** This is an exact minimum among complex-linear encodings of that sector. Once a visible field is present the two discarded signs can each affect the current. A pair of fields with identical parent histories and identical site powers demonstrates the failure.

Use one isolated [refined cell](MODEL.md) with g = ω = 0, its real symmetric 132 × 132 Hamiltonian H and the eight oriented loops in TetA and TetB. Run `node quotient_test.js` to check the algebra. The two live cases are in `quotient.js`.

## From the six lines to two invisible directions

Follow the [GFD I Ching and Yang Hui construction](CIRCULATION.md) from the [Pascal synthesis](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis) and [Study 20](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/pascal-selection). Pair the lower and upper trigram bits to make the word (c,u,k). The tile is (f,c,u) with f = c XOR u XOR k. One odd hit among the four reflected Pascal positions selects exactly the 24 words of weight 105. Set χ to the sign of (c,u,k,f) on those words and zero elsewhere. The implementation builds χ from the six-line register. This is a mathematical address convention and requires no historical interpretation.

The two ways to place the same sign on the chambers give

    s₊ = (χ, χ, 0),       H s₊ = s₊
    s₋ = (χ,−χ, 0),       H s₋ = 5 s₋.

Both have squared norm 48. Swapping u and k at fixed (f,c) cancels the signed child sum. Both are therefore invisible to the [parent read](MEMORY.md) P = E† at every time.

## Which fields are invisible forever?

Call a field dark if P exp(−itH)ψ = 0 for every t. A zero parent average at one instant is insufficient. Differentiating at zero gives the necessary conditions P Hʲ ψ = 0. Stack those rows through order five. The test gives successive rank lower bounds 36, 68, 98, 114, 122, **125**. Thus the dark space D has dimension at most seven. The [energy-5 space](CIRCULATION.md) gives six independent dark eigenvectors. Adding s₊ gives seven. Consequently

    D = ker(H − 5I) ⊕ span{s₊}.

The certificate uses integer matrices. Rescale H by two and the parent rows to integer quartet sums and unmodified origin coordinates. A nonzero minor modulo the prime 1009 is nonzero over the rationals. The test finds these lower bounds by elimination with exact small integers. It also certifies rank at least 126 for H − 5I. To find candidate eigenvectors, round columns of 192 Π₅ from the numerical projector to integers. Check the original eigenvalue equations and all parent sums exactly, then verify independence modulo 1009. The seven independent vectors attain the dimension bound.

## A minimal current representation

On a directed edge i → j define Rᵢⱼ = −2 Hᵢⱼ and Rⱼᵢ = −Rᵢⱼ. Sum the contributions on each oriented loop ℓ. For ψ = x + iy the current is xᵀ Rℓ y. For a real basis matrix V of D set Mℓ = VᵀRℓV.

* All eight Mℓ kill both signed directions, including their cross terms with every other vector in D.
* Each Mℓ has rank four. The vertical stack of all eight has rank five. The modular lower bounds are attained because two independent vectors are in every kernel and skew-symmetric rank is even.
* The common kernel on D is therefore exactly span{s₊,s₋}. Within energy 5 it is precisely span{s₋}.

Construct a real orthonormal matrix U of five columns by removing s₋ from the energy-5 eigenspace. The implementation returns `encode` and `read` from `Quotient.quotientAudit.model()`. It needs only

    q = Uᵀ ψ,       q(t) = exp(−5it) q(0)
    Jℓ = Re(q)ᵀ (Uᵀ Rℓ U) Im(q).

The omitted energy-1 component has a different phase velocity. Its current cross terms inside D vanish, so these eight readings are stationary even for a superposition of the two energies. Reconstruction uses the actual amplitudes without renormalizing the five coordinates.

**Minimality.** Suppose a complex-linear encoder has a kernel vector h = a + ib. Then Jℓ(z+h) = Jℓ(z) for every dark z and every ℓ, even if the decoder is nonlinear. Varying the two quadratures of z independently forces both a and b into the common kernel of the restricted forms. At most two complex dimensions can be dropped from seven. This bound concerns linear state coordinates for arbitrary amplitudes. It does not bound the number of numbers needed to store previously computed current values.

### Live phase sweep

Take x = Π₅ e(B012), y = Π₅ e(B003). The prepared state is

    ψ(φ) = (x + exp(iφ)y) / (√2 ‖x + exp(iφ)y‖) + (s₊ + i s₋) / √192.

Here y is orthogonal to s₋ and x,y are orthogonal to s₊. The three displayed contributions have total squared norm one. From xᵀy = −1/32 and the [rational current calculation](CIRCULATION.md), TetB TIME reads

    J(φ) = 7 sin φ / [4(35 − 12 cos φ)].

The sweep checks all eight loops at 73 phases and after a further 0.71 model time. The five-coordinate and full curves overlap to numerical precision. Removing the B003 direction too gives a zero response. Across the eight loops this four-coordinate control misses up to 0.0608. The general lower bound above is independent of that particular choice.

## A sharp failure in the presence of a visible mode

Define a real vector on base tiles by `b_A(f,c,u) = [f=c](1−2[u=f])`, b_B = −b_A and b_origin = 0. Direct substitution gives Hb = 6b, ‖b‖² = 32 and bᵀRℓs₋ = 24 on every loop. The parent read of b is nonzero. Its support is disjoint from that of either signed pattern.

Prepare the two real, unit-norm states

    ψ± = (b/√32 ± s₋/√48) / √2.

Both have energy 11/2. They have identical parent amplitude histories, five retained coordinates equal to zero, and identical powers at **every site at every time**. Every initial current and every infinite-time mean current is zero. Yet their instantaneous currents diverge on all eight loops.

    Jℓ(ψ±,t) = ±√(3/32) sin t.

At t = π/2 the separation is √(3/8) ≈ 0.61237. A predictor supplied only the common data must miss at least one by √(3/32). This is sharp within the two-mode span because unit-norm amplitudes satisfy |αβ| ≤ 1/2 and equal powers attain the bound. The live experiment integrates both full states for one beat period.

Replacing s₋ by s₊ gives sin(5t) instead, with the sign reversed on TetB. The tests check both choices on all eight loops. Thus either omitted direction can become observable through interference with a visible partner. The isolated five-coordinate result alone gives no closure for mixed fields, open interfaces or nonlinear dynamics.
