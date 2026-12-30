# What happens when a line changes on the signed shell?

The [I Ching closure read](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/HEXAGRAMS_AND_THE_CLOSURE_READ.md) distinguishes rotating the three positions from transforming the two trigrams by XOR. A four-step return on the 24 signed Pascal records realizes **both** operations on the same six TIME records. Which sense of rotation appears depends on the sign of the record and the order of the steps.

## From a line change to an oriented return

Write each hexagram as (a,b), lower then upper, solid = 1 and bottom first with weights 4, 2, 1. At each position form the digit 2aᵢ + bᵢ. The [Yang Hui test](UNIFICATION.md) selects distinct digits i,j,k and gives a unique missing label f. Set X[ijk,f] = ε(i,j,k,f) with the sign of 0123 positive, zero on all other entries. Here the final index in the alternating symbol is the missing label f.

A single upper change uses XOR mask 1 on a digit. A lower change uses 2. A matched change in both trigrams uses 3. Only the first two are individual line flips. On a selected word and for each nonzero mask d, exactly one position keeps the word selected. It holds the digit f XOR d. Changing it exchanges that digit with f and reverses the sign.

The ordinary single-line graph on the 24 selected words consists of two disjoint 12-cycles. In the four-label quotient each is a threefold cover of a square. To see the extra structure, start with missing face 0 (TIME) and alternate lower, upper, lower, upper, always taking the unique surviving change. Here is Wind below Fire, with the missing label shown after a slash.

    123/0 → 103/2 → 102/3 → 302/1 → 312/0

The loop has returned to face 0 while replacing the values 1 → 3 → 2 → 1. On paired bits the replacement is (x,y) → (y,x XOR y), exactly the closure transformation R(a,b) = (b,a XOR b). This holds on all six TIME records. Repeat three times to recover the word. For another starting face f, translate all digits by XOR f before and after R. Reversing the order of the moves inverts the rotation.

On a TIME word the same return moves the last position to the front (T) when its sign is negative, and uses T² for positive sign. This follows by conjugating the above 3-cycle by the ordering of the three digits. Exchanging any two digits reverses both sign and cycle. Thus the distinction between R and T on the full 64 survives, while this six-element restriction links them. The active position is chosen adaptively. A sequence of four fixed bit flips would commute and could not produce a three-cycle.

Adding all matched changes connects the 24 words. Each label has six ordered records above it. From each record there is exactly one edge to each of the other three labels. This gives a six-sheet cover of the complete graph K₄ of antipodal trigram pairs. A triangular return with masks 2,1,3 exchanges two nonmissing digits and flips the sign. Forgetting the ordering loses this effect.

## The operator on all 64 hexagrams

Let M_d sum the three digit changes by mask d on the full register, and T_d permute the four labels by XOR d. The exact identities are

    M_d X = −X T_d
    M₃ X = −M₁ M₂ X .

The first equation follows from the sign reversal on distinct words. Off the shell, a repeated pair can be resolved by changing either copy of the repeated digit, yielding two opposite signs in the same column. Three identical digits give no contribution. Thus cancellation holds even without discarding rows. The second identity follows by composing the first. These linear operations differ from following one adaptive path. In particular M₁ and M₂ commute on the full graph. The order information above comes from restricting to surviving words at each step.

Let L = M₁ + M₂ be the ordinary six-dimensional binary cube adjacency. The augmented operator N = L + M₃ sums the three kinds of change. On X each M_d squares to identity. Hence, with J the four-by-four matrix of ones,

    (4I + N) X = (5I + L − L²/2) X = X (5I − J).

This gives a second-order route to the [folded GFD generator](FOLDED.md) using ordinary single-line changes alone. The raw single-line sum has eigenvalues −2, 0, 0, 2 on X. No shift and nonzero rescaling of that sum produces the one-plus-three degeneracy. The displayed quadratic is the unique polynomial of degree at most two giving the specified action at those three values.

With G the integral signed-and-base lift and H the native 132-coordinate Hamiltonian, the script verifies

    G Xᵀ (5I + L − L²/2) = H G Xᵀ .

This linear map selects four input directions. It does not identify the full six-bit dynamics with the whole physical cell. The sign reversal is essential in this convention.

## Which change supplies the doubled sink?

In [the core schedule](CORE_READ.md), order the face labels 0,1,2,3 by normals with trigram values 7,4,2,1. Those values differ from the BBP sector indices. A second copy of the upper move adds exactly the extra sink required at face 1,

    (4I + N + M₁) X e₀ = X (4,−2,−1,−1)ᵀ .

For fixed sectors 1,4,5,6 define p(z) = b₀ + b₁ z³ + b₂ z⁴ + b₃ z⁵. The quarter-turn filter compares the three ways to double a move.

| Doubled mask | b | p(i√2) |
|---|---|---|
| Upper, 1 | (4,−2,−1,−1) | 0 |
| Lower, 2 | (4,−1,−2,−1) | −4 − 2i√2 |
| Matched, 3 | (4,−1,−1,−2) | −6i√2 |

In normalized engine coordinates F each choice gives F b = H F e₀ − F e_d. The isolated cell treats these three real zero-sum vectors equally at energy 5. They have the same norm, the same TIME amplitude and zero loop currents. Their spatial amplitudes are permuted. The ordered detector distinguishes them. Neither the doubling rule nor the quarter-turn detector is derived from the ordinary unweighted line graph.

Run `python -B line_orbits.py` with NumPy and SciPy. It generates all 64 rows from the binary lines, compares the GFD atlas, checks every return and evaluates all three filter residuals using integers.
