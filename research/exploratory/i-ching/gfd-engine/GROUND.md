# Which state minimizes the native energy?

For an isolated fine cell at zero depth penalty ($\omega=0$), the unique energy minimum up to global phase is **stationary in ray space**. It has positive amplitudes on both 64-tile chambers and the scalar origin, zero on the three directional origins, and zero signed projection. This holds for the entire contact range $0\le g\le2$ and squared norm $0<Q\le6$, including the engine's standard signed transfer norm. Energy minimization is a separate initial-state test from stationarity of the time-dependent action.

## The shell matters even when its sign cancels

Use the [six-line and Chinese Pascal construction](UNIFICATION.md). Pair the two trigrams into three digits $c,u,k$, then set $f=c\oplus u\oplus k$. The one-hit reflected parity test selects exactly the tiles with $f,c,u$ distinct. Their two possible faces at fixed $c,u$ have opposite orientation $\chi=\varepsilon_{cukf}$. Both have identical amplitude in the minimum. The field occupies every selected address but gives zero overlap with $\chi$ in each chamber. In fact it is orthogonal to each signed face column separately, since swapping $c,u$ reverses its sign at fixed $f$.

## A lower bound on the full complex state space

Write $H$ for the [132-coordinate matrix](reference/gfd64/model.py), $D$ for the diagonal projector onto the 48 selected tiles, and $r_e^2=(|z_i|^2+|z_j|^2)/2$ for each of 24 contact pairs. With $F(r)=-\log(1-r)-r-r^2/2$ the native energy is

$$
E(z)=z^\dagger H z+4g\sum_e F(r_e).
$$

On $0\le x<1$, $F(\sqrt{x})$ is convex with derivative $\sqrt{x}/[2(1-\sqrt{x})]$. Use the tangent at $x=r^2$ for every pair and set $d=gr/(1-r)$. For every feasible state of squared norm $Q$,

$$
E(z)\ge z^\dagger(H+dD)z+96gF(r)-48dr^2
\ge Q\lambda(d)+96gF(r)-48dr^2,
$$

where $\lambda(d)$ is the lowest eigenvalue of $H+dD$. It suffices to find a ground eigenvector with every radius equal to the chosen $r$.

## Why six amplitudes suffice

Tie corresponding entries of the chambers and partition their tiles by the equality patterns
$f=c=u$, $f=c\ne u$, $f=u\ne c$, $c=u\ne f$, and all distinct. Append the scalar origin and leave the directional origins zero. The six indicator columns $P$ have squared lengths $s=(8,24,24,24,48,1)$. Direct multiplication gives $(H+dD)P=PA(d)$ with

$$
A(d)=\begin{pmatrix}
3&-3&0&0&0&-1/2\\
-1&-3&0&0&-8&-1/2\\
0&0&3&-1&-2&0\\
0&0&-1&-3&0&0\\
0&-4&-1&0&-3+d&0\\
-4&-12&0&0&0&0
\end{pmatrix}.
$$

This restriction is symmetric after conjugation by $\operatorname{diag}(\sqrt{s})$. Its ground vector has strictly positive entries by Perron–Frobenius applied to $10I-A(d)$ for $0\le d\le5/8$.

The restriction contains the full ground state throughout this interval. Exact integer elimination in [ground.py](ground.py) verifies that $100H+927I$ is positive definite and $2H+18I$ has one negative eigenvalue and zero nullity. Adding $dD\succeq0$ keeps the second eigenvalue above $-9$. The trial vector $P(46,148,15,3,92,218)^T$ at $d=5/8$ gives the upper bound $-72161408/(8\cdot1002036)<-9$ on the restricted lowest eigenvalue. Decreasing $d$ preserves this inequality. Thus the full minimum eigenvalue is simple and lies strictly between $-9.27$ and $-9$.

## Finding the shift without a phase target

The minimum of affine Rayleigh quotients makes $\lambda(d)$ concave. Simplicity gives $\lambda'(d)=48r(d)^2/Q$ by eigenvalue differentiation, where $r(d)$ is the common shell amplitude at norm $\sqrt Q$. Consequently $r(d)$ is nonincreasing. At the upper endpoint,

$$
r(5/8)^2\le\frac{6}{48}\frac{0.27}{5/8}=0.054 < (5/21)^2.
$$

Hence $gr(5/8)/(1-r(5/8))<5/8$. There is a unique solution of $d=gr(d)/(1-r(d))$ by monotonicity, including $d=0$ at $g=0$. Bisection supplies the shift. Both energy inequalities are equalities at this vector. Simplicity proves uniqueness up to phase. The native evolution is $z(t)=e^{-i\lambda(d)t}z(0)$, giving zero bond current and zero projective speed.

## Cost of preparing the signed clock

The two normalized signed columns $\chi_A/\sqrt{24},\chi_B/\sqrt{24}$ span an invariant subspace of $H+dD$ with symmetric and antisymmetric eigenvalues $1+d,5+d$. If $S$ is the squared norm of that projection (the engine's signed metric), the same tangent bound gives

$$
E(z)-E_{\min}\ge (1+d-\lambda(d))S.
$$

Each unit of signed power costs more than 10 in these model units. Even restricting preparations to this span, the minimum uses equal, in-phase chamber amplitudes. It attains the linear lower bound $Q$ there and minimizes the contact sum by convexity. The [exchanging preparation](NATIVE_CLOCK.md) puts all power in B, at higher energy.

| $Q=6$ | Global energy | Ground frequency | Signed-span minimum $Q+96gF(\sqrt{Q/48})$ | B launch $3Q+48gF(\sqrt{Q/24})$ |
|---|---:|---:|---:|---:|
| $g=0$ | −55.580223 | −9.263371 | 6 | 18 |
| $g=1$ | −55.103665 | −9.137001 | 7.940283 | 21.271065 |
| $g=2$ | −54.651364 | −9.019713 | 9.880565 | 24.542129 |

Run `python ground.py` with NumPy and Node. In addition to the exact matrix checks, it compares ten numerical minima with the live engine's energy, signed power and complex evolution over 0.37 model time units. Coupled cells, nonzero depth penalties and constrained traversal problems require separate bounds.
