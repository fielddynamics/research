# AQUAL on the transverse lattice

**Study 05 · 13 December 2026 · A test using three directions**

The opposed-channel model in [Study 04](../04-shell-algebra/README.md) gives a convex progression from a circle to a hexagon. Can its loading be obtained from AQUAL? In the annulus tested here, the background share alone is insufficient. Even after fitting the loading from the long and short radii, the two models bend in opposite directions at the intervening angle.

![Three rays on the equipotential](radii.png)

### Three findings

1. **Orientation.** Applying the normalized circulation matrix to the tetrahedral drive changes which directions are longest by $30^\circ$. This holds to second order for both constitutive branches, every nonzero inner share below one, and every interior radius of a finite spherical annulus under the stated boundary conditions.
2. **A shape test.** Average opposite radii of a fixed-potential contour. Label a long direction $0^\circ$ and the adjacent short direction $30^\circ$. Compare the radius at $15^\circ$ with their arithmetic mean. The paired cost places it below that mean. All 54 nonlinear AQUAL cases tested at two resolutions put it above. Section 4 gives an exact positive result in the high-field limit.
3. **Physical interpretation.** The sixfold shape arises in part from tracing a level surface. It can persist even in a linear field equation. The panel B signal is much smaller than the overall distortion. The earlier photographs cannot resolve this test.

At fixed background, increasing the boundary amplitude from 0.10 to 0.40 in the drained circulation example moves the inferred loading from 0.1481 to 0.2910. The actual radial variation at amplitude 0.40 is about 290 parts per million. This study does not extrapolate this small deformation to a saturated hexagon or to energies in MeV.

## 1. Which geometry is imposed?

In dimensionless units choose $1<r<S$ and the outward-increasing background $\Phi_0'(r)=x(r)>0$. The scalar equation and radial flux are

$$
\nabla\cdot[\mu(|\nabla\Phi|)\nabla\Phi]=0,\quad
\mu=x(1-\mu)^{1+b},\quad r^2 x\mu=m^2/(1-m)^{1+b}.
$$

Here $m=\mu(1)$ and $b=0,1$ for the drained and bound branches. The bound equation is a static constitutive comparison. [Proof 27](../../../proofs/collective-tetrad-settlement/PROOF.md) supplies the collective drained law. It has one capacity magnitude. It does not specify independent caps on three opposed channels.

Take $\hat n=(1,1,1)/\sqrt3$, $e=(2,-1,-1)/\sqrt6$ and $f=\hat n\times e$. For a unit direction $v$ with axial coordinate $z=v\cdot\hat n$ and azimuth $\theta$ from $e$ toward $f$, define

$$
Y(v)=v_xv_yv_z,\qquad C(v)=Y(\hat n\times v),\qquad
Y_\psi=\cos\psi\,Y+\sin\psi\,C .
$$

The cross product is exactly the normalized rotation used in the lattice calculation. Both polynomials are harmonic cubics. The second is the normalized signed product of the three channel differences. In these coordinates,

$$
Y_\psi=\cos\psi\,\frac{z(5z^2-3)}{6\sqrt3}
+\frac{(1-z^2)^{3/2}}{\sqrt{54}}\cos(3\theta-\psi).
$$

The two pure drives agree in equatorial amplitude. They differ away from that plane, so replacing $Y$ by $C$ changes the source. The radial constitutive law selects neither source. Impose $\Phi-\Phi_0=\epsilon Y_\psi$ on the inner sphere and zero on the outer sphere. There is no fitted angular term in the flux.

### Why the degree-six radial problem is shared

Let $U$ multiply the first-order trace, normalized by $U(1)=1,U(S)=0$. The [earlier conversion calculation](../../aqual/tetrahedral-mode-conversion/README.md) gives a forced response for each harmonic projection of $Y_\psi^2$. The only azimuthal order six comes from multiplying the two order-three factors. It has degree six since the product is at most degree six. Harmonics of order three in this even quadratic response vanish on the equator. Thus, there,

$$
\Phi=\Phi_0+\epsilon U y+\epsilon^2[B(r)+V(r)y^2]+O(\epsilon^3),
\qquad y=\cos(3\theta-\psi)/\sqrt{54}.
$$

$B$ includes all angle-independent terms. $V$ is exactly the degree-six radial coefficient for the earlier unit-$xyz$ drive. Study 04 used a drive scaled by $\sqrt{3/2}$, so its fixed-radius gap equals $1.5V/54$. All eight archived values were reproduced.

## 2. A sign theorem for both branches

**Claim.** $V(r)>0$ on every open annulus above. This strengthens the earlier finite numerical examples and fixes the sign of the motion of the equipotential.

