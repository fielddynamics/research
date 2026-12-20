# Reservoir controls and falsification tests

[Definitions and main result](README.md) · [Exact calculations](verify.py) · [Numerical controls](drive.py)

## The one-pair criterion

Normalize the nonnegative probe energy $u$ by its baseline mean, so $\mathbb E u=1$. For a prescribed new mean $v=1-b$, the least relative entropy with respect to the prior is

$$
I(b)=\sup_{t\ge0}\{-t(1-b)-\ln Z(t)\},\qquad Z(t)=\mathbb E e^{-tu}.
$$

This follows from the exponential tilt wherever the mean is attainable. If $I=W$ on $0\le b<1$, then $t=I'(b)=b/(1-b)$ and $-(\ln Z)'=1/(1+t)$. Thus $Z=(1+t)^{-1}$ uniquely selects a unit exponential for this one-pair model. For $k$ independent copies with a constraint on their average, $Z=(1+t/k)^{-k}$ and the cost is $kW$. A rescaling of the total cost matters.

For two Gaussian coordinates with covariance eigenvalues $a,c$ and $a+c>0$ the normalized energy is $(aZ_1^2+cZ_2^2)/(a+c)$ with independent standard normals. Hence

$$
Z(t)=\prod_{\lambda=a,c}(1+2t\lambda/(a+c))^{-1/2},\qquad
\mathrm{Var}(u)=1+\left(\frac{a-c}{a+c}\right)^2.
$$

Equality to the exponential law holds exactly when $a=c$. A Gaussian on the 14 circulating station modes alone gives $a=2/9,c=2/3$, hence variance $5/4$. After normalizing, its Laplace transform is $[(1+t/2)(1+3t/2)]^{-1/2}$. The field has enough dimensions for the exponential marginal, but this natural occupation rule fails. A full standard Gaussian succeeds because its orthogonal projections are standard Gaussian.

## Same covariance, different law

Give each of the 64 addresses an independent sign of equal probability. This prior has unit covariance and is invariant under the unsigned address permutation. For $u=f^TG f/2$ the diagonal terms are deterministic and pairwise products for distinct unordered pairs are orthogonal. The exact diagonal of $G$ contains 36 copies of $1/18$ and 28 zeros. Therefore

$$
\mathrm{Var}(u)=\sum_{i<j} G_{ij}^2
=\tfrac12(\mathrm{tr}\,G^2-\sum_i G_{ii}^2)=17/18 .
$$

This discrete law cannot be exponential. Orthogonality fixes the mean but leaves fourth moments free.

## Fixed total energy

For the uniform sphere of radius $\sqrt n$ in $n$ real dimensions and a contained rank-$r$ orthogonal probe, take $u=\|\mathrm{proj}_r y\|^2/r$. Splitting a normalized Gaussian vector into independent chi-square sums gives

$$
u\sim \frac nr\,\mathrm{Beta}(r/2,(n-r)/2),\quad
Z(t)={}_1F_1(r/2;n/2;-tn/r),\quad
\mathbb E u^j=\prod_{i=0}^{j-1}\frac{1+2i/r}{1+2i/n}.
$$

For $r=2$ the variance is $(n-2)/(n+2)$. The case $n=14,r=2$ uses the lossless orbit space containing the probe. The circulating space alone does not contain it. For that different sphere the anisotropic Gaussian second raw moment $1+5/4$ acquires the radial factor $14/16$ (divide by the normalized chi-square second moment), giving variance $31/32$ and bounded support.

Let $s^2=\mathrm{Var}(u)$ and $\mu_3=\mathbb E(u-1)^3$. Differentiating the tilt gives $I''(0)=1/s^2$ and $I'''(0)=\mu_3/s^6$. Multiplication by $s^2$ matches the unit curvature of $W$ required by the work functional. The next derivative then equals

$$
s^2 I'''(0)=\frac{2(n-2r)(n+2)}{(n-r)(n+4)}\ne 2=W'''(0)
\quad(n>r).
$$

For the 21-station fixed sphere with stationary constraint, $r=14$, $s^2=1/23$ and the third derivative after matching even has the opposite sign. In the numerical check we solve $-(\ln Z)'=1/2$ by bracketing and evaluate $-t/2-\ln Z$. The scaled cost is 0.114542 for that case, 0.188986 for a single pair in 64 dimensions and 0.193147 for the exponential target. See [all cases](numerical.txt). No scalar curvature adjustment fixes the finite sphere law.

## Driving the dissipative bond

Consider independent centered Gaussian increments $\xi_j$ of covariance $Q$ and $y_{j+1}=Ty_j+\xi_j$. Contraction gives a unique stationary covariance
$\Sigma=\sum_{i\ge0}T^i Q(T^T)^i=T\Sigma T^T+Q$.
We solve this discrete Lyapunov equation and compress to an orthonormal dipole frame. The script checks the matrix residual below $10^{-11}$ and tests the eigenvalues before rounding.

| Increment covariance | Normalized probe variance |
|---|---:|
| $Q_2$ | 1.24971808 |
| $Q_3$ | 1.99924653 |
| $Q_2+Q_3$ | 1.24962794 |
| $I$ | 1.0000000212 |
| $I-TT^T$ | 1 exactly |

Even the three-circulation modes reach the probe indirectly through transport. Ordinary white forcing is extremely close to exponential in this diagnostic. Distinguishing it experimentally would require more than a low-precision variance measurement.

The last row follows algebraically. Requiring $\Sigma=I$ forces $Q=I-TT^T=CS(I-M^2)SC^T$, positive definite on contrasts. The geometric covariance sum telescopes. Each incoming bond eigenmode of gain $\lambda$ needs innovation variance $1-\lambda^2$ before orthogonal transport. This is a concrete fluctuation and dissipation prescription. In particular the bright modes need replenishment too. Gaussianity, independence, bath temperature and isotropic equilibrium remain assumptions. A unit exponential at one time does not establish the cost of changing an entire stochastic trajectory. A useful next measurement is the innovation covariance in the incoming eigenbasis together with the field work per change of mean vacancy.
