# Does a 21-channel volume propagate?

**Yes, for a specific measurement.** The resolved lattice transfers a full 21-dimensional volume between chambers. Its intensity scales as the 21st power of the weak interface intensity. The same evolution transfers the signed Yang Hui field at first order in that intensity. Choosing the physical measurement remains essential.

## Free transmission across the periodic pair

Use the [orientation contrasts](NORM_AUDIT.md). The map $(a,b)\mapsto(b,a\oplus b)$ has 21 three-element orbits of nonzero trigram pairs. Take their indicator vectors and subtract one copy of the zero-address vector from each orbit of dependent pairs. These 21 columns form a matrix $D$ orthogonal to the common even vector. Orthonormalize to get $Q$. The unit signed field $\chi/\sqrt{24}$ lies in this space. Its coordinates are $s=Q^T\chi/\sqrt{24}$.

At zero crystal momentum use all four ports, zero depth penalty and zero contact strength. This is also the infinitesimal limit about vacuum for any finite contact strength. Vary the interface amplitude $\kappa$ while keeping the internal dynamics fixed. At model time 1 the free transfer from chamber B on site 0 to A on site 1, read in the same contrasts, is

$$K(\kappa)=Q^T[e^{-iH(\kappa)}]_{A_1,B_0}Q.$$

Measure the fraction received from one signed launch, the mean received from isotropic unit launches, and the squared volume spanned by all 21 outputs. The last measurement combines 21 separately evolved inputs. All three quantities are independent of the orthonormal basis chosen within each contrast space, with the signed input transformed accordingly.

| $\kappa$ | Signed $\|Ks\|^2$ | Mean $\|K\|_F^2/21$ | Volume $|\det K|^2$ |
|---:|---:|---:|---:|
| 1 | 0.0805074 | 0.0271893 | $4.44079\times10^{-64}$ |
| 1/4 | 0.00525092 | 0.00185678 | $4.04429\times10^{-89}$ |
| 1/8 | 0.00131553 | 0.000466283 | $9.45916\times10^{-102}$ |
| 1/16 | 0.000329058 | 0.000116702 | $2.16601\times10^{-114}$ |

## The weak-coupling exponent

Changing the sign of all amplitudes on site 1 conjugates $H(\kappa)$ to $H(-\kappa)$. Thus $K$ is odd and analytic. Write $K=\kappa L+O(\kappa^3)$. Both $K(1)$ and $L$ have full rank for the resolved interface. With $a=\kappa^2$ this gives

$$
\begin{aligned}
\|Ks\|^2 &=0.08425388\,a+O(a^2),\\
\|K\|_F^2/21 &=0.02988677\,a+O(a^2),\\
|\det K|^2 &\simeq 8.12309\times10^{-64}\,a^{21}(1+O(a)).
\end{aligned}
$$

Coefficients are rounded. The singular values of $L$ range from 0.00004098 to 0.44892. Their product is small because the transfer differs sharply among directions. For uniform ports the signed input stays on site 0 by the [closed four-column dynamics](RECTIFY.md), so the determinant is identically zero. This contrasts with the full-rank result for the resolved interface.

**Rank certificate.** Work in the integer frame $D$. Compute the Taylor series of the propagator through degree 84 in time using $36H$, with common denominator $36^{84}84!$. For $L$ retain paths with exactly one intersite hop. Each internal block and hop matrix has norm at most 17 by the row-sum bound, and $\|D\|^2=10$. For either calculation the spectral norm of the omitted terms is at most

$$10\sum_{n\ge85}n\,17^n/n!\ \le\ 20\cdot85\cdot17^{85}/85!\ <10^{-16}.$$

For each truncated block $P$ the code finds a rational approximate inverse $B$ with denominator $10^8$. Exact integer arithmetic verifies that the sums of absolute real and imaginary entries of $B$ and $PB-I$ are respectively below $10^8$ and $1/10$. The tail therefore leaves the full residual below one in operator norm. Both exact matrices are invertible. The script also compares all 21 columns at unit coupling with the JavaScript stepper.

## Why one resonant mode matters

Separately project the [conditional resolvent](GRAVITY_POLE.md) back onto the input contrasts. With $J$ embedding $Q$ into B on site 0, $u$ the simple lowest periodic mode at unit coupling, and $\delta>0$ the drive detuning,

$$
J^\dagger(H-E_0I+\delta I)^{-1}J
=R(\delta)+ww^\dagger/\delta,\qquad w=J^\dagger u .
$$

The squared weight $\|w\|^2=0.20942604$ lies strictly between zero and one. Thus the regular part $R(0)$ is positive definite. By the determinant lemma the determinant has a **single** pole with residue $\det R(0)\,w^\dagger R(0)^{-1}w\simeq4.939\times10^{-21}$ in these units. Only one direction diverges. The signed input is orthogonal to $w$ and has finite response. This resonant diagnostic requires an imposed frequency.

The [collective settlement proposal](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/proofs/collective-tetrad-settlement/PROOF.md) uses a common vacancy and a three-component directional response. Its premises do not prescribe this volume measurement. Nor does the [local phase-rate bound](LATTICE_SCALE.md) supply a nonlocal source. Identifying $\kappa^2$ with the fine-structure constant, obtaining the coefficient $17/13$, and calibrating a universal force all need separate physical input. No value of Newton's constant follows from this experiment.

Run **OPENBLAS_NUM_THREADS=1 python -B collective_read.py**.
