# Cuo, Zong and the four gate blocks

*GFD Field Lab · Study 36 · The two classical hexagram operations*

**Cuo selects exactly 16 of the 19 internal directions in the constructed hybrid.** The two Pascal labels are the only individual gates fixed by Cuo, Zong and the coordinate cycle together. The signed Pascal state is uniquely distinguished by its exchange sign. Its symmetric partner can mix with another invariant state.

The clearest physical connection is to the previous interface experiment. At first crossing, exactly 3/4 of the arriving power lies on the 16 active projective labels. That fraction follows from the translation symmetry of the actual links. It does not require electromagnetic or gravitational input.

## Try the experiment

Open **Experiments → Cuo & Zong** in the simulator or the standalone **GFD-Cuo-Zong.html**. Change a hexagram and apply either operation twice. In the separate gate view, compare labels 231, 110 and 111. In the five-cell experiment compare the signed shell with the TIME triple, then switch between port 0 and port 1. Export the trajectories with **Save CSV**. The display distinguishes R-sector power from directed triangular core currents.

## From six lines to four blocks

The chosen identification pairs lines 1 and 4, 2 and 5, 3 and 6. Write x = a + ωb with the bottom trigram first and ω² = 1 + ω. The three field coordinates are (c,u,k). The engine stores (f,c,u) with f = c + u + k, using binary pair code 2a + b. The label display uses field code a + 2b. The independent check converts all 64 bit strings in both directions.

Cuo C sends x to x + ω²(1,1,1). Zong Z sends x to ω times the conjugate of the reversed triple. Thus Z = E τ₁₃, ZσZ = σ⁻¹, and C commutes with σ, E and Z. Adding τ₁₃ to σ generates the spatial permutation group S₃. With E already present one recovers τ₁₃ = EZ. The two classical operations are defined on hexagrams. Interpreting Walsh modes as dynamical coordinates is the modeling step.

Write w(q) for the real unit Walsh character with sign (−1)^Tr(q·x), where Tr(t) = t + t². The centered unit gate g(q) is the normalized sum of w(q), w(ωq), w(ω²q). Define d(q) = q₁ + q₂ + q₃ in the field. Cuo multiplies w(λq) by (−1)^Tr(λω²d(q)). The signs are all positive when d = 0. Otherwise exactly one is positive. The projective line d = 0 contains five labels.

| Labels | Count | Exchange action | Cuo | Cycle σ |
|---|---:|---|---|---|
| Generic non-Fano | 12 | Six pairs | Active | Four triples |
| Odd binary | 4 | Fixed | Active | 111 and a triple |
| Even binary | 3 | Fixed | Inactive | One triple |
| Pascal | 2 | One pair | Inactive | Both fixed |

This yields 12 + 4 + 3 + 2, with trace checks tr C = 1 + 15 − 16 = 0 on the full register and tr E = 7 on G. The table is a common grouping of labels. Its rows need not be irreducible subspaces or dynamically independent. Each label stands for one gate in G and a full three-dimensional block when the two rotating companions are included.

## The exact mixing law

For an active label let w₀ be the positive character and w₁,w₂ the negative ones. Define y = (2w₀ − w₁ − w₂)/√6 and z = (w₁ − w₂)/√2. In the ordered basis (g,y,z),

    C = [   −1/3     2√2/3     0 ]
        [  2√2/3       1/3     0 ]
        [      0         0    −1 ].

On an odd binary label the signs in the order (q,ωq,ω²q) are (−,+,−) in this field-trace convention. Reordering the characters changes the location of the plus sign. The power split is independent of that convention.

One application leaves **1/9** in the gate and **8/9** in its rotating contrast. A second application returns the entire state. Even treating C as a Hamiltonian gives a gate power 1 − (8/9)sin²t, bounded below by 1/9. Neither process selects α. For the discrete operation the squared determinant of the compressed gate map is 9⁻¹⁶.