Write $A=\mu+x\mu_x$, $q=A/\mu$, $c=1+x\mu_{xx}/(2\mu_x)$ and use a dot for differentiation in $\log r$. Then $1<q<2$, $\dot x/x=-2/q$ and the first-order solution satisfies

$$
(r^2 A U')'=12\mu U,\qquad j=-rU'/U,\qquad
\dot j=j^2-ej-12/q,\qquad e=1+\dot A/A.
$$

$U>0$ inside by the maximum principle. Its outer derivative is strictly negative by uniqueness of the initial-value problem and the boundary values. Hence $j$ diverges positively at $S$. At $j=\sqrt6$ the right side is negative since $e\ge0$. A solution starting at or below that value cannot cross upward to reach the outer limit. Thus **$j>\sqrt6$ throughout**.

The degree-six equation with zero trace at both ends is

$$
(r^2 A V')'-42\mu V=
-\frac{d}{dr}\left[\mu_x U^2(cj^2-9/2)\right]+21\mu_x U U'.
$$

Divide the right side by $\mu_x U^2/r>0$ and substitute the equation for $\dot j$. This gives $a_2j^2+a_1j+a_0$. In the table $u=\mu(r)$ is the local share.

| Quantity | Drained | Bound |
|:---|:---|:---|
| $e$ | $u(4-3u)/(2-u)^2$ | $2u/(1+u)$ |
| $a_2$ | $-4u(1-u)/(2-u)^2$ | $-2u/(1+u)^3$ |
| $a_1$ | $-6(6-u)/(2-u)$ | $-6(5u+3)/(1+u)$ |
| $a_0$ | $18u/(2-u)$ | $9u(u+2)/(1+u)$ |

Both polynomials decrease for positive $j$ and are strictly negative already at $j=2$. A nonpositive interior minimum of $V$ would make the left side nonnegative. With zero endpoints, this proves the claim.

The argument applies to the second variation for a fixed nonzero background. The sign of a finite-amplitude contour for arbitrary boundary data does not follow. In particular the proof makes no small-field expansion at a zero of the background gradient.

## 3. The radius of a fixed potential

Fix $1<R<S$ and solve $\Phi(r(\theta),\theta)=\Phi_0(R)$ on the equator. Expanding the radius gives

$$
r=R+\epsilon g_1 y+\epsilon^2[\text{constant}+g_2 y^2]+O(\epsilon^3),\qquad
g_1=-U/x,\qquad
g_2=-\frac{V+U'g_1+x'g_1^2/2}{x}.
$$

All radial quantities are evaluated at $R$. Let $\bar r$ denote the arithmetic mean of opposite radii. At the positive drive peak $\theta_p=\psi/3$ measure the signed half difference $o=[r(\theta_p)-r(\theta_p+\pi)]/(2R)$. At the nearby node $\theta_n=\theta_p+\pi/6$ the imposed equatorial drive vanishes. Then

$$
\boxed{\lim_{\epsilon\to0}
\frac{\bar r(\theta_p)-\bar r(\theta_n)}{R o^2}
=\kappa=\frac{R g_2}{g_1^2}
=-j+\frac1q-\frac{R x V}{U^2}<1-\sqrt6.}
$$

This dimensionless test eliminates the unknown drive amplitude to leading order. It uses the angular response and the displacement of the level surface. Averaging the fields before solving for the radius would omit the $-j+1/q$ contribution. Opposite radii cancel all odd orders because inversion changes the sign of the drive.

| Inner share 0.5, $S=8,R=2$ | Drained | Bound |
|:---|---:|---:|
| $V$ | 0.0357044 | 0.0109829 |
| $\kappa$ | $-3.826144$ | $-3.671004$ |
| Peak minus node, divided by $R\epsilon^2$, weak limit | $-0.00182213$ | $-0.00038026$ |

A drive peak therefore has the **shorter** paired radius. The original $xyz$ peaks on the main rays, so it shortens them. The circulation drive peaks between the main rays, giving the orientation of Study 04. This is a result for an equatorial slice, with no camera or line-of-sight projection assumed.

### Why a unique loading cannot follow from share alone

Use the ratio $\rho=r_{\rm short}/r_{\rm long}$ and let $\delta=1-\rho$. In Study 04, $\delta=h^4/27+O(h^6)$ near a circle. AQUAL gives $\delta=-\kappa o^2+O(\epsilon^4)$. Consequently the loading that merely matches these two rays obeys $h\sim(-27\kappa)^{1/4}\sqrt{|o|}$. It tends to zero with the drive at every fixed background share. Equating $h$ to either that share or its unperturbed local value fails this limit.

## 4. The third ray distinguishes the models

Align the long paired radius $a$ at $0^\circ$, the short one $b_s$ at $30^\circ$, and measure $c_s$ at $15^\circ$. Define

$$
\chi=\frac{a[c_s-(a+b_s)/2]}{(a-b_s)^2}.
$$

### Opposed channels give a negative sign

With $k=h^2$ and $s=\bar r/a$, the paired logarithmic cost has level sets $B(s)=4k^2\sin^2(3\theta)/27$, where

$$B(s)=\frac{(1-s^2)[2-k(1+s^2)]}{s^6}.$$

On $0<s\le1$, $0<k<1$, $B$ is decreasing and strictly convex. Indeed $s^8 B''=42(2-k)-40s^2+6ks^4>0$ and $B'(1)<0$. Its inverse is convex. Halfway between the endpoint values of $B$ the radius is strictly below the arithmetic mean. Hence $\chi<0$ for every such load, approaching $-11/8$ as $h\to0$.

### AQUAL in the high-field limit gives a positive sign

In the linear limit $\mu=1$ rescale the background slope to $x=r^{-2}$. The potential perturbation is then exactly linear in the drive with $U=(r^{-4}-r^3/S^7)/(1-S^{-7})$. The level radius is still nonlinear. Set $w=(R/S)^7$, $v=r/R-1$ and $t=\epsilon R U(R)y$. The equation becomes

$$v=-t\,\frac{(1+v)^{-3}-w(1+v)^4}{1-w}.$$

With $A_*=(3+4w)/(1-w)$ and $C_*=(10+4w)/(1-w)$ the series is

$$v=-t-A_*t^2-(A_*^2+6)t^3-(A_*^3+18A_*+C_*)t^4+O(t^5).$$

Pairing opposite radii and comparing the three angles yields

$$\lim_{\epsilon\to0}\chi=\frac{A_*^3+18A_*+C_*}{4A_*^2}>0.$$

For $S=8,R=2$ the limit is 2.527616. Both numerical branches approach it as the inner share approaches one. This exact counterexample rules out a universal equivalence of contour families. The positive sign for every intermediate share and geometry remains a conjecture.

## 5. Two independent numerical routes

### Highest angular order at each perturbation order

The fourth-order comparison requires only the component of azimuthal order 12. A perturbation of order $n$ has azimuthal order at most $3n$. Only products of the highest positive orders can reach that maximum. Let $\zeta=\epsilon(\sin\vartheta\,e^{i(\theta-\psi/3)})^3/(2\sqrt{54})$, where $\vartheta$ is colatitude. Its powers satisfy $\nabla_S\zeta^i\cdot\nabla_S\zeta^j=-9ij\zeta^{i+j}$ using a bilinear dot product.

Write the highest coefficients of the potential as $U_n$, with $U_1=U$. To compute order $n$ set $U_n=0$ temporarily, expand the constitutive relation using

$$
X^2=\left(x+\sum_i U_i'\zeta^i\right)^2
-\frac{9}{r^2}\left(\sum_i i U_i\zeta^i\right)^2,
\qquad \mu(X)=\sum_i m_i\zeta^i .
$$

Let $J_n$ be the order-$n$ term in the product of this share and the radial field. With $\lambda_n=3n(3n+1)$ solve

$$
(r^2A U_n')'-\lambda_n\mu U_n
=-(r^2J_n)'+\lambda_n\sum_{i=1}^{n-1}(i/n)m_{n-i}U_i.
$$

The inner trace is 1 for the first order and zero thereafter. The outer trace always vanishes. Composing the radial Taylor series gives the highest coefficients $g_n$ of the radius. The three-angle subtraction cancels the constant and order-six terms, leaving $\chi\to-Rg_4/(4g_2^2)$. On 192 parameter and radius combinations with 65 and 89 radial nodes, values ranged from 1.625 to 27.551. The largest mesh change was below 0.00005.

### Full nonlinear flux

A separate solver uses spherical harmonics with azimuthal orders divisible by three in a frame aligned to the drive. It evaluates the unexpanded flux, iterates with the radial linearization and finds radii by scalar root solves. No perturbative forcing is supplied. It uses 32 or 46 radial nodes and angular degrees through 12 or 18 respectively.

For $S=8,R=2$, the grid crosses two branches, three shares, three source angles and three amplitudes. All 54 cases at both resolutions gave positive $\chi$, ranging from 3.794 to 5.008. The maximum radial spread of total flux divided by background flux was below $4\times10^{-12}$. Extrapolation of the two smaller amplitudes agreed with the fourth-order calculation to within $5\times10^{-6}$ on the finer grid. The finite-drive comparison includes residuals as small as $10^{-9}$ in radius units. These are numerical results for the specified model, with no observational error budget.

[Run instructions](RUN.md) · [Checks](tests.txt) · [Numerical comparison](nonlinear.csv) · [Convergence](convergence.csv)
