# Propagation on a stationary signed background

**A native stationary wave changes the spreading rate of the lowest probe band. The tensor stays isotropic to second order in wave number.** The tested waves also support growing perturbations. The calculation describes local linear propagation on a prepared periodic field. A gravitational metric would require a common physical interpretation across probes and a source that produces the field.

## Constructing the wave

Use unit contact strength and the four resolved ports at unit coupling. Repeat the [signed Yang Hui register](RECTIFY.md) on the periodic cells. In the order A₀, B₀, A₁, B₁, take chamber coefficients $(a,b,-b,-a)$ multiplying the same 24 alternating signs. The four Field Origin components on each site vanish. Write $z$ for this real 264-vector. For $0<a<1$ and $f(r)=r/(1-r)$, the exact solution $z(t)=e^{-i\mu t}z$ satisfies

$$
\mu=\frac73-2b/a+f(a)=3-2a/b+f(b).
$$

For $t_*=b/a$, subtract the first expression from the second. The result increases strictly from a negative value at $t_*=1/2$ to $2/3$ at 1. There is exactly one root on this interval. Power per periodic pair is $Q=48(a^2+b^2)$. At $a=0$ use the limiting frequency as an arbitrary rotating frame for vacuum. The carrier is a particular preparation. No relaxation toward it has been assumed.

## Full tangent tensor

Let $H(k)$ be the [resolved Bloch matrix](MASS.md). In the rotating frame use the perturbation and the conjugate of its opposite wave vector. On each occupied contact with radius $r$ the two background entries are opposite. The derivative of the radial factor gives the pairing block

$$
B_p=\frac{r}{4(1-r)^2}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$

With zero pairing elsewhere, $F=\operatorname{diag}f(|z|)$ and $A(k)=H(k)+F-\mu I+B$, the linearized generator is

$$
M(k)=\begin{pmatrix}A(k)&B\\-B&-A(k)\end{pmatrix}.
$$

Here $\overline{H(-k)}=H(k)$. At zero wave vector the lowest eigenvector $v$ of $H(0)+F$ is invariant, so $Bv=0$. Write $E$ for its eigenvalue and $u=(v,0)$. Then $u$ is both a right and left normalized eigenvector of $M(0)$ at $\omega=E-\mu$. The script checks that this eigenvalue is simple for every sample.

Expand the corresponding laboratory frequency as $E+k^T D k+O(|k|^4)$. Reality and simplicity at the origin keep this branch real nearby by the Bogoliubov symmetry $M^\dagger J=JM$ with $J=\operatorname{diag}(I,-I)$. Complex conjugation then gives evenness in $k$. Tetrahedral invariance forces $D$ to be scalar. To measure it, differentiate along a unit ray $n$ and set $R=(M(0)-\omega I+uu^T)^{-1}$. The zero first derivative gives

$$
n^TDn=\tfrac12 u^T M''u-u^T M'R M'u.
$$

The inverse includes all paired channels. The script constructs the derivatives from the tetrahedral bond phases and checks all nine tensor entries.

| $a$ | $b$ | $Q$ | $\mu$ | Lab frequency $E$ | $D_{xx}$ | Max growth at zero wave vector |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0.639079 | −9.652515 | 0.10012429 | 0 |
| 0.10 | 0.085092 | 0.82755 | 0.742606 | −9.607576 | 0.10027148 | 0.015980 |
| 0.25 | 0.214920 | 5.21715 | 0.947307 | −9.520226 | 0.10054426 | 0.124209 |
| 0.40 | 0.349802 | 13.55336 | 1.250988 | −9.394162 | 0.10092078 | 0.252997 |

At $a=0.25$, the curvature rises by about 0.42% and the laboratory frequency rises by 0.13229. For a narrow wave packet near the band minimum, the velocity to leading order is $2Dk$. A uniform change of its coefficient supplies no spatial gradient. The growth column is the largest imaginary frequency of **any** linearized mode at zero wave vector. The exact background persists in exact symmetry, but generic perturbations can grow even though the measured band is real.

## Audit

Run **OPENBLAS_NUM_THREADS=1 python -B metric_test.py**. Independent finite-wave-number estimates use $(A-B)(A+B)$, whose eigenvalues are squared frequencies, along $(1,0,0)$ and normalized $(1,2,3)$ at wave numbers 0.01 and 0.02. Extrapolation agrees with the tensor within $10^{-8}$. At time 0.625 the script compares the nonlinear JavaScript solver against the stationary solution and against the matrix exponential of the linearized equations. A channel-dependent perturbation in B₀ tests the pairing terms. Differencing perturbations of opposite signs and size $10^{-5}$ gives tangent errors below $10^{-8}$.
