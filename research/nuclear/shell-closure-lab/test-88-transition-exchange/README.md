# Test 88 · Four orientations and the exchange operator

**Hypothesis.** Replace the scalar overlap by a quadratic form on the transition density. Test whether the 64-address rotation gives nonzero exchange equally for all three p orbitals. This pair kernel is an additional hypothesis. The [native scalar interaction](../../../electron-configurations/resonant-face-pairs/NATIVE_HELIUM_EXCHANGE.md) has zero s–p exchange.

## Exact result

Index addresses by triples of four symbols. Apply a common even permutation of the symbols to all three digits. For a pole $a$ let $C_a$ be either three-cycle fixing it. Let $P_0$ denote the constant projector and define the contrast read

$$K_a=(I+C_a+C_a^2)/3-P_0.$$

Each projector has rank 21. Let $P_A$ and $P_V$ average the actions of the tetrahedral rotation group $A_4$ and its Klein four subgroup. Each of the eight three-cycles appears once in the four pole sums. Thus

$$\overline K=\tfrac14\sum_a K_a=(P_A-P_0)+(I-P_V)/3.$$

The two terms have orthogonal ranges by subgroup inclusion. The identity fixes 64 addresses, a three-cycle fixes one, and a double transposition fixes none. The traces of $P_A$ and $P_V$ are $(64+8)/12=6$ and $64/4=16$. The spectrum of the average is therefore **1 on 5 modes, 1/3 on 48 modes and 0 on 11 modes**. Its trace remains 21 and its rank is 53. The integer certificate in [exchange.py](exchange.py) checks the full matrix identity and polynomial. Averaging operators differs from selecting one pole or averaging amplitudes.

For the constant orbital $s=1/8$ at every address and the orthonormal columns $p$ of the three nonconstant Hadamard signs repeated over 16 suffixes and divided by 8, define $\rho_{mi}=s_m p_{mi}$. Then $s^TK_a p=0$, while $64\rho^TK_a\rho=S_a^TS_a/3$ for sign row $S_a$. Normalization divides by each transition density's squared norm. A fixed pole gives a rank-one axis. The four-pole average is $I_3/3$, since $S^TS=4I_3$. This identity concerns the root triplet. It does not specify radial dynamics, charge or units.

## Conditional energy test

The four tetrahedral directions $S_a/\sqrt3$ reproduce the angular contraction for s–p Coulomb exchange **after** monopole and dipole selection in the continuum. They alias $p_x p_y$ as $p_z$, so higher angular products need extra resolution. The 64-address calculation above uses three symbolic digits. A distinct quadrature trial takes four angular and 16 radial nodes. A direct product of radial Gauss–Laguerre grids overshoots the exchange integral by 5.63%. Splitting at equal radii, integrating out the scale and using 16 Gauss–Legendre ratio nodes resolves this specific integral to floating-point precision.

In atomic units take normalized radial functions $R_s=2a^{3/2}e^{-ar}$ and $R_p=2b^{5/2}re^{-br}/\sqrt3$. Integrating the s density gives potential $1/r-(a+1/r)e^{-2ar}$. Integrating against the p density gives $J$ below. The dipole integral uses the smaller/larger radius ratio $t$, with dimensionless factor $2(6!)\int_0^1t^4/(1+t)^7dt=21/4$.

$$J=b/2-a[b/(a+b)]^5-(b/2)[b/(a+b)]^4,\qquad K=\frac{28a^3b^5}{3(a+b)^7}.$$

$$E_\pm=(a^2+b^2)/2-Z(a+b/2)+J\pm K.$$

Minimize in positive exponents from three starts. Use the difference of singlet and triplet minima. At fixed orbitals the gap is $2K$. No spectroscopic values enter the optimization. Ordinary Coulomb coupling, spin symmetry, radial trial functions and the Hartree conversion are inputs.

| Singlet–triplet centroid gap, eV | Frozen | Common relaxed orbitals | Separate relaxation | NIST |
|---|---:|---:|---:|---:|
| He I | 1.858055 | 0.222227 | 0.225888 | 0.253918 |
| O VII | 7.432221 | 5.311434 | 5.318213 | 5.283829 |

**Finding.** The angular identity is exact. The relaxed helium error is −11.04% and the two-electron oxygen error is +0.65%. Absolute exchange strength remains external. The earlier [correlated Coulomb calculation](../../../electron-configurations/resonant-face-pairs/TWO_ELECTRON_RADIATION.md) is the stronger physics benchmark. The triplet centroid uses weights 1, 3, 5 for J = 0, 1, 2 and the same [NIST level inputs](../../../electron-configurations/resonant-face-pairs/verify_helium_radiation.py).

Run **python3 -B exchange.py** with NumPy and SciPy. [Output](checks.txt).
