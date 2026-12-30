# Can twelve local vacancies act as one?

**There is a family of tetrahedrally symmetric encodings with exactly equal contact radii in all directions. The native one-cell evolution splits those radii at second order in time.** This distinguishes an available geometry from a dynamically maintained constraint.

Use the [collective settlement proposal](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/proofs/collective-tetrad-settlement/PROOF.md). For a three-vector $x$, put $R=|x|$, $T_{i,:}=S_i/2$ using the engine tetrahedron, $z=Tx$ and $U_{(f,c,u),i}=\delta_{fi}/4$. Both $T$ and $U$ preserve Euclidean norm. The proposal uses a joint cost $W(b)=-b-\log(1-b)$ and work $-x\cdot p$. Minimizing $W(|p|)-x\cdot p$ gives $p=x/(1+R)$, hence the proposed flux $x-p=\mu(R)x$ with $\mu(s)=s/(1+s)$. The identification with a gravitational field, the work pairing and the absolute scales are inputs to that argument.

## The coarse face read leaves escape directions

On one chamber, $U^T$ reads the four normalized face sums. All 12 contact pairs lie on the 24 Yang Hui addresses, six per face. Put $2z_f/5$ on each of the other ten tiles per face and zero elsewhere. This has read $z$ with zero contact cost. Since the excess $F(r)=W(r)-r^2/2$ is nonnegative, **the minimum native excess cost at any fixed face read is zero** if power and hidden coordinates are unconstrained.

Adding the full zero-depth Hamiltonian still does not define an unconstrained static minimum. In local B indices the hidden vector $v=e_5-e_{10}+e_{53}-e_{58}$ lies off all contacts and has $U^Tv=0$ and $v^TH_{BB}v=-4$. An arbitrarily large multiple lowers the energy without bound. This is an unconstrained variational test. The simulated trajectories conserve power and cannot use that unlimited variation.

## Uniform face drive gives an angular test

To favor the settlement hypothesis, replace the native hopping quadratic by the positive identity and retain the exact unit-strength excess. Drive all tiles by $d=8Uz$. This scale matches the proposed contact radius on a cubic axis. For real tile responses $y$ minimize

$$
\tfrac12\|y\|^2-d^Ty+2\sum_p F(\|y_p\|/\sqrt2).
$$

The Hessian is positive definite. Off contacts $y=d$, while on a pair of faces $i,j$ one obtains $y_p=d_p/(1+r_{ij})$, $r_{ij}=\sqrt{2(z_i^2+z_j^2)}$. These are drive radii. The settled radii are $\mu(r_{ij})<1$.

Each unordered face pair occurs twice. Reading only the 24 active records and normalizing by their count gives

$$
J_{24}=T^T\left[z_i\,\tfrac13\sum_{j\ne i}\mu(r_{ij})\right]_{i=0}^3,
\qquad J_{64}=x-T^TU^Ty/8=\tfrac38 J_{24}.
$$

At $R=1/2$ the active flux already distinguishes directions.

| Direction | Radial fraction $x^TJ_{24}/R^2$ | Transverse magnitude |
|---|---:|---:|
| 100 | 0.33333333 | 0 |
| 111 | 0.36423567 | 0 |
| 123 | 0.35730134 | 0.00839387 |

The axis has all $r_{ij}=R$. On the body diagonal the radial fraction is $[5\mu(\sqrt{5/3}R)+\mu(R/\sqrt3)]/6$. A global rescaling cannot remove the discrepancy. This is a conditional equilibrium control, separate from free time evolution.

## A complex encoding realizes exactly one radius

Restrict to the occupied 24 tiles, $f,c,u,k$ distinct with $k=f\oplus c\oplus u$. Define

$$
A=(z_c-z_u)/\sqrt2,\qquad B=z_c+z_u,
\qquad C=(z_f-z_k)/\sqrt2.
$$

These are orthonormal coordinates on the zero-sum face space, so $A^2+B^2+C^2=R^2$. Prepare only the B chamber, setting its occupied tiles to

$$
b_{fcu}=A+i B+e^{i\theta}C.
$$

The other endpoint of each contact swaps $f,k$, changing only the sign of $C$. Hence $(|b_{fcu}|^2+|b_{kcu}|^2)/2=R^2$ **for every direction and every $\theta$**. Use $R<1$ for admissible input. This is the complete family of real-linear equivariant lifts on that support with ordinary tetrahedral relabeling, up to global phase and conjugation. Indeed transitivity makes all entries use the same coefficients of $A,B,C$. Equal radius forces the coefficients of $A,B$ to be orthonormal as real vectors in the complex plane and the coefficient of $C$ to have unit modulus. A real-only lift cannot satisfy these conditions.

The contact energy is exactly $48gF(R)$. The native linear energy is $8R^2$, since the restricted pair block has diagonal 1 and hopping $-2$, giving eigenvalues $-1$ on the equal part and 3 on the opposite part. The totals of $A^2,B^2,C^2$ over 12 pairs are each $4R^2$ by tetrahedral symmetry. Thus the energy divided by 48 is $R^2/6+gF(R)$. Even this restricted expression differs from $W(R)$ at unit strength unless the quadratic term is shifted. Adding $2I/3$ to the Hamiltonian would do so, but only shifts the global phase clock at fixed power.

## The native splitting test

Launch the equal-radius state with $x=(R,0,0)$ in an isolated resolved cell at zero depth penalty. For every pair $p$, $(r_p^2)'(0)=0$. Let $h$ be the full linear Hamiltonian and $b$ the complete launch. Then

$$
(r_p^2)''(0)=\|(hb)_p\|^2-\operatorname{Re}[b_p^\dagger(h^2 b)_p].
$$

All initially occupied tiles have the same contact multiplier. It cancels in the expression for the second derivative. Equivalently apply a common rotating frame that removes it at time zero. With $p$ indexed by the ordered channel and subchannel, exact multiplication gives

$$
\frac{(r_{01}^2)''}{R^2}=-42+\sqrt2\sin\theta,
\qquad
\frac{(r_{02}^2)''}{R^2}=-27-\cos\theta+\frac{\sin\theta}{\sqrt2}.
$$

Their difference divided by $R^2$ is at most $-15+\sqrt{3/2}<0$. No choice of phase preserves this equal-radius family for all drive directions. For $R=0.5$, $g=1$, $\theta=0$, the radii are 0.44983158 and 0.46583463 at time 0.1. A more general encoding with additional occupied records or a dynamical redistribution law remains a separate possibility.

Run **OPENBLAS_NUM_THREADS=1 python -B vacancy16.py**. The audit checks the native matrix identities, stationary derivatives, symbolic splitting and live engine at three phases and three contact strengths.
