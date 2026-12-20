# Field equations and the four-port read

This companion to the [original summary](Four-Port%20Field%20Closure%20and%20Triforce%20Coupling.pdf) uses its normalization. The [review](01-review.md) gives the corrected current expansion and explains the restrictions on the surface and source.

## Scalar and vector sampling

Let $n_i$ be the four sign triples divided by $\sqrt3$ whose sign product is $\sigma$. For a unit vector $u$, put $t=n\cdot u$, $P=u_xu_yu_z$, $S_4=\sum u_i^4$ and $\Delta_\sigma[f]=\pi\sum f(n_i)-\int f\,d\Omega$. On the sphere let $x_e=g_e/a_0$, $\epsilon=g_s/g_e$, $A=x_e^2(1+\epsilon^2)$, $B=2x_e^2\epsilon$, $y=A-Bt$. The first two moments are exact. For the Legendre polynomials,

$$
 \sum_i P_3(t_i)=\sigma\frac{20}{\sqrt3}P,\quad
 \sum_i P_4(t_i)=-\frac79(5S_4-3),\quad \sum_i P_5(t_i)=0.
$$

The scalar read on a single chamber identifies complementary Walsh grades zero and three. The vector read identifies grades one and two, since

$$
 \sum_i n_i t_i^2=\sigma\frac8{3\sqrt3}(u_yu_z,u_zu_x,u_xu_y).
$$

For $F(y)=y+H(y)$ with $H=-2\sqrt y+2\ln(1+\sqrt y)$ the leading single-chamber odd and two-chamber even terms are respectively

$$
 -\sigma\frac{4\pi}{3\sqrt3}H'''(A)B^3P,
 \qquad \frac{\pi}{27}H^{(4)}(A)B^4(3/5-S_4).
$$

The vector read begins at $\sigma(4\pi/3\sqrt3)H''(A)B^2(u_yu_z,u_zu_x,u_xu_y)$ and also responds to $y^2$. The two-chamber read is the average. The next possible even and odd harmonic degrees after four are six and seven. An orientation potential gives $\tau=-u\times\nabla_u V$. The cubic pattern has extrema on body diagonals and saddles on axes. The quartic pattern separates axes and body diagonals. A physical alignment prediction requires the sign and normalization of the action.

## Derivatives and shell integral

With $x=\sqrt y$ and $\mu=x/(1+x)$,

$$
 H'=-\frac1{1+x},\quad H''=\frac1{2x(1+x)^2},\quad
 H'''=-\frac{1+3x}{4x^3(1+x)^3},\quad
 H^{(4)}=\frac{3(1+4x+5x^2)}{8x^5(1+x)^4}.
$$

The composition of the completely monotone reciprocal with the Bernstein function $\sqrt y$ gives $(-1)^n H^{(n)}>0$ for $n\ge1,y>0$. To leading orders, with $x=x_e$,

$$
 H'''(A)B^3=-2(1+3x)\mu^3\epsilon^3+O(\epsilon^5),\qquad
 H^{(4)}(A)B^4=6(1+4x+5x^2)\mu^4\epsilon^4/x+O(\epsilon^6).
$$

At $\epsilon=1$ set $U=2x_e$, $s_i=x_e\sqrt{2(1-t_i)}$ and $L(s)=s-\ln(1+s)$. Substitution in the solid-angle integral gives

$$
 I_\Omega=\frac{8\pi}{U^2}\left[(U^2-1)\ln(1+U)+U-\tfrac12U^2-\tfrac23U^3\right],
 \qquad I_\sigma=-2\pi\sum_i L(s_i).
$$

Along a positive port, $I_+=-6\pi L(2\sqrt6 x_e/3)$ and $I_-=-2\pi L(2x_e)-6\pi L(2\sqrt3 x_e/3)$. The deep cubic coefficients in units of $\pi x_e^3$ are $128/15,32\sqrt6/9,16(3+\sqrt3)/9$ for sphere, plus and minus. The strong linear coefficients in units of $\pi x_e$ are $-32/3,-4\sqrt6,-4-4\sqrt3$. The corresponding logarithmic coefficients are $8,6,8$ in units of $\pi\ln x_e$. Averaging the chambers gives leading differences $0.02758248\pi x_e^3$ and $0.30358557\pi x_e$ in the two limits. The subleading logarithmic difference is $-\pi\ln x_e$.

## Vacancy response and dual variables

For $0\le b<1$ the cost $W_v=-b-\ln(1-b)$ has derivative $b/(1-b)$. Maximizing $xb-W_v$ gives $b=\mu$ and value $L(x)$. Thus $H=-2L$ and $F'=\mu$. The Hessian ratio $(x\mu)'/\mu=2-\mu$ equals 1.4 at $x=1.5$. A common norm in $q=z/(1+\lVert z\rVert)$ preserves a zero sum across ports. Independent nonlinear responses need not preserve it.

For the scalar conjugate $w=x^2/(1+x)$, $z=w^2$, define $\mathcal M(0)=0$. The Legendre identity is $F(x^2)+w^2+\mathcal M(w^2)=2xw$. With $D=w(w+4)$ the derivatives are

$$
 \mathcal M'=\sqrt{1/4+1/w}-1/2=1/x,\qquad
 \mathcal M''=-\frac1{2w^2\sqrt D},\qquad
 \mathcal M'''=\frac{3w+10}{4w^3D^{3/2}},\qquad
 \mathcal M^{(4)}=-\frac{3(5w^2+34w+60)}{8w^4D^{5/2}}.
$$

For an affine Newtonian read $A_N=w_e^2(1+\epsilon_N^2)$ and $B_N=2w_e^2\epsilon_N$, replace $H,A,B$ by $\mathcal M,A_N,B_N$ in the two residuals. The leading derivative amplitudes, with $w=w_e$, are

$$
 2(3w+10)\left(\frac{w}{w+4}\right)^{3/2}\epsilon_N^3,
 \qquad -6(5w^2+34w+60)\frac{w^{3/2}}{(w+4)^{5/2}}\epsilon_N^4.
$$

| Limit | Cubic field | Cubic dual | Quartic field | Quartic dual |
|---|---:|---:|---:|---:|
| Strong | $-6x$ | $6w$ | $30x$ | $-30w$ |
| Deep | $-2x^3$ | $5x^3/2$ | $6x^3$ | $-45x^3/4$ |
| $x=1.5,w=0.9$ | $-2.376$ | $1.9994$ | $9.4608$ | $-9.1232$ |

The table omits the respective cubic and quartic powers of the field ratios. The deep quartic magnitude ratio is $15/8$ for equal expansion parameters. Conjugate magnitudes and equal expansion parameters require separate justification.

## Area and angular measure

Four central tiles of $\pi/2$ steradians and twelve lateral tiles of $\pi/6$ fill $4\pi$. Across the twelve laterals the four normalized symmetric triples give a rank-four projector $P=Q_f^TQ_f$, where $Q_f$ takes each sum divided by $\sqrt3$. Its complement has rank eight with local basis $(1,\omega,\omega^2)/\sqrt3$ and its conjugate, here using the complex cube root of unity. In the planar half-turn overlap the central tile is fully covered and each lateral tile has coverage $5/9$, giving $(1+3\cdot5/9)/4=2/3$. In lateral-first order the symmetric block is $\frac19\left(\begin{smallmatrix}4&\sqrt3\\\sqrt3&6\end{smallmatrix}\right)$ and the central-mediated rank-one term is $vv^T/54$ for $v=(1,1,1,6)^T$. The full matrix also includes direct lateral paths.
