# When two stationary cells fit together

An exact solution of the native linked equations has a growing perturbation. This separates three questions. Can each cell rotate freely in isolation? Can both rotate together with their link active? Will a small disturbance grow?

## The interface criterion

Write $z=(x,y)$, $F(z)=Hz+N(z)$ and $F_A,F_B$ for the isolated forces. Contact pairs stay within their own cells. Let $C$ be the upper right block of $H$. For a stationary state at fixed total power there must be one real multiplier $\mu$ with

$$
F_A(x)-\mu x=-Cy,\qquad F_B(y)-\mu y=-C^\dagger x.
$$

These conditions suffice by substitution. They also apply if each interior was solved with its boundary held fixed. The remaining boundary forces must cancel the incoming vectors component by component. For isolated stationary states at rates $\alpha,\beta$, the required incoming vectors reduce to $(\mu-\alpha)x,(\mu-\beta)y$. A nonzero interior component untouched by the link pins that cell's rate. With both rates pinned, gluing unchanged requires equal rates and both incoming vectors zero. For zero components the original equations still test any incoming force.

For fixed local candidate and rate, the neighbor enters exactly through $Cy$. Two neighbors differing by a vector in $\ker C$ give the same local residual. This instantiates the [read sufficiency criterion](https://github.com/fielddynamics/research/blob/98013234489e4c24342d0beb82bc2d918c93041a/research/g_from_topology/updated-research/NECESSITY_OF_READ_SETTLE_REGISTER.md) for testing a candidate. It implies no unique state selection or physical timing rule.

## Two failures and an exact solution

Use the [resolved pair](VORTEX17.md) at zero momentum with all four links and contact strength one. Put a multiple of the permutation sign $\chi$ in each chamber, ordered A0, B0, A1, B1, and zero at each Field Origin. Call this embedding $X$. Integer multiplication checks $X^TX=24I$ and $HX=XK$ with

$$
K=\begin{pmatrix}
3&-2&0&2/3\\
-2&3&0&0\\
0&0&3&-2\\
2/3&0&-2&3
\end{pmatrix}.
$$

Each contact contains opposite signs. The shift for amplitude $u$ is $f(|u|)=|u|/(1-|u|)$. All four equations therefore hold in the full 264 coordinates whenever they hold in this subspace. The residual below is $\min_{\mu\in\mathbb R}\|F-\mu z\|$, with minimizing rate $\operatorname{Re}(z^\dagger F)/\|z\|^2$ for nonzero $z$.

* With links cut, amplitudes $(1/2,1/2,1/3,1/3)$ give cell rates $2$ and $3/2$. The squared residual is the power-weighted sum of squared rate errors, $12/13$.
* With all amplitudes $1/2$, both isolated rates equal 2. Restoring the links shifts only A0 and B1 by $2/3$ in rate. The best common rate is $7/3$ and the squared residual is $8/3$. Every current vanishes since the state is real.

Take $(a,b,b,a)$ with $t=b/a=9/8$. The two rate equations are

$$
\mu=3-2t+2/3+f(a)=3-2/t+f(ta).
$$

Thus $f(ta)-f(a)=7/36$. Clearing denominators yields $63a^2-155a+56=0$. The smaller root $a=(155-\sqrt{9913})/126$ lies between $2/5$ and $1/2$. Both amplitudes are admissible. At $\mu\approx2.20227847$ the isolated residual cancels a link force of norm $2.03212450$. Reversing the sign of the second cell preserves every density but reverses the incoming force at the first cell. Its untouched B0 equation pins the original rate, so closure fails.

At total power $21.05092424$, equal isolated amplitudes $\sqrt{(a^2+b^2)/2}$ give residual below $10^{-13}$ when cut and $1.52937621$ when joined. At the same power the exact solution gives zero when joined and $1.51882878$ when cut. These are separate preparations. No relaxation between them has been assumed.

## A growing direction

In the rotating frame take odd perturbations $(u,v,-v,-u)$, with real and imaginary coordinate pairs $p,q$. Linearizing $i\dot z=F(z)$ gives $\dot p=Mq$, $\dot q=-Pp$ where

$$
M=\begin{pmatrix}11/12&-2\\-2&16/9\end{pmatrix},\qquad
P=M+\operatorname{diag}\left(\frac{a}{(1-a)^2},\frac{b}{(1-b)^2}\right).
$$

Here $\det M<0$. Each added diagonal exceeds $10/9$, so $P$ is positive definite. Hence $-MP$ has negative determinant and a positive eigenvalue. The growing rate is approximately $0.79446009$ per model time. Odd perturbations preserve total power to first order and are transverse to global phase. This proves linear instability of this exact stationary state. The script also verifies the reduced tangent against all 528 real coordinates.

Run `OPENBLAS_NUM_THREADS=1 python -B settle29.py` to reproduce the checks and JSON.
