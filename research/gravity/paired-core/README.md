# 08 · How the octahedral core compares two labels

[Illustrated study](paired.pdf) · [matrix construction](paired.py) · [15-site tests](test_paired.py) · [36-site tests](test_native.py) · [clock table](clock.csv)

Study 07 compared two frequency labels by changing a shared reference four times. We asked whether the center of the 15-site cell can supply those changes between returns. Its uniform couplings leave all corner contrasts invisible to an origin drive at every time. Using the six octahedral sites explicitly gives another construction.

## What is exact [T]

- The 16 ordered pairs divide into four equal groups. One has the four equal pairs. Each other group holds both directions on two opposite tetrahedral edges. Requiring common relabeling symmetry and slot exchange selects this partition uniquely among partitions into four blocks of four. This is a statement about grouping signals after a common four-label frame is given.
- The 15-site return of Proof 31 exchanges the opposite edge sums. Three gradient differences fit the contrasts between the two corner families. The three remaining differences are orthogonal circulations and require sign reversal. A fixed isometry with its adjoint for decoding, the original cell at time pi and three independent unit-energy coordinates give the entire map exactly. Fewer additional coordinates cannot work with this phase convention and direct-sum architecture. A second construction that bypasses all six differences gives the same operator.
- Applying the Walsh transform to this paired return gives exactly the four-reference product of study 07. The new implementation uses a joint encoder and three extra modes. Its resource count is outside the eight-gate theorem of study 07. A spectator slot requires four slices of the 16-entry table. Local signs, transforms, the turn and the output order are still specified.
- As a separate check the two additions F(a,b,c) = (a+c,b+c,c) satisfy F = Q swap23 Q for Q(a,b,c) = (a+b,b,b+c), with addition by XOR. Thus the 40/24 decomposition of an interchange can be transported into these relative coordinates. The identity requires this basis change. The 21-direction routing is tested separately on the frequency labels of Proof 35.
- Under the full 36-site graph the two copies of the three edge circulations have energies zero and two, and the filtered links annihilate each. The three symmetric modes give the required minus sign at half the model interval. At the full interval both triplets give plus. In fact only two eigenvalues of the isolated graph give minus at pi, even if the auxiliary space is chosen without regard to the tetrahedral symmetry. The proof uses exact rational roots of the characteristic polynomial, since an odd integer energy is necessary and sufficient.

## Conditional physics [E]

A Hamiltonian for the full fixed encoder, a demonstrated physical relative time unit, the final turn and the gain law remain missing. Scaling the 36-site Hamiltonian by one half relative to the 15-site clock is a sufficient example, with other odd half-integer multiples also giving minus on the symmetric triplet. There is no selection of this rate in the tests. A useful next test is whether the native clock convention or a coupled return fixes a relative phase without changing that rate by hand. No measured gravity or electromagnetic data enter this study.

## Reproduce

Use Python 3.10 or newer with SymPy, NumPy and SciPy in this directory.

    python3 -B paired.py
    python3 -B -m unittest -v

The first command prints the summary in results.txt and regenerates clock.csv. Its last digits can vary across floating-point libraries. The second runs 41 tests. The two Clock tests use the independent numerical exponential and the rest use exact matrix or finite computations. The clock table gives maxima over normalized inputs at each time separately. It does not track a single input trajectory. Build the PDF by running pdflatex paired.tex twice.

## Sources

- [Proof 31](https://github.com/fielddynamics/research/blob/953376f/proofs/hadamard-vortex-return/proof.tex), Theorem 1, Sections 2 and 5. The proof establishes the endpoint operator. The study verifies its use and independently evolves the original negative-link solution.
- [Proof 35](https://github.com/fielddynamics/research/blob/953376f/proofs/hadamard-gravity/proof.tex), Lemmas 1 and 2 and Theorem 3.
- [Letter 3](https://github.com/fielddynamics/research/tree/953376f/papers/letter-3-field-closure-of-tetrad-frame), the lower-slot interchange.
- [Study 03](../frobenius-action/), [study 06](../singer-routing/), [study 07](../return-to-route/). The unchanged native_cell.py from study 03 is bundled for independent reproduction. The stage IX graph uses the directed-tile order in its build function. Relative links refer to the full tree.
