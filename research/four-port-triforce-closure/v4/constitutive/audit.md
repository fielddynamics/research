# Gauge, projective flag and continuous-time audit

[Standalone verification](verify_v4.py) · [Exact checks and numerical values](audit-results.txt) · [Constitutive response test](README.md)

## Gauge and the two-step sign

Take the forward Singer shift $Ce_j=e_{j+1}$ and $S=I-2D_2=\operatorname{diag}(s_j)$. Set $\epsilon_0=1$ and $\epsilon_{j+1}=s_j\epsilon_j$. This closes uniquely since $\prod s_j=1$. The diagonal sign matrix $U$ is negative at stations 2, 3, 4, 15 and 16. For diagonal $J$, $U(CJ)U^{-1}=CSJ$. All loop signs cancel on the complete diagonal cycle. For the mixed bond $M$, $U(CSM)U^{-1}=CUMU^{-1}$ and $UM\ne MU$.

A specific gauge-invariant test is stronger than checking noncommutation alone. The unsigned loop $5\to16\to5$ has product $49/6561$, while the signed loop has product $-49/6561$. Every station rephasing cancels from a closed path. The other reversed two-step loops connect 15 to 16 and 16 to 17. The signed and unsigned characteristic polynomials have greatest common divisor one for both the step and the 21-step power, so the spectra are disjoint at unit bond duration. This is a sign around a discrete path. An adiabatic Berry phase would require additional dynamical structure.

With one-digit Walsh contrast block of diagonal $a$ and off-diagonal $b$, the two-digit support block has diagonal $d=a^2+2b^2$ and off-diagonal $e=2ab+b^2$. Each differing loop contributes twice for its starting points and a further factor two for the sign change. Thus

$$
\operatorname{tr}[(CM)^2]-\operatorname{tr}[(CSM)^2]
=4e(e+2d)=4b(2a+b)(2a^2+2ab+5b^2).
$$

At unit duration $a=1/3,b=1/9$. At duration $t>0$ put $c=(5/9)^t$ and $l=(2/9)^t$. Then $a=(c+2l)/3$ and $b=(c-l)/3$ are positive. The two-step obstruction survives every finite positive duration.

## The projective flag

In the dual projective plane over the four-element field, $p_0=[1:0:0]$ lies on the line at infinity $k_c=0$. The face grade is that point, the channel grade comprises the four remaining points of the line, and the subchannel grade is its affine complement of 16 points. In the Chapter 6 ordering the line is $\{0,1,4,14,16\}$. Its intersection with the torsion line $k_a+k_b+k_c=0$ is $[1:1:0]$, station 14. The torsion support has grade counts $(0,1,4)$ and $Sv=v-2e_{14}$.

In the unnormalised address contrasts $8m=3+h_7+h_{14}-h_9-h_{15}-h_{18}$. Keeping the mean unchanged gives $m'=m-h_{14}/4$. Its values are $-3/4$ on four core cells, $5/4$ on twelve cells and $1/4$ on the other 48. Subtracting another $1/4$ to restore the off-core binary normalization gives $-1,1,0$ respectively. The original binary indicator fails under both readings.

## Continuous-time exchange

Let $P$ average four coordinates, $d=(3,-1,-1,-1)^T$, $P_c=dd^T/12$ and $P_l=I-P-P_c$. The central-zero reflected bond is $F=P+(5/9)P_c+(2/9)P_l$. With $u=\ln(9/5)$ and $w=\ln(9/2)$,

$$
 Q=\log F=-uP_c-wP_l=\sum_{i<j}\gamma_{ij}(\tau_{ij}-I).
$$

The swaps have rates $\gamma_{0j}=u/4$ and $\gamma_{ij}=(4w-u)/12=\ln(3645/16)/12$ for two lateral indices. Lifting $Q$ to each of three digits and summing gives the classical generator whose unit-time exponential is $F^{\otimes3}$. A trace-preserving unital quantum extension uses 18 jumps,

$$
 \mathcal L(\rho)=\sum_{r=1}^3\sum_{i<j}\gamma_{ij}
 (\tau_{ij}^{(r)}\rho\tau_{ij}^{(r)*}-\rho).
$$

Each jump is a conjugation by a unitary with positive rate. On diagonal populations this reduces to the classical exchange flow. Individual jumps need not preserve the 21-dimensional contrast subspace of amplitudes. The following rate average uses the classical restriction, not the full quantum superoperator spectrum.

Counting the central and circulating factors across the 21 modes gives 18 and 30. For amplitudes propagated by the tensor alone the mean amplitude decay rate and geometric mean squared gain are

$$
 \bar\Gamma=(18u+30w)/21,\qquad
 q(t)=e^{-2t\bar\Gamma},\qquad q(1)=0.0049667068035555.
$$

The target $\alpha^{-1}=137.035999177$ gives $t_*=\ln(1/\alpha)/(2\bar\Gamma)=0.927473187620787$. This shortens the unit duration by 7.25268 percent. Relative to the target time, the original excess is 7.81983 percent. This is a fitted time using the measured electromagnetic constant. It provides neither an independent prediction of that constant nor a physical reason to identify a product of singular values with a single observed return.
