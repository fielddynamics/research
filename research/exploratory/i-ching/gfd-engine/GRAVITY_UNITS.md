# Does the 21-channel transfer fix the absolute coupling?

The [collective optical proposal](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/G_CLOSURE_DERIVATION.md) assumes 21 equal elementary transmissions. The resolved periodic engine spreads the transmitted power very unevenly. **Even if we set the mean transmission to the fine-structure constant by hand, the 21-dimensional volume depends strongly on read time and on which common direction is removed.**

## A test independent of the overall gain

Use the [linear transfer](COLLECTIVE_READ.md) at zero crystal momentum, from B on site 0 to A on site 1. This is the infinitesimal response about vacuum. In the 22-dimensional register fixed by the I Ching permutation $(a,b)\mapsto(b,a\oplus b)$, test the two [contrast spaces](NORM_AUDIT.md) of dimension 21. The orientation choice removes the Walsh-fixed common direction. The grade choice removes the constant vector. Both retain the signed Yang Hui pattern. For an orthonormal basis $Q$ of either space, set

$$
K=Q^T[e^{-itH(\kappa)}]_{A_1,B_0}Q,\qquad
m=\operatorname{Tr}(K^\dagger K)/21,\qquad
R=\frac{|\det K|^2}{m^{21}}.
$$

For nonzero mean $m$, the arithmetic–geometric mean inequality gives $0\le R\le1$. Equality at one requires every squared singular value of $K$ to equal $m$. An overall rescaling cancels. At unit hopping and time 1 both spaces receive signed power 0.0805074 for a normalized input. Their squared determinants differ by a factor of 5.37.

## Exact short-time obstruction

At fixed $\kappa=1$ the transfer turns on at four different orders. The coefficients of $K(t)/t$ have a particularly simple rank audit. Choose an integer frame $D$ for the same subspace. Use the formal variable $x=-it/36$ and blocks

$$
A_j=D^T[(36H)^{j+1}]_{A_1,B_0}D/(j+1)!.
$$

Let $r_n$ be the rank of the lower triangular block matrix with block $A_{i-j}$ for $0\le j\le i<n$. This computes multiplication by $\sum_j A_jx^j$ modulo $x^n$. Invertible changes of frame preserve the rank. Integer elimination with common denominator $7!$ gives identical ranks for the two choices.

| Truncation $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Rank | 0 | 6 | 12 | 26 | 40 | 58 | 76 | 97 |
| Rank increase | | 6 | 6 | 14 | 14 | 18 | 18 | 21 |

In the Smith form over formal power series, a factor $x^{p-1}$ contributes $\max(0,n-p+1)$ to $r_n$. Its order in the original transfer is $p$, since the calculation removed one power. The rank increases thus count the factors of order at most $n$. Orders $1,3,5,7$ have multiplicities $6,8,4,3$. Their sum with multiplicities is 71. Consequently the squared determinant starts at $t^{142}$, the mean starts at $t^2$, and **$R$ starts at $t^{100}$**. The signed input power separately starts at $t^6$. These are short-time orders at fixed hopping. The earlier 21st power concerns varying hopping at fixed time.

## Calibrating the elementary mean

For each row and each space independently choose hopping $\kappa$ so that $m=\alpha$, using $1/137.035999177$ as an external numerical reference. The reference is a diagnostic input. No value of $G$ enters.

| Time | Orientation hopping | Orientation $R$ | Grade hopping | Grade $R$ |
|---:|---:|---:|---:|---:|
| 0.75 | 0.603619 | $3.421\times10^{-40}$ | 0.561671 | $1.845\times10^{-41}$ |
| 1 | 0.500067 | $1.194\times10^{-31}$ | 0.470813 | $5.602\times10^{-32}$ |
| 1.25 | 0.422996 | $6.452\times10^{-28}$ | 0.415879 | $2.320\times10^{-28}$ |

If the proposal's electrical reference is identified with this mean, its gravitational read with this squared determinant, and its locked stiffness ratio with $17/13$, the conditional dimensionless prediction becomes $(17/13)R\alpha^{21}$. The equal-transmission formula would require $R=1$. Neither this identification nor the stiffness ratio follows from the transfer experiment. Other source mechanisms remain possible. The [static response](MASSLESS.md) also requires a source that couples to an appropriate pole. Finite-time transmission supplies no such mechanism on its own.

Run **OPENBLAS_NUM_THREADS=1 python -B gravity_units.py**. The audit compares the eigensum and singular values with a direct matrix exponential and determinant, verifies all seven ranks in each space, and checks a synthetic equal-gain control.
