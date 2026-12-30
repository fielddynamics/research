# Can the coupling polynomial normalize gravity?

**The 64 addresses give the proposed counts exactly. The signed source distinguishes two operators with those counts.** The physical character of the read, its transmission and the absolute scales are still free.

## Two realizations on the actual tiles

Label a tile by two bottom-first trigrams $(a,b)$ and use the [engine address map](UNIFICATION.md). The order-three permutation $R(a,b)=(b,a\oplus b)$ acts on each paired digit by fixing zero and cycling 1, 3 and 2. It preserves XOR and therefore acts the same way on each physical digit of (face, channel, subchannel). There are 22 orbits, one singleton and 21 triples. Write $T=(I+R+R^2)/3$.

1. Use [registration](REGISTRATION.md) at 1, 4, 16 and 64 groups. Every prefix projection commutes with $T$. In the invariant space its ranks are 1, 2, 6 and 22 by the orbit count. Removing the constant mode leaves successive detail ranks 1, 4, 16. Giving the middle grade weight $s$ produces trace $1+4s+16$.
2. Use the [I Ching orientation character](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/ORIENTATION_CHARACTER_AND_SEED_DUAL.md). Remove instead the common even vector with value 3 at $(0,0)$, value 1 on the other dependent pairs and 0 elsewhere. Its squared norm is 30 and the symplectic Walsh read fixes it. A pair is dependent if $a=0$, $b=0$ or $a=b$. For a nonzero mark $u$, let $S_u$ swap the two trigrams exactly on independent pairs with $u$ outside $\{a,b,a\oplus b\}$. The mark lies outside four of the seven binary planes. Swapping their two orientation orbits gives four negative directions. On these 21 contrasts, $P_u=(I+S_u)/2$ has rank 17. The trace of $P_u+s(I-P_u)$ is $17+4s$.

Both traces give 21, 17 and 13 at weights 1, 0 and −1. A trace of 13 for the involution is a signed sum of eigenvalues. Its rank is 21.

## A native countercheck using the 24 words

The Yang Hui pattern $\chi$ lies in both 21-dimensional spaces. All four-child sums vanish and $R$ preserves the sign. Hence the first involution leaves it unchanged. For the second, exchange reverses its sign. Its 24 addresses consist of six ordered bases in each of the planes with binary normals 001, 010, 100 and 111. Heaven, mark 111, lies outside all four. Every other nonzero mark lies outside two. Directly,

| Mark | $\chi^T S_u\chi/24$ | $\chi^T P_u\chi/24$ | Trace of $S_u$ on the signed shell orbits | Trace of $P_u$ there |
|---|---:|---:|---:|---:|
| Heaven | −1 | 0 | 0 | 4 |
| Other six | 0 | 1/2 | 4 | 6 |

Thus the two constructions predict **opposite signs** for the very same source at Heaven. The state with the recovered signs does not sample the 21 channels isotropically. The table tests the two reads as operators. It does not assume that either read is a time evolution.

There is also a native weak-response test. At a real signed pump $z=m\chi$ on one chamber, every active contact has radius $m$. A purely imaginary perturbation $iw$ with real $w$ changes no radius to first order. The [contact](RECTIFY.md) derivative is then exactly

$$DN_z[iw]=i g\frac{m}{1-m}\,\Pi_{24}w,$$

where $\Pi_{24}$ selects the distinct-digit addresses. The shell support consists of eight threefold orbits orthogonal to the common even vector. On the orientation contrast space this instantaneous derivative, for $g>0$ and $0<m<1$, has rank **8** and zero determinant. Its mean squared gain on isotropic real perturbations is $(8/21)[gm/(1-m)]^2$. This compares one quadrature of the local contact with a collective read. An extended observation with propagation could sample additional directions.

## Direct weak coupling and absolute units

For the 264-coordinate periodic matrix at zero momentum, add an infinitesimal diagonal shift $\delta V$ and compute the lowest eigenvalue slope $u_0^T V u_0$. This is a diagnostic perturbation. No extra term is introduced into free evolution. A scalar-origin projector acts on indices 128 and 260. A second projector selects all four 24-tile contact supports.

| Unit port coupling | Scalar-origin slope | Contact-support slope |
|---|---:|---:|
| Resolved | 0.039064903 | 0.439307815 |
| Uniform | 0.040858331 | 0.426228942 |

The latter is exactly the sum of the four signed-pump probe weights. These symmetry-preserving perturbations produce nonzero responses at first order. Symmetry alone cannot require 21 factors of suppression.

The [collective closure proposal](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/G_CLOSURE_DERIVATION.md) assumes a transmission $t$ with $|t|^2=\alpha$. A full volume read on 21 channels has intensity $|\det(tI)|^2=\alpha^{21}$. One transmitted unit vector instead has intensity $\alpha$. Obtaining $Gm_e^2/(\hbar c)=(17/13)\alpha^{21}$ further needs a physical source that reads the volume and normalized stiffnesses with the chosen ratio. The lattice alone specifies neither. Scaling every microscopic energy by a common factor rescales the dispersion curvature while preserving all addresses and the three traces. A physical length scale, energy scale, universal matter coupling and sign of the force remain necessary.

Run `OPENBLAS_NUM_THREADS=1 python -B norm_audit.py` for the integer matrix identities, comparison with the live JS word map, grade read and two independent centered finite-difference checks per interface.
