# Signed closure and the full tensor obstruction

[Wiring test](README.md) · [Verification](verify.py) · [Computed outputs](verify.txt)

## From the torsion line to two amplitudes

The identity $8m_{\rm torsion}-3=h_7+h_{14}-h_9-h_{15}-h_{18}$ gives the coefficient vector $v=e_7+e_{14}-e_9-e_{15}-e_{18}$ up to a common normalization. For the extraction $P$ of stations $(0,7,14)$,

$$
Pv=(0,1,1)^T,\quad PH=RP,\quad P(CS)^7=RP,\quad
R(p,q,r)=(r,p,q).
$$

Here $H=C^7$, $D=D_2$, $E=I-D$ and $S=I-2D$. The three successive seven-station blocks starting at 0, 7 and 14 contain 2, 0 and 2 minus signs since $D$ marks stations 1, 4, 14 and 16. The seven-step identity uses the ideal signed shift.

Feed the triple into the lateral ports of a single reflected bond and rotate them once per sample. For central input $c$, lateral input $y$ and lateral index $i$, the output is $(c+2\sum_j y_j+2y_i)/9$. Subtraction removes the central and shared terms. With $u=(r-q,p-q)^T=(a,b)^T$ this gives

$$
u_{n+1}=\tfrac29 B u_n,\quad B=\begin{pmatrix}0&-1\\1&-1\end{pmatrix},
\quad B^3=I,\quad u_0=(0,-1)^T.
$$

$B$ preserves $a^2-ab+b^2$. This is the squared norm on the lateral contrast plane up to a factor. The ordinary Euclidean norm of the two edge readings need not stay constant. Three samples multiply the amplitude by $8/729$. The normalized response repeats even as the signal attenuates.

## Static junction readout

Put $\mathbb J=\left(\begin{smallmatrix}E&D\\D&E\end{smallmatrix}\right)$ and use the chamber polarization $V=((a+b)I,(a-b)I)^T$ in block-column notation. The two entries are the incident amplitudes in the physical chambers. Then

$$
\frac{V^T\mathbb J V}{2(a^2+b^2)}
= E+sD,\qquad
s=\frac{a^2-b^2}{a^2+b^2},\qquad
\mathcal P=\operatorname{tr}(E+sD)=17+4s=13+8\mu.
$$

For $u\ne0$, $x=a^2/b^2$, $\mu=a^2/(a^2+b^2)=x/(1+x)$ with the endpoint understood by continuity. Nothing here identifies $x$ with a measured acceleration. For equal chamber amplitudes with relative phase $\phi$, the corresponding Hermitian compression gives $s=\cos\phi$, $x=\cot^2(\phi/2)$ and $\mu=\cos^2(\phi/2)$. This is an equivalent scalar parametrization. Under $x\mapsto1/x$ the complementary responses sum to 34. For signed $t=a/b$ the recurrence is $t'=1/(1-t)$ on the extended line. Squaring generally loses the sign needed to determine the next sample.

| Sample | $u_n$ | $x$ | $\mathcal P$ |
|---:|---|---:|---:|
| 0 | $(0,-1)$ | 0 | 13 |
| 1 | $(2/9,2/9)$ | 1 | 17 |
| 2 | $(-4/81,0)$ | $\infty$ | 21 |
| 3 | $(0,-8/729)$ | 0 | 13 |

The six ordered edge choices give the six permutations of the three readings. The selected order depends on the physical assignment. A static $F$ supplies the attenuation. The rotation comes from the ideal Singer transport and requires routing.

## Replace the lateral calculation by full propagation

Use the same fixed $LP$ readout on the propagated torsion vector. Write $A=CM$, $T=CSM$ with $M$ the restricted tensor. For excitation of one chamber the same-side signal is $(A^n+T^n)v/2$.

| Operator per sample | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $(CS)^7$ | 13 | 17 | 21 | 13 |
| $A^7$ | 13 | 17.195074 | 18.616066 | 16.462604 |
| $T^7$ | 13 | 16.990221 | 17.315977 | 17.216565 |
| Same side every seven steps | 13 | 16.718677 | 16.983172 | 13.366775 |
| $HSM$ | 13 | 17 | 17.117265 | 13.363736 |

In particular one tensor application with a seven-station shift differs from seven full transmissions.

## Obstruction for any fixed pair of linear measurements

Let $W$ be the dual engine, similar to $\operatorname{diag}(A,T)$ by the chamber Hadamard basis. Put $U=W^7$. The script proves $U^3$ has 42 distinct eigenvalues. The blocks $729A,729T$ are integral. Compute the product of the characteristic polynomials of their 21st powers modulo the prime 1000003. Its degree is 42 and its gcd with its derivative has degree zero. Thus the integral monic polynomial has nonzero discriminant, and undoing the common scaling preserves simplicity.

Since $U$ commutes with $U^3$, it acts by a scalar on each simple eigenline. Interpolation therefore expresses $U$ as a polynomial in $U^3$. If a fixed linear row $l$ satisfies $lU^{3k}y=0$ for all $k\ge0$, then $lU^j y=0$ for every $j\ge0$. By Cayley–Hamilton the first 42 zeros at that spacing suffice.

An indefinitely repeating 13 at every third sample forces precisely those zeros for the common amplitude $a$. A 21 elsewhere requires $a\ne0$. This contradiction excludes every fixed linear pair with the indicated ratio of squared amplitudes, for the specified seven-step sampling and full central-zero dual engine. It also applies after shifting the initial state. It leaves open finite transients, external driving, nonlinear feedback and different instruments.
