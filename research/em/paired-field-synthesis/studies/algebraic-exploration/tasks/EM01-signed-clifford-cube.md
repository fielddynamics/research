# EM01 · Signed Clifford cube and the origin of rotational structure

**Question.** The same eight addresses support a Walsh association scheme and the Clifford algebra. What distinguishes ordinary neighbour exchange from the multiplication which generates Maxwell's grades?

**Inherited:** `gfd_algebra.canonical_sign_matrix`, `parity_completion`, `fwht`; coupling-algebra A0–A3; Maxwell on the cube; Hadamard cube proof.

## Initial derivation

Write the cube address as a bitmask `a` in {0,...,7}. Let X_i flip bit i and Z_i multiply by (-1)^{a_i}. The unsigned cube adjacency is A1=X_0+X_1+X_2. The signed Clifford generators (left multiplication by e_i) are

$$L_i=X_i\prod_{j<i} Z_j.$$

Thus L_i²=I, L_i L_j=−L_j L_i for unequal i,j. The unsigned X_i commute. Their underlying nonzero pattern is the same, but their signed products differ. On a face, X_i X_j X_i X_j=I, whereas L_i L_j L_i L_j=−I. A diagonal sign change cannot turn one into the other: the product of signs around the closed loop is invariant.

Consequently

$$\left(\sum_i k_iL_i\right)^2=|k|^2 I,$$

while $(\sum_i k_iX_i)^2$ also contains the pair terms $2k_i k_j X_iX_j$. At k=(1,1,1), the unsigned spectrum is (3,1,−1,−3) with multiplicities (1,3,3,1); the signed spectrum is ±√3, each fourfold. This provides a direct link to two different dispersion algebras: the association scheme organizes scalar convolution; Clifford multiplication organizes the vector derivative. They are not interchangeable just because both connect the same vertices.

The unsigned antipode A3 has square +I. The oriented pseudoscalar L0 L1 L2 has square −I, and maps each blade to its complement with a sign. Only the latter is a quarter-turn in electromagnetic duality. For F=E+IB, IF=−B+IE, so the convention is (E,B)→(−B,E); −I is the opposite quarter-turn. The existing verifier implements IF correctly; the README's verbal ordered pair chooses the opposite orientation.

## Research work

1. Express all Clifford generators in the Walsh basis. Classify which grade blocks mix and which are preserved by cube rotations. Compare with the commuting A_d algebra and the actual H36 ports.
2. Enumerate oriented square-face holonomies and candidate phases on the physical neighbour graph. Distinguish an algebraic sign convention from a dynamical magnetic flux; investigate how a local frame rotation changes the signs.
3. Construct the free Fourier symbol −iΣ k_i L_i and project onto Maxwell's divergence-free sector. Track how its two propagating polarizations sit in the six field components rather than assigning one degree of freedom to each address.
4. Lift the calculation to spacetime Cl(1,3), including the time leg and relative three-dimensional bivector convention. Compare the 16 grades to the K² state space without identifying them by cardinality alone.

**Output:** signed/unsigned operator dictionary, exact multiplication table, grade transition diagram, and spectra. Initial matrix results reproduced in `../verify_algebra.py`.