Let Π be the orthogonal projector onto the 42 rotating modes. The 16 columns [3/(2√2)]ΠCg(q) agree with the [Study 35](SCHUR35.md) Walsh construction. Their exchange decomposition is **10 even + 6 odd**. Exchange pairs the twelve generic labels, so its six odd combinations must have odd destinations. A strictly exchange-even target loses those six directions. Commutation with E means preserving exchange parity, including its negative sign.

## What singles out the throat

Write p and p̄ as 231 and 321 in the last-entry-one convention. Both σ and C fix their gate vectors individually. E and τ₁₃ each swap them, so Z fixes each. The joint fixed space inside G has dimension **three**. An orthonormal basis is

    X = (g(p) − g(p̄))/√2 = χ/√24
    Y = (g(p) + g(p̄))/√2
    A = [g(110) + g(101) + g(011)]/√3.

X is the only exchange-odd direction in this space. Y and A have identical signs under all these tests and the same positive cube parity. The operator |A⟩⟨Y| + |Y⟩⟨A| commutes with every one of those symmetries and mixes the two states. This is a counterexample to protection of the whole pair by symmetry alone.

For label-preserving maps the two exceptional labels really are special. The cycle rotates each exceptional label's two companions with eigenvalues ζ and ζ². Neither can receive a σ-fixed gate equivariantly within that label. The other three inactive gates have no such obstruction. Routing the pair across chambers follows if one also demands attenuation and admits only a duplicate chamber as the alternative destination.

## Completing the hybrid explicitly

All of C, Z, E, σ and R preserve the span of the five inactive gates, as does the extended parity. Sums, products and exponentials of these actions cannot supply the three missing even-binary contrasts. An additional, symmetric rule does so without a fitted angle. Define Cⱼ to flip just the two lines of pair j. Their product is C. On each even binary label precisely two flips give the same active contrast while the third acts trivially.

    L₁₆ = [3/(2√2)] Π C P₁₆
    L₃  = [3/(4√2)] Π (C₁ + C₂ + C₃) P₃
    L   = L₁₆ + L₃.

Here P₁₆ and P₃ project onto the corresponding gate inputs. The engine verifies L†L = P₁₉ and exact agreement to numerical precision with the independently constructed frame. These 19 modes split into 13 exchange-even and 6 exchange-odd directions. The extra flips are a choice of register operations. They are absent from the native time step.

With P₂ the Pascal projector, the equal-coupling construction is

    H = I₂ ⊗ i(L − L†) + σᵧ ⊗ P₂
    J_A→B = i[P_A,H] = σₓ ⊗ P₂
    det T_A = cos²¹(θ) exp[−i φ (17 + 4s)].

H commutes with σ, E, extended cube parity, Z and the associated grade. It does **not** commute with Cuo. Conjugation by C reverses the internal generator on the active sixteen. The doubled commutator has Frobenius norm 16. Cuo can define a contrast without being a conserved symmetry of its directed rotation. The grade phase ratio 17/13 holds away from determinant zeros. Setting cos²θ = α adds the electromagnetic premise of the [previous synthesis](SYNTHESIS35.md).

## The actual chamber coupling

For the native isolated corner cell Cuo extends to a proper rotation of the six axial sites. The Hamiltonian and reciprocal contact list respect it. Z and σ do not even commute with the native surface block in these coordinates. In the native gate-to-gate hopping, the following entries are sums of squared matrix elements over unit input and output gates. They are leading t² power coefficients summed over launches. The last column includes all B coordinates.

| A input | B generic | B odd | B even | B Pascal | B total |
|---|---:|---:|---:|---:|---:|
| Generic | 48 | 12 | 0 | 0 | 60 |
| Odd | 12 | 16 | 0 | 0 | 28 |
| Even | 0 | 0 | 9 | 0 | 18 |
| Pascal | 0 | 0 | 0 | 4 | 4 |

The 16 + 5 separation holds in this direct matrix. The two Pascal columns contribute 4 of the 110 total leading units. Within chamber A, the coupling from the two Pascal gates into the three even gates has identical columns (−1,0,2)ᵀ. The signed combination cancels and the symmetric combination survives. This directly exhibits the difference between their protections. Only the constructed hybrid routes all inter-chamber current through the pair.

