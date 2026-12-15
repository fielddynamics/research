# 07 · From the four-port return to the 21-direction cycle

[Illustrated study and appendix](bridge.pdf) · [construction](bridge.py) · [32 tests](test_bridge.py) · [case table](diagnostic.csv)

[Study 06](../singer-routing/) asked which local rules single out the route of [Proof 35](../../../proofs/hadamard-gravity/). Here we ask whether [Proof 31](../../../proofs/hadamard-vortex-return/) can implement that step. The companion note gives the arguments. No measured constants enter.

## Results [T]

1. With the fixed zero reference, the specified library preserves the subspace of functions of the three zero/nonzero indicators. Its seven nonempty support patterns contain 1, 1, 1, 3, 3, 3 and 9 directions. A permutation realized with these operations must preserve the three singleton directions as a set. This excludes every single 21-cycle in this library.
2. Allow simultaneous shifts of a pair of frequency labels before and after the equal-weight wiring of Proof 31, section 5. Multiplying the four resulting signs tests inequality. Two local signs turn the result into the entries of the unnormalized four-point Hadamard matrix. Conjugating by a normalized Hadamard on the target then adds the control symbol into the target by XOR.
3. Applying that operation twice gives (a+c,b+c,c). Turn the last slot by a nontrivial cube root and read it first to get the desired step. The matrix agrees on every input, including all 64 original addresses when transformed back with the trace Walsh basis. On the 21 contrasts it gives the Proof 35 ordering. With the same comparisons and no final twist the periods are 1, 2, 2, 4, 4, 4, 4.
4. Appendix A gives a lower bound of eight paired uses for those two additions with fixed output assignments on the full 64-dimensional space. It allows arbitrary free one-slot unitaries, no ancilla and any interacting pair. This is a count of uses of the wired operator. It does not count individual graphs, sweeps, elapsed time or operations on the contrast subspace alone. The analytic argument covers arbitrary unitaries. Tests check the supporting identities and discrete cases.
5. Among the 54 alternatives on page 3, lower-slot agreement at step three and zero overlap with the starting middle set at steps four and five select exactly the two mirror routes. Each test is necessary for this particular three-test certificate. An unknown transmission generally confounds uncalibrated intensity readings.

## Premises and open question [E]

The reference control is extra. A sign on the two address ports where the chosen trace bit equals one is equivalent to a frequency translation. This is different from merely relabeling the addresses. The choice of the two interacting pairs, their timing, the output order and the twist are also specified. Nothing here shows that an undriven chamber implements this sequence. A free redistribution of arbitrary labels across slots would change the model.

A concrete follow-up is to derive, or rule out, a shared reference sequence from the unforced chamber dynamics. A distinguishing test would track the joint two-port sign on the four return intervals and whether the intermediate operations break independent slot symmetry while restoring the common turn after the full comparison. The ordinary output of the three Walsh sweeps alone cannot make that determination. The conditional physical interpretation of G in Proof 35 is unchanged.

## Reproduce

With Python 3.10 or newer and SymPy, run from this directory

    python3 -B bridge.py
    python3 -B -m unittest -v

The first command regenerates schedules.csv and diagnostic.csv and prints results.txt to the terminal. The second runs the tests logged in checks.txt. All matrix comparisons are exact. Run pdflatex bridge.tex twice for the note. The PDF uses the notation of Proof 35. The matrix H in this study is normalized, and W is the normalized field-trace Walsh with the last two rows exchanged. CSV symbols 2 and 3 denote omega and omega squared. Slots and cycle positions are zero-based in the code.

## Sources

- [Proof 31, section 5](https://github.com/fielddynamics/research/blob/953376f/proofs/hadamard-vortex-return/proof.tex) for the equal-weight wiring, the local return R and sign J.
- [Proof 35](../../../proofs/hadamard-gravity/proof.tex) for the contrast basis, routing and scan model.
- [Letter 3](https://github.com/fielddynamics/research/tree/953376f/papers/letter-3-field-closure-of-tetrad-frame) for the lower-index interchange motivating the equality test. Its use on frequency labels is a modeling choice.

Study 06 and repository links refer to the full research tree. The study 07 code runs independently.
