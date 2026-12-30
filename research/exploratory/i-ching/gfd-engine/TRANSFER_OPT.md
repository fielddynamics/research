# A shortest exchange recovers the signed Pascal shell

In the isolated [refined cell](MODEL.md) with default hopping, ω = 0 and g = 0, start with any nonzero complex state supported in chamber B. Require complete transfer into A and a return to the launch ray. The four origins must be empty at those events. Allow any elapsed time. Minimize the **length of the path of rays** over solutions of the native equations.

The minimum is **π**. The unique minimizing launch ray has profile **χ**, up to overall scale and phase. The proof uses the full two chambers of 64 addresses each plus the four origins. There is no imposed period, sign pattern or traversal tape.

This is a conditional variational result. The round trip through the opposite chamber and the metric are extra choices. The real Hamiltonian action is a separate functional. A stationary ray has zero length if the transfer requirement is dropped.

## Length and the equality condition

For a state z of constant norm let u = z/‖z‖. Use the Fubini–Study convention

    L = ∫ ‖u′ − u ⟨u,u′⟩‖ dt.

Normalize this way so an infinitesimal horizontal displacement on the unit sphere has its usual Euclidean length. Doubling the metric's length convention doubles the answer. Removing the instantaneous global phase makes the lift horizontal. For a fixed unit launch b, the overlap magnitude x = |⟨b,u⟩| then satisfies |x′| ≤ √(1−x²) ‖u′‖ by projecting b off u. Each leg joins orthogonal rays and costs at least

    ∫₀¹ dx/√(1−x²) = π/2.

Equality requires a shortest great-circle arc in the horizontal lift. Indeed its endpoints are orthogonal even as real unit vectors and its length equals their spherical distance. The first leg, up to a common phase, must take the form

    u = cos θ b + i sin θ a

for fixed unit profiles b in B and a in A, with θ increasing from the B pole to the A pole. If only orthogonality is required, any equally weighted pair of distinct eigenenergies generates such a trip. Complete chamber separation is what makes the profile test restrictive.

## Recovering the launch from the native matrix

Write the two chamber diagonal blocks as A, the cross block from B to A as V, and the origin rows as [P Q]/2. In block equations a and b denote 64-vectors. The arc has empty origins throughout. Evaluating the initially empty chamber derivative at each end gives

    Vb = −σa,    Vᵀa = −σb,    σ > 0.

The two endpoint speeds coincide by reciprocity. Zero speed would leave the launch on a stationary ray by uniqueness. Comparing the remaining components along the arc gives constant speed σ and

    Aa = E a,    Ab = E b,    Pa = Qb = 0.

In particular a and b share the same diagonal energy because there is only one overall phase. Set d = σ² and stack the following matrices vertically into X.

    Q
    PV
    AV − VA
    VᵀV − dI

Both Xb and XAb must vanish. The [exact computation](transfer_opt.py) obtains the spectrum of VᵀV and certifies the ranks of the stacked matrices [X; XA] using integer null vectors and modular minors via [ranks.py](ranks.py).

| d | multiplicity | stacked rank | remaining dimension |
|---:|---:|---:|---:|
| 0 | 40 | excluded by transfer | |
| 4 | 6 | 63 | 1 |
| 12 | 12 | 64 | 0 |
| 36 | 6 | 64 | 0 |

The sole primitive kernel vector obeys Ab = 3b, Vb = −2b. Comparing only after recovery gives b = ±χ, the [six-line I Ching and Yang Hui register](UNIFICATION.md). Pair the two trigram bits at each position into digits i,j,k. Exactly one odd reflected Pascal hit selects the 24 distinct-digit addresses, each with multinomial 105. The recovered relative signs are the alternating signs of (i,j,k,i XOR j XOR k). The absolute orientation is free.

Direct substitution gives the state proportional to

    exp(−3it) (i sin(2t) χ, cos(2t) χ, 0).

It reaches A first at π/4 and returns to the initial ray at π/2. Its speed is 2. This proves attainment and uniqueness of the minimizing ray. A global phase remains at return. The argument establishes neither a fastest possible arbitrary transfer nor a preferred sequence of digits.

## Why positive contact strength spoils equality

Fix a finite nonzero norm R and a regular solution inside the contact domain. The [native contact term](NATIVE_CLOCK.md) is diagonal, phase independent and vanishes at zero amplitude. The endpoint cross equations are unchanged. In the interior the two diagonal equations along a putative geodesic must now have the same instantaneous phase rate. Projecting onto a and b gives

    ⟨a,Aa⟩ + h_a(sin θ) = ⟨b,Ab⟩ + h_b(cos θ),

where h_v(s) is the expectation in unit v of the contact diagonal evaluated at Rsv. For g > 0 it is nonnegative and vanishes at s = 0. Taking both endpoint limits and subtracting forces h_a(1) + h_b(1) = 0. Thus both profiles vanish on every contact. Their dynamics reduce to the linear equations above, whose only saturating profile occupies all contacts. This contradiction excludes attainment for g > 0. It gives no uniform gap above π.

Run `python -B transfer_opt.py` to recover the profile and integrate all 132 complex coordinates at squared norm 6. The first positive-to-negative crossing of chamber A's power derivative locates the transfer. The code verifies complete exchange before doubling the measured length by chamber symmetry. π is used only in final checks.

| g | first transfer | round-trip length |
|---:|---:|---:|
| 0 | 0.785398163397 | 3.141592653590 |
| 0.25 | 0.785553862889 | 3.141732330283 |
| 0.5 | 0.786021776798 | 3.142151955796 |
| 1 | 0.787905769739 | 3.143839456042 |
| 2 | 0.795646066955 | 3.150737777197 |

These are trajectories of the recovered profile. The positive-g rows are feasible lengths without a claim of global optimality. The earlier [weighted clock](NATIVE_CLOCK.md) still measures π because it tracks population angle alone. Here the changing relative phase contributes to length as well.
