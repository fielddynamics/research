# Does the sixfold gate operator describe one step of the field?

**The signed gate permutation has order six. Two independent tests rule out a universal step of this form in the specified dynamics.** One uses energy conservation in the nonlinear cell. The other bounds every reciprocal vacuum transfer, even if amplitude is lost outside the register.

## Three rotations with different jobs

In the paired I Ching coordinates x = (c,u,k), the register rotation R multiplies all coordinates by ω. It fixes every centered hyperplane indicator Vq = 4·1[q·x = 0] − 1. These columns have squared norm 192. The normalized columns A = V/√192 form a real orthonormal basis of the 21-gate space. The other two 21-dimensional sectors in the full register are rotating characters of R and are absent from these gate columns.

The coordinate rotation σ cycles (c,u,k) to (u,k,c) and permutes the projective labels q in the same order. The cube sign S̃ is negative on the four odd-weight binary normals and positive elsewhere. On the gates C = σ S̃ satisfies C³ = S̃ and C⁶ = I. There are three fixed labels and six length-three cycles of labels before signs. The TIME gate 111 receives a minus sign. The signed Chinese Pascal shell χ, a difference of conjugate gate columns, is fixed by C. Thus neither of these inputs alone traverses six distinct states. Preparing a ±120° progression on the TIME orbit is yet another operation. It selects a rotating R character.

## One forbidden transition at every amplitude

Take q = 110. The required next label is 101, with positive sign. Start with either normalized column multiplied by a common amplitude a in chamber A, with all other sites empty. For the linear surface block H_A the code verifies by integer multiplication

    V110ᵀ H_A V110 = −192
    V101ᵀ H_A V101 =  576.

Their linear energies per unit power are −1 and 3. Every one of the twelve A contact pairs has squared entry sum 2 in both unnormalized columns. The nonlinear contact radii are therefore identical, |a|/√192, and their contributions to the energy difference cancel. The core starts empty so changing its coupling cannot alter these endpoint energies.

The required transition would increase the conserved energy by **4|a|²** at any nonzero admissible amplitude. At a = 0.75 the difference is 2.25 in both the original and corner engines at contact strengths zero and one. Overall phases cannot change this difference. This excludes a complete norm-preserving C step for all gates at any time. Equality after a projection retaining full input power would also force zero power in the other coordinates.

There is a second consistency check for exact returns. The autonomous, phase-covariant real-coupling flow F satisfies conjugation times F(t) times conjugation = F(−t). If real input X evolves into a real output Y times a phase e^{iφ}, then Y evolves back into X times the same phase after that interval. A three-cycle of distinct real gate rays cannot repeat such a step. This argument assumes the entire state is returned up to phase.

## All-time error bound for partial transmission

Use the [Study 27](TRANSMISSION27.md) periodic pair at unit hopping, zero crystal momentum and vacuum amplitude. Its real symmetric Hamiltonian makes the propagator symmetric under transpose. The checked chamber and site interchange symmetry identifies the B0 → A1 block with the reversed block. Hence its compression M(t) in the same real gate basis at both ends satisfies M(t)ᵀ = M(t) at every time. A same-chamber vacuum compression in the isolated real symmetric model is also symmetric.

Each of the six label triples has three directed entries with no reversed entries in C. Consequently

    ‖C‖²_F = 21,     ‖(C − Cᵀ)/2‖²_F = 9,     ‖(C + Cᵀ)/2‖²_F = 12.

A symmetric M overlaps only the symmetric part. Cauchy–Schwarz bounds its squared normalized overlap with C by 12/21. For every nonzero M,

    min over complex b of ‖M − b C‖_F / ‖M‖_F ≥ √(3/7) ≈ 0.654654.

At times 0.25, 0.5, 1 and 2 the residuals are 0.9720, 0.9862, 0.9885 and 0.9871. The bound survives any common real orthonormal change of the two gate frames, including the proposed rotation to the contrast space.

The [registration tests](CLOCK34.md) time particular finite-amplitude preparations. Those are separate questions from implementing one operator on every gate. These obstructions leave open projected recurrences of selected inputs, history-dependent steps with a retained auxiliary state, and responses linearized around a circulating background that breaks vacuum reciprocity.

Run `OPENBLAS_NUM_THREADS=1 python -B cycle34.py` from the engine root. The test reconstructs the masks, verifies the projective cycles and compares the exact endpoint gap with the JavaScript engines.
