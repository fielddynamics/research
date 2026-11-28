# EM06 · Four-port phase selection and polar/axial response

**Question.** How do neighbouring vortex phases generate different collective responses, and can the scalar, directional and axial fields be separated algebraically?

**Inherited:** forced Gram matrix, Hadamard junction, H36 four-port overlap, distributed vortex recruitment, previous five-cell exploratory experiments.

## Initial derivation

Let S have rows (1,1,1),(1,−1,−1),(−1,1,−1),(−1,−1,1). The orthogonal matrix U=[1,S]/2 maps four complex port amplitudes p to z=U^T p=(a,b). Its common amplitude is a=(Σp_i)/2; b=S^T p/2. The four equal phase patterns given by columns of U select one coordinate each. Equal-magnitude quadrature p=(1,i,−1,−i)/2 has a=0 and nonzero axial response. Define gauge-invariant bilinears

$$n=|a|^2+b^\dagger b,\quad P=2\operatorname{Re}(a^*b),\quad C=-i\bar b\times b.$$

For normalized in-phase excitation of m selected ports (each 1/√m), |a|²=m/4, ||b||²=1−m/4. This alone explains why scalar and directional input powers vary linearly with the number of coherent neighbours. It does not establish the absolute dynamic peak values; those depend on the native response operator. If an equivariant transfer from identical neighbour excitations to the scalar/vector Origin decomposes into gains h_0(t), h_1(t), then the powers become |h_0|² m/4 and |h_1|²(1−m/4), at common time. Investigate the transfer functions rather than fitting the observed peaks.

The inherited local overlap W has two −2/9 lateral contrast eigenvalues. In the symmetric lateral/base sector, its orthonormal 2×2 matrix is [[4,√3],[√3,6]]/9, with eigenvalues 1/3 and 7/9. The filtered rank-one W_c has eigenvalue 13/18 and three zeros. W is a hopping overlap, not by itself the unitary four-port junction. This distinguishes propagation, signed contrasts and the central branch.

## Research work

1. Calculate exact finite-cell transfer matrices $T(t)=P_O e^{-iH_{star}t}B_{in}$ for different launch profiles. Decompose under tetrahedral permutations and examine when the two-gain form is exact (orientation and ports matter).
2. Map complex phase combinations at fixed norm, computing scalar intensity, P, C, charge read and energy independently. Locate extremal states and null directions algebraically; compare arbitrary amplitudes with equal phase patterns.
3. Repeat with loaded backgrounds in the inherited nonlinear vortex model, where a broken symmetry may mix scalar and vector channels. Measure the mixed response tensor and cross terms rather than prescribe them.
4. Compare the polar/axial bilinears with EM01's vector/bivector decomposition. Under spatial inversion and complex conjugation track signs explicitly; establish which combinations could represent radial E and circulation B without conflating circulation and signed charge.

**Output:** symmetry-resolved transfer kernels, phase diagrams and exact W spectra. The input decomposition and example phases are verified numerically in `../verify_algebra.py`.
