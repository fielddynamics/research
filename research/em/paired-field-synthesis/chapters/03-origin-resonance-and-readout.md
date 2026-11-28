# 03 — Exact Origin resonance and readout

The paired equations can be solved for the complete Origin response without fitting any frequency or adding any oscillator. Let lambda denote the dimensionless spectral parameter (not a physical frequency calibration), and R(lambda)=(lambda I-H)^(-1) for lambda off the spectrum. Since H is real symmetric, tile-to-Origin and Origin-to-tile resolvent entries agree by transposition.

## 2.1 Two spectral denominators

$$d_0=\lambda^3+6\lambda^2-11\lambda-24,$$
$$d_1=\lambda^4+2\lambda^3-19\lambda^2-4\lambda+32.$$

The Origin-to-Origin block is diag(g0,g1,g1,g1), where

$$g_0=\frac{\lambda^2+6\lambda-3}{d_0},\qquad g_1=\frac{\lambda^3+2\lambda^2-11\lambda+4}{d_1}.$$

These are obtained by exact Krylov reduction and independently verified by multiplying the explicit four resolvent columns by lambda I-H. The central and lateral inputs have distinct transfer functions.

## 2.2 All face-channel transfer functions

For a unit A-side port address A_ij input the Origin scalar transfer is

$$R_{a,A_{ij}}=\begin{cases}-(\lambda+3)/d_0&i=j,\\2/d_0&i\ne j.\end{cases}$$

The B-side transfer is identical. The vector transfer from A_ij is

$$R_{\mathbf b,A_{ij}}=\begin{cases}-(\lambda^2+\lambda-4)s_i/d_1&i=j,\\[(\lambda-3)s_i-(\lambda+1)s_j]/d_1&i\ne j.\end{cases}$$

The B-side vector transfer is its negative. For normalized pair sum/difference inputs multiply the respective transfer by sqrt(2). These functions also apply to an external harmonic forcing of the linear equation, off resonance and with the appropriate boundary/initial conditions. At an eigenvalue they are interpreted only by limits where the matrix element has a removable singularity.

Examples: at lambda=0 the bright self response is g0=g1=1/8, despite different dynamics. The full H is singular, so this is the zero-frequency continuation of the *projected* resolvent, not an inverse of H. At lambda=3 the lateral vector numerator selects s_j; at lambda=-1 it selects s_i. Both values are full-H eigenvalues but are not poles of these bright transfer functions. This directional selectivity follows from the inherited geometry and hopping; physical frequency mapping is not known.

## 2.3 Exact reduced chains

An orthonormal Lanczos basis from the scalar Origin gives

$$H_0=\begin{pmatrix}0&2\sqrt2&0\\2\sqrt2&-3&2\sqrt3\\0&2\sqrt3&-3\end{pmatrix}.$$

Each of the three polar coordinates generates the same four-dimensional chain,

$$H_1=\begin{pmatrix}0&2\sqrt2&0&0\\2\sqrt2&-1&2\sqrt2&0\\0&2\sqrt2&-2&\sqrt2\\0&0&\sqrt2&1\end{pmatrix}.$$

All four chain subspaces are mutually orthogonal; their bases intertwine with the full H exactly. These are collective Krylov coordinates, not additional physical sites or a literal arrangement of geometric oscillators. Their characteristic polynomials are d0,d1.

![Origin spectral weights](../studies/paired-face-dynamics/figures/origin-spectrum.svg)

The scalar poles are approximately -7.07528, -1.38099, 2.45627. The polar poles are approximately -5.25184, -1.37405, 1.35622, 3.26968. Their Origin spectral weights are recorded in results.json. In particular the two negative poles near -1.38 have a small spacing (~0.00694 in model units). A joint excitation could show a slow interference envelope in a scalar-vector bilinear; this is a candidate to investigate, not an identified physical clock.

## 2.4 Complete parity spectra and visibility

The exact characteristic polynomials of the 17-dimensional even and 19-dimensional odd blocks are

$$\chi_+=\lambda^2(\lambda-2)^3(\lambda^3-7\lambda+2)^3d_0,$$
$$\chi_-=\lambda^3(\lambda-3)(\lambda-2)^2(\lambda+1)d_1^3.$$

The Origin-visible space is therefore 3+3*4=15-dimensional. The complement is 14 even and 7 odd dimensions. It is invariant under H and invisible to the entire four-coordinate Origin history in the isolated linear system. The filtered external histories have rank 26 and contain the Origin-visible subspace, so 11 of those 21 dimensions can still be seen through filtered port histories, and 10 are invisible to both. This is **observer-dependent invisibility**, not a claim of retained matter, and does not imply that nonlinear or coupled cells cannot access those modes. The ten shared dark dimensions are consistent with the earlier energy-registration research. No identification with Proof 26's 21-dimensional contrast flag has been made.

![Read dimensions](../studies/paired-face-dynamics/figures/read-dimensions.svg)

## 2.5 Equal static response, unequal dispersion [D]

A direct calculation gives $g_0(0)=g_1(0)=1/8$, but $g'_0(0)=-59/192$ and $g'_1(0)=-21/64$. These derivatives are verified independently from $-B^T(H^+)^2 B$, where $B$ selects the four Origin coordinates and $H^+$ is the Moore–Penrose pseudoinverse. The sign in the derivative is essential. Thus a static measurement can hide differences between the scalar and polar response spectra. This is an exact feature of the model, not a derivation of equal physical metric potentials.

![Near-zero response and spectral chains](../figures/response-and-chains.svg)

The independent suite checks full propagator moments through order 12, exact observer ranks, rational transfer formulas at complex spectral values, and the static projected pseudoinverse. Tests 03–06.

[Contents](../README.md) · Next: [Exchange and charge](04-exchange-and-charge.md)
