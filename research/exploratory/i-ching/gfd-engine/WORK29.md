# Does varying a closed state give a common force?

**Increasing all four link strengths lowers the stationary energy of one closed ray and raises that of another.** Both have the same power and positive axial curvature after their internal fields adjust. Dividing by a mass inferred from this curvature preserves the sign disagreement.

## What is varied

Use the [native action](ACTION.md) on the periodic resolved pair with unit contact strength and zero depth penalty. Varying its field gives $i\dot z=F(z)$. On a fixed ray rotating at $\mu$, the action per time is $\mu Q-E$. For the work at fixed power $Q$, subtract the cyclic phase term $\mu Q$ before varying the external parameter. Equivalently, differentiate $E$ on a stationary branch. The implicit profile contribution is $2\Re(F^\dagger dz)=\mu\,dQ=0$. This avoids counting a changed terminal phase as work.

Let $e=E/Q$ and let $\kappa$ multiply the intercell hopping. With $V=\partial_\kappa H$ the exact slope is $D=\partial_\kappa e=z^\dagger Vz/Q$. Introduce an axial Bloch twist $k$ on the same links and define $e(k)=e(0)+\beta k^2+O(k^4)$. We test the assignments $m=1/(2\beta)$ and force $-D\,\partial_x\kappa$ per unit power. The ratio would have to agree across probes for this prescription to give a common acceleration in the same gradient. The gradient is imposed in this interpretation. No spatial equation for $\kappa$ follows from varying the field.

## Two exact closed rays

Use the [signed embedding](SETTLE29.md) in chamber order A0, B0, A1, B1. For $s=\pm1$ take amplitudes $(a,sb,-b,-sa)$ at $\kappa=1$. Set

$$
a=\frac{1+2q-q^2}{4(1+q^2)},\qquad b=\frac{1-2q-q^2}{4(1+q^2)}.
$$

This fixes $Q=48(a^2+b^2)=6$. The equations reduce to

$$
\mu=3-2s b/a-2s/3+a/(1-a)=3-2s a/b+b/(1-b).
$$

On $0\le q\le1/10$ the amplitudes are positive and below capacity. The difference of the two expressions multiplied by $s$ changes from negative to positive. Each branch therefore has a root. The link expectation is $-32s a^2$, giving **$D=-16s a^2/3$**.

For a real solution write $A,B$ for the amplitude and phase blocks of half the real Hessian of $E-\mu Q$. Put $g=\Im H'(0)z$ for the twist derivative. To first order the twisted profile is $z-iky$, with $By=g$ and $z^Ty=0$. Conjugation reverses $k$. Since every axial displacement is $\pm1$, $H''(0)=-V$. Differentiating the stationary energy again gives

$$
\beta=-D/2-g^Ty/6 .
$$

| $s$ | $\mu$ | $D$ | $\beta$ | $m$ | $-D/m$ |
|---:|---:|---:|---:|---:|---:|
| +1 | 0.977170 | −0.382826 | 0.236981 | 2.10987 | +0.181445 |
| −1 | 5.700755 | +0.394654 | 0.022490 | 22.23251 | −0.017751 |

The second curvature changes sign relative to freezing the profile. Positive curvature along this axis leaves stability against other perturbations open. These extended states test a work prescription. They do not measure packet motion.

## Sign certificate and independent checks

Border each of $A,B$ by a last column $z$ and last row $(z^T,0)$ to impose fixed power and phase respectively. Invertibility of both gives a smooth nearby stationary branch by the implicit function theorem. The auxiliary phase multiplier vanishes by common phase invariance.

The script brackets each root to width below $10^{-16}$ with rational arithmetic. It rounds the bordered matrices to multiples of $1/(36\cdot10^7)$ at the last midpoint. The maximum row sum error is below $10^{-6}$. Indeed $|a'|,|b'|<1$ on the interval, $0.19<b\le a<0.30$, and the derivatives of the rate and each radial entry are below 100 in magnitude. Even the last row has only 96 nonzero entries. For each rounded matrix $K$ an integer product checks $\|I-KR\|_\infty<0.001$ with $\|R\|_\infty<350$. Thus the true inverse norm is below 351.

The rounded right side has error below $10^{-7}$ per entry and 1-norm below 10. The rounded solution has maximum norm below one and residual below $10^{-6}$. Its error is below $351(2.1\cdot10^{-6})$. Hence the error in $\beta$ is below 0.002, including the right side rounding in the dot product. Both rational estimates exceed 0.02. A separate full complex solve at twists 0.001 and 0.002 checks the curvature by extrapolation, subtracting $\mu\,\delta Q$ for numerical power drift. Re-solving at link increments $\pm10^{-5}$ checks the work.

## What geometry remains possible

On any closed ray a differentiable common-phase invariant perturbation $W$ obeys $dW[iz]=0$. It has zero static charge for the common phase. On the [simple quadratic phase pole](INVARIANT16.md), smooth local invariant sources and reads each contribute at least one power of wave number, canceling the inverse-square singularity in their response. The [contact variation](CHARGE28.md) tests this distinction directly. Other soft modes would need separate checks.

The [oscillator and AQUAL calculation](AQUAL23.md) obtains a static field equation when the collective gradient work and source coupling are supplied. Neither that coupling nor a dynamical metric was derived here. Closure alone leaves the tested link work branch dependent.

Run `OPENBLAS_NUM_THREADS=1 python -B work29.py` for the JSON.
