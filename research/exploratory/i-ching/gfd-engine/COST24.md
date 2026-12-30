# Study 24 · Can child relaxation produce one radial vacancy cost?

The answer depends on what is held fixed. **With fixed parent reads alone there is no minimum.** With two specified power budgets the minimum exists and has a direction-dependent cubic coefficient. Even tuning the budget to cancel the quadratic term leaves a 19.16% larger cubic coefficient along a coordinate axis than along the body diagonal.

## What the cell holds fixed

Use the isolated resolved Hamiltonian and contact list from [the engine](hold20.py). Each chamber has 16 quartets, the 64 addresses from the paired trigrams. The reflected Pascal shell of 24 distinct-letter addresses in each chamber supplies 12 contact pairs per chamber. The Origin's four components are pinned to zero. For a real unit vector $z$ and amplitude $a>0$ use the pure central parent read of [Study 23](AQUAL23.md),

$$
x=a(Bz+Dd),\qquad Bz=\operatorname{lift}((0,0,1),z).
$$

Each central child has amplitude $(Sz)_f/\sqrt{32}$ in $Bz$, with $S$ the four tetrahedral sign rows. The other children start at zero. The columns of $D$ put $S/2$ on each quartet independently, with zero Origin. Thus $B^TB=I$, $D^TD=I$, $B^TD=0$. All 96 zero-sum contrasts $d$ are free to change while every quartet sum stays fixed. The unrelaxed drive has zero overlap with the contact pairs. Any contact cost in this experiment arises from the detail response.

Write $r_e(x)^2=(|x_i|^2+|x_j|^2)/2$ on pair $e=(i,j)$. The engine energy is

$$
E(x)=x^\dagger Hx+4\sum_e[-\log(1-r_e)-r_e-r_e^2/2],\qquad r_e<1.
$$

## A direction of unbounded descent

In **both** chambers put $+1$ at zero-based indices $1,20,43,62$, $-1$ at $3,22,41,60$ and zero elsewhere. This vector $w$ has zero quartet sums, zero Origin and zero entries on every contact. Integer arithmetic gives $w^THw=-48$ and $w^Tw=16$. For any feasible $x$, adding $tw$ leaves all capacities unchanged while changing energy by $2t\operatorname{Re}(w^THx)-48t^2$. The free-power infimum is therefore $-\infty$. The dynamical system conserves total power, so this argument cannot establish runaway motion.

## Weak-drive calculation

Set $A=D^THD$, $R=D^THB$. The detail block is invertible and has 19 negative eigenvalues. Its lowest eigenvalue is approximately $-7.96110$. Define

$$
Y_\lambda=B-D(A+\lambda I)^{-1}R.
$$

At $\lambda=0$ we continue a stationary saddle. For the controls, fix $\|d\|=\delta$ so total power is $a^2(1+\delta^2)$. Choose the multiplier $\lambda$ giving $\|Y_\lambda z-Bz\|=\delta$. The two tested controls have $A+\lambda I>0$. The augmented energy in the detail coordinates is strictly convex because the excess contact penalty is convex and nondecreasing in each radius. Thus a stationary solution with that shifted positivity and the correct norm is the unique global minimum on the power sphere, including complex variations. The shift is a constraint multiplier, never a modification to the measured energy.

The normalized stationary extension is $Y_\lambda z+O(a)$ by invertibility of the linearized stationarity equations. On the sphere, the first correction is tangent and the quadratic form has zero derivative along that tangent. The leading terms are consequently

$$
E_{\mathrm{stat}}=a^2 q + a^3 C(z)+O(a^4),\qquad
q=z^T Y_\lambda^THY_\lambda z,\quad
C(z)=\frac43\sum_e r_e(Y_\lambda z)^3.
$$

| Choice | $q$ | $C(100)$ | $C(110)$ | $C(111)$ |
|---|---:|---:|---:|---:|
| Stationary saddle | $-556/235$ | 0.426938 | 0.381674 | 0.369069 |
| $\delta=1/4$ | −0.293200 | 0.000361404 | 0.000316441 | 0.000307854 |
| $\delta=0.1935490963$ tuned | 0 | 0.000161667 | 0.000140267 | 0.000135677 |

Directions are normalized. The first budget is an illustrative control. The second explicitly solves $q=0$. Neither budget follows from the parent read. A common radial AQUAL cost has leading term $a^3/3$ up to units. No common scale can erase these angular differences. This limits the static reduction tested here. Other drive maps, temporal averaging and spatial coarse graining require separate tests.

## Audit

Run `OPENBLAS_NUM_THREADS=1 python -B cost24.py`. The [audit](cost24.py) certifies invertibility by exact determinant and verifies the integer stationary extension $Z=235\sqrt{32}\,Y_0$ against its parent constraints and projected equations. Integer square-root bounds on all contact radii separate the three saddle coefficients. For each row and direction the engine's finite-amplitude force is independently solved at $a=0.04,0.02,0.01$ and the total energy read through `budgets`. The last two estimates of $(E/a^2-q)/a$ are extrapolated linearly and checked against $C(z)$ within 0.1%. The fixed-power rows are numerical calculations.
