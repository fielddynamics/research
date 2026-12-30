# Equal energy, different scalar fields

**A hidden four-channel phase pattern can generate a scalar at the central Field Origin even when every initial energy register, power register and parent amplitude agrees with a scalar-dark launch.** For a single cell, the first scalar coefficient contains the same 24 signed integer permutations that specify the [first spatial orbit](CHANGE_TEST.md).

## The six-line preparation

Pair corresponding bits of the lower and upper trigrams, bottom first, into digits $(c,u,k)$. Put $f=c\oplus u\oplus k$ and $i=16f+4c+u$. The [Yang Hui pattern](LINE_GATE.md) is $\chi_i=\operatorname{sgn}(c,u,k,f)$ on the 24 distinct-digit words, zero otherwise. Set all coordinates to zero except chamber B of the central cell,

$$
z_{B,i}=\tfrac12\chi_i a_c,\qquad |a_c|=1.
$$

The phases are inputs. Each channel's six nonzero words share one phase. No line permutation, prescribed drive or extra interaction is used during evolution.

On the occupied support in B the isolated matrix has diagonal 1 and one hopping of $-2$ per row, linking opposite signs with the same $c$. The restricted linear action therefore multiplies these entries by 3. Every occupied tile belongs to exactly one occupied pair of radius $1/2$. Other cells start empty. With the [symmetric energy assignment](REGISTRATION.md), including half the pair energy at each endpoint, all 24 occupied tiles have the same initial records,

$$
q_*=\tfrac14,\qquad
\epsilon_*=\tfrac34+2g(\log 2-5/8).
$$

All other tiles and origins have zero records. Initial bond power currents vanish. Each parent $(f,c)$ contains either no occupied tiles or two of opposite sign. Thus the per-chamber B registers are

| Groups | Groups with power | Power per occupied group | Energy per occupied group | Magnitude of normalized amplitude |
|---:|---:|---:|---:|---:|
| 64 | 24 | 1/4 | $\epsilon_*$ | 1/2 |
| 16 | 12 | 1/2 | $2\epsilon_*$ | 0 |
| 4 | 4 | 3/2 | $6\epsilon_*$ | 0 |
| 1 | 1 | 6 | $24\epsilon_*$ | 0 |

Power 6 and total energy $18+48g(\log 2-5/8)$ remain constant. The table describes the initial state. Subsequent energy redistribution can differ.

## The scalar test

For one isolated cell with zero depth penalty and contact strength $g\ge0$, write $o(t)$ for the complex scalar at index 128. Define the alternant

$$
D(a)=\det[a_i^j]_{i=0,1,2,3;\ j=-2,0,1,2}.
$$

The exact one-sided expansion at $t=0$ is

$$
o(t)=-\frac{i\,g(2+g)}{51840}\,D(a)\,t^{10}+O(t^{11}).
$$

The exponents sum to one, so a global phase rotates the scalar by that same phase. Each term uses a permutation of $(-2,0,1,2)$. In particular if $a_i=\exp(-ik\cdot S_i)$ for the tetrahedral vectors $S_i$, this determinant is exactly the spatial Fourier sum of the 24 alternating signs at depth five in [Study 14](RANGE.md), with the matrix transposed. This is an algebraic identification of the two functions. The physical settings differ.

Multiplying each row by $a_i^2$ and factoring the resulting alternating polynomial gives

$$
D(a)=\prod_{i<j}(a_j-a_i)\frac{\overline{\sum_i a_i}}{\prod_i a_i}.
$$

For positive $g$ this gives an exact classification of when an isolated cell ever develops a nonzero scalar.

* **All four phases distinct and sum nonzero.** The leading coefficient is nonzero.
* **Two phases coincide.** Their transposition fixes the location and reverses the field. Equivariance under relabeling and global phase forces $o(t)=0$ at all times.
* **The sum vanishes with distinct phases.** Unit phases then form two antipodal pairs. For example, the monic polynomial with these four roots has vanishing cubic and linear coefficients by conjugation, so it is even. Exchanging both pairs is an even permutation that reverses the field. Again $o(t)=0$ at all times.

These two symmetry obstructions also hold for a central launch in any symmetric diamond ball. When $g=0$, each single-channel contribution has two identical unused channel values and is forbidden separately. Superposition forbids the scalar for any phases.

## Exact coefficient audit

The script **energy_register.py** works over rational Laurent polynomials in the four phases and an ordinary real variable $g$. Conjugation sends each phase to its inverse. Write $z_m$ for the coefficient of $t^m$. For each contact $p$ expand $r^2=\sum_{i\in p}|z_i|^2/2$ and $d=r/(1-r)$. The B contacts start at $r_0=1/2$. Initially empty A contacts have $r=t+O(t^2)$ since both leading amplitudes have unit magnitude. The recurrence uses the positive square root for positive time. Factoring out $t$ at an A contact leaves an analytic square root near one. Equivalently substitute $z_A=t y_A$ in the integral equation and expand on the right of zero.

Matching $r^2$ determines each next coefficient by division by twice the leading radius coefficient. Matching $d=r+rd$ gives the contact series. The complex field then obeys

$$
z_{m+1}=\frac{-i}{m+1}
\left(Hz_m+g\sum_{j=0}^m d_j z_{m-j}\right).
$$

The contact multipliers act on their two endpoints and vanish elsewhere. No contact endpoint directly touches the scalar origin. Hence nonlinear force coefficients after degree seven cannot reach it through degree ten. The script checks that coefficients zero through nine vanish identically and that the tenth contains exactly the predicted signed terms at powers one and two in $g$.

## Live checks

For $a=(1,i,-1,(3-4i)/5)$ and $g=1$, the leading term is $t^{10}/2250$. At time 1 the scalar magnitudes are $2.6348214\times10^{-5}$ in one cell and $3.1031633\times10^{-5}$ in 17 cells. Swapping two phases reverses the complex scalar. Repeating a phase, using a regular square, or turning off the contact leaves the central scalar below $10^{-13}$ in both geometries. The exact Taylor coefficient above concerns the isolated cell only.

Run **OPENBLAS_NUM_THREADS=1 python -B energy_register.py** for the symbolic identity, energy and current checks, live JavaScript controls and independent SciPy integration.

The experiment rules out a unique scalar history determined solely by those initial registered energies and powers. The emerging amplitude is phase sensitive. A time-independent universal gravitational source would require additional evidence.
