# Spectral addressing and collective settlement

Status: exploratory proof workspace (provisional GP-11; numbering not assigned). Address is the primitive label in this model; spatial location is not assumed. Physical identification remains open.

## Exact algebra

1. [T] f(K,s)=1+sK+K²; f(K,+1)=f(K+1,-1). At K=4 the shared signature is 21=1+4+16=1+12+4+4. Equality of dimensions does not supply a nonzero physical intertwiner.
2. [T] On V=(C^4)^⊗3, let C be simultaneous rotation of the three nonzero labels in each factor. C³=I, tr C=tr C²=1. Its character projectors Q_j=(I+ζ^{-j}C+ζ^{-2j}C²)/3, ζ=exp(2πi/3), have ranks 22,21,21. Removing the common mean gives 1+21+21+21. Proof 26 gives the invariant contrast grades 1,4,16. The 21 dimensions are not automatically 21 physical destinations.
3. [T] For a,k,b in F₂⁶, W[k,a]=(-1)^(k·a)/8. If D_b[k,k]=(-1)^(k·b), W†D_b W=T_b with T_b|a>=|a⊕b>. The native rotation acts linearly over F₂ and fixes only zero. C T_b C⁻¹=T_{Cb}; hence only b=0 commutes with C. Also only b=0 preserves the invariant sector: T_b sends the unique fixed-address basis vector to |b>, which is invariant only for b=0.
4. [T] For two distinct normalized size-three orbit sums A,B, w=(A-B)/√2 is invariant and orthogonal to the common mean. R=I-2ww† exchanges A,B, preserves the common mean and commutes with C. H=(πℏ/τ)ww† realizes R at τ. This is a constructed Hamiltonian, not a derived native coupling.
5. [T] If [H,C]=0, Q_j H Q_k=0 for j≠k. Opposite characters tensor to the trivial character. A compensated pair can therefore be symmetry-allowed, but symmetry does not force a nonzero coupling.
6. [T, conditional representation] Extending the four-label permutation representation by a fixed fifth label gives character multiplicities (3,1,1), versus (2,1,1). The invariant dimension of V⊗reference grows from 86 to 108. This is an added tensor factor assumption; it does not show that a physical pyramid supplies it.
7. [T, conditional coupling] For a neutral auxiliary m orthogonal to V, H=g(wm†+mw†) implements R on V at τ=πℏ/|g| and returns m to zero for all initial states in V. For independent core clock Ω, synchronization requires Ωτ to equal the desired return phase modulo 2π. No absolute frequency follows.
8. [T] A reversible operation cannot map every (a,b) to (b,b) without retaining the distinguishing input information. For a fixed b and N orthogonal source labels, an auxiliary output needs at least N orthogonal states. This does not prohibit a reversible swap or a known-source transfer.

## Inherited foundations

- [GP-3](../gp3-coupling-signatures-and-hinge/): common signature is not a physical coupling.
- [GP-4](../gp4-registration-and-coherence/): registration and coherent selection.
- [GP-5](../gp5-two-site-transfer-bound/): matching cannot create a missing interaction.
- [Proof 26](../../../../../proofs/recursive-field-closure-response/): recursive read and settlement.
- [Proof 31](../../../../../proofs/hadamard-vortex-return/): explicit 15-site return, conditional recursive wiring.
- [Proof 32](../../../../../proofs/shell-reflection-obstruction/): particular compressed bilinear reads lose directional information.
- [Test 84](../../../../../research/nuclear/shell-closure-lab/test-84-antipodal-clock/): relative clock; absolute scale and preparation remain open.

## Research queue

A. Verify the algebra independently with exact integer matrices; retain source and logs.
B. Compute minimum invariant interaction order required to separate all address orbits. Compare one-body, pair and triple relational terms.
C. Distinguish address discrimination (diagonal spectral encoding) from address exchange (off-diagonal dynamics).
D. Derive the fifth-reference representation and coupling from a specified native graph/action; include K=4 and zero-coupling controls.
E. Establish frequency ratios from independent link parameters, not fitted target returns.
F. Define readout and collective settlement, test conservation and reversibility including auxiliary information.
G. Only after A–F, compare predicted observables against conventional resonator dynamics and actual pyramid measurements.

## Scope

No physical relocation, universal address frequency, K=5-exclusive transport mechanism, or historical function is established. This workspace records algebraic deductions and conditional constructions only. Previous exploratory numerical claims are not imported as verification evidence; fresh executable checks are required before promotion to the numbered core proof index.