## Why three quarters leave the local reduction

Let T_d translate every field coordinate by the same d. The four T_d form V₄, and Cuo is one of the three nonidentity elements. The projector P = Σ_d T_d/4 selects the constant and the five inactive label triples on a chamber. This follows because a character is invariant under every such translation exactly when d(q) = 0. The complement consists of the 16 active triples. The positive eigenspace of C alone is larger.

For an outgoing amplitude v on a **single port**, the four translated copies are orthogonal on the actual incident supports. The engine verifies Bᵀ T_d B = 0 for all three nonidentity translations on each of the four maps B from source chamber A into a neighbor's two chambers. Hence for every nonzero such v and every translation character ψ,

    ‖(1/4) Σ_d ψ(d) T_d v‖² = ‖v‖² / 4.

This explains the exact 3/4 in the [previous Pascal test](PASCAL35.md). Its local 13-dimensional space lies in the translation-invariant sector, and for these two inputs the retained 1/4 fills the entire invariant share. The identity concerns the first incoming field. Later amplitudes can interfere with earlier arrivals.

| Source in A | Generic | Odd | Even | Pascal | Constant |
|---|---:|---:|---:|---:|---:|
| Signed X | 3/4 | 0 | 0 | 1/4 | 0 |
| Symmetric Y | 62/216 | 100/216 | 19/216 | 8/216 | 27/216 |

These are fractions of the leading neighbor power, including all three modes per label. They are identical across ports. In particular the signed shell feeds the twelve generic labels while avoiding all four odd labels at this order.

## Why the off-axis share is 8/9

For either full Pascal launch, port 0 has an R-fixed state v. The three other neighbors are T_d v under the simultaneous spatial and internal symmetries of the star. Extend the translations to the six core sites. R cycles the three nonidentity translations. Write P_R = (I + R + R²)/3. For d nonzero,

    P_R T_d v = (4P − I)v / 3
    ‖(I − P_R) T_d v‖² = (8/9) ‖(I − P)v‖².

The first identity is a group average. The second uses orthogonality of P and I − P. Initially this gives a rotating fraction (8/9)(3/4) = **2/3** on each off-axis neighbor and zero on the axial neighbor. The 8/9 relation continues with the evolving translation share. The first-crossing value 3/4 need not persist.

**The same symmetry forbids core winding for both full Pascal inputs.** In the axial neighbor, R cycles the three positive axial sites and separately the three negative sites. Its fixed core therefore has at most two distinct complex amplitudes. Every other core is a permutation of these six entries. Every triangle must repeat at least one amplitude, giving zero current on the edge between the two equal sites. This argument holds at all times for the symmetric five-cell model while the dynamics remain defined, including nonlinear contacts. The TIME triple preserves R but breaks the diagonal translations, so its off-axis neighbors need not satisfy this constraint.

In the nonlinear five-cell run at t = 2, the signed input has a 68.73% nontrivial translation share and a 61.09% rotating share on port 1. The corresponding symmetric figures are 73.76% and 65.57%. Through t = 8 neither input produces a directed triangular loop above threshold in 400 samples. The equal-phase TIME triple breaks the translation symmetry and produces 229 such samples, or 222 with contact disabled. Rotating-sector power by itself does not establish circulating bond currents or gravity.

## Reproduction

Run from the source folder with Node, NumPy and SciPy. Browser checks use Chromium and Playwright.

    python -B bundle.py
    OPENBLAS_NUM_THREADS=1 python -B audit36.py
    node audit36.js
    python -B register36_browser_test.py

The Python audit reconstructs all 64 line operations and all Walsh labels, tests the 128-state generator, verifies the star permutations and uses integer port weights and rational power fractions. The Node audit checks six 400-sample trajectories at spacing 0.02. The largest absolute symmetry residual for the two Pascal preparations is below 2 × 10⁻¹⁶ in power and the largest sampled energy or power drift across the six runs is below 4.1 × 10⁻¹². The loop threshold is 10⁻⁸ per directed edge. See data36/exact.json and the six CSV files. No gravitational term, angle or clock correction is inserted into the trajectories.
