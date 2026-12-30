# From the oscillator to AQUAL

**The archive contains two oscillator constructions that give the simple AQUAL response.** They agree exactly when expressed in the same local drive. The resolved engine has a matching central coupling and a measurable circulation, but the obvious uniform embedding of the stationary oscillator states fails an exact dynamical test. The angular calculation predicts a change in mean potential even at fixed total flux. This distinction matters when asking whether a vortex generates gravity.

Open **GFD-AQUAL.html** for the offline experiment. The angles, time snapshots, oscillator settings and radial responses are in dimensionless model units. The left and right winding sets are the groups of inputs selected at time 8.25 in [Study 22](SQUARE22.md). The time-dependent calculations and the static annulus calculations are separate experiments. Converting the first into boundary data for the second is a hypothesis tested here.

## 1. Which oscillator yields the law?

### The original 3+1 oscillator

At the same nonnegative local drive $x$, the [3+1 implementation](https://github.com/fielddynamics/research/blob/main/research/quantum%20compute/oscillator%20history/GFD%20oscillator%20v1/gfd_oscillator_3plus1.py) uses the partition fraction $a=x/(1+x)$ and the interior root $b=x(1-b)^2$ with $0\le b<1$. Its transducer gives an exact identity at every drive before numerical clipping,

$$
\mathcal T(b)=\frac{b}{1-b+b^2}
 =\frac{b}{(1-b)^2+b}=\frac{x}{1+x}.
$$

The distinction between local and external drive is measurable. In one homogeneous cell with no child contribution, put $s=x_{\mathrm{ext}}$. At an unclipped fixed point both $a$ and $\mathcal T(b)$ are the same number $m$. Indeed each is an increasing function of the other under the same update, so strict inequality would reverse itself. Then

$$
x=s(1+m/3),\qquad s m^2+(3+2s)m-3s=0 .
$$

At $s=1$, $m=(\sqrt{37}-5)/2=0.5413812651$, the interior root is 0.410383815 and the Origin read $m/3$ is 0.180460422. The local drive is 1.180460422. The value 0.5 applies at unit **local** drive. We reproduced this equilibrium with the eight-cell simultaneous update, three opposite neighbors per cell, step 0.1, 800 steps and seven input levels. The test uses unequal initial states and the implementation's clipping bounds. It does not test a hierarchy of child contributions.

### The conservative Hadamard flywheel

The [static AQUAL flywheel proof](https://github.com/fielddynamics/research/blob/main/proofs/flywheel-aqual/flywheel_aqual.tex) uses registered overlap $U=\psi^\dagger V\psi/2$, $\chi_0=59/308$, positive strength $s_f=U/\chi_0$ and a nonlinear energy $4\chi_0 L(s_f)$ with $L(s)=s-\log(1+s)$. Its gain is $g_f=2s_f/(1+s_f)$, so **$g_f/2=\mathcal T(b)$ at $x=s_f$**. The half-gain law is built into the oscillator. The nontrivial result is that a stationary family can realize it self-consistently.

Using the proof's balanced three-coordinate generator $M(g_f)$, metric $G$ and unit eigenvector $d$, the intensity required is $\chi_0 s_f/(d^\dagger G M' d/2)$. Re-evaluating the gain from the resulting overlap verifies stationarity. Both branches below have $g_f=1$.

| Branch | Required power | Core fraction | Relative child speed after uniform lift |
|---|---:|---:|---:|
| Lower | 0.526818 | 86.773% | 3.03245 |
| Upper | 1.000000 | 2.597% | 2.15911 |

The last column measures the norm of the derivative orthogonal to equal-amplitude child quartets, divided by the initial norm in the resolved isolated cell. Real and circular polarizations in the balanced oscillator can have the same power and gain, while only the circular example has a nonzero rotation axis.

### What turns the response into gravity?

The connection to the engine barrier is particularly direct. For one shared capacity $W(b)=-b-\log(1-b)$, the convex conjugate is

$$
W^*(s)=\sup_{0\le b<1}[sb-W(b)]=s-\log(1+s)=L(s).
$$

This is the flywheel interaction function after normalization. In the static work problem of [Proof 27](https://github.com/fielddynamics/research/blob/main/proofs/collective-tetrad-settlement/PROOF.md), elimination **subtracts** it. With an isometric face map, the energy and its derivative are

$$
E(\mathbf x)=\tfrac12|\mathbf x|^2-L(|\mathbf x|),
\qquad \nabla_{\mathbf x}E=\frac{|\mathbf x|}{1+|\mathbf x|}\mathbf x.
$$

Identifying $\mathbf x=\nabla\Phi/a_0$ and adding the gravitational source work gives $\nabla\cdot[\mu(|\nabla\Phi|/a_0)\nabla\Phi]=4\pi G_N\rho$. The resolved engine instead sums local contact costs with a quadratic subtraction. Equal scalar formulas do not by themselves establish the collective work term. [Proof 42](https://github.com/fielddynamics/research/tree/main/proofs/proof-42-from-the-hadamard-record-to-the-collective-drive) requires spatial compatibility of the reconstructed drive. A nonzero loop integral of a drive would violate that condition. Internal amplitude currents can circulate while a separately reconstructed potential gradient has zero circulation.

## 2. Test the oscillator directly on the resolved cell

The I Ching pairing and the reflected Yang Hui tests give the 64 addresses per chamber and the alternating 24-word launch. The two chambers and four Origin components give 132 amplitudes. In Study 22 the cross-chamber square had ordered amplitudes $(a,b,c,d)$ on A001, B223, A110 and B332. Let $L_1=a-c$, $L_2=b-d$, $I=(|L_1|^2+|L_2|^2)/2$ and $z=(0,L_1,L_2)/\sqrt{2I}$ for $I>0$. Its signed sum is

$$
C_{\square}=\frac{4}{6}\operatorname{Im}(\bar L_1 L_2)
=\frac{4I}{6}(-i\bar z\times z)_x .
$$

This is exactly the flywheel polarization bilinear in a chosen two-component basis. It separates intensity and signed rotation. In 0001 at 8.25 the normalized polarization is −0.652157. Identifying this two-component read does not identify the Hamiltonian.

**A match in the matrix.** For the four central parents define $P_{(f,c,u),i}=\tfrac12$ if $f=c=i$ and zero otherwise. Each column has four children. For the actual chamber-crossing block $H_{AB}$,

$$
P^T H_{AB} P=I_4-\mathbf1\mathbf1^T,\qquad
[(I-PP^T)H_{AB}P]^T[(I-PP^T)H_{AB}P]=9I_4 .
$$

Every distinct central parent pair has the unit negative hopping of the flywheel at half response. The second identity detects what that compression drops.

**A test using currents.** Sum the physical A-to-B currents over central child links to form a $4\times4$ matrix $J$. The balanced flywheel form lies in $\{T K T^T:K^T=-K\}$ with $T$ the normalized tetrahedral frame. Its Euclidean projection is $T\,\mathrm{skew}(T^TJT)\,T^T$. The squared projection norm divided by $\|J\|_F^2$ is 38.48% for 0001 and 17.46% for 0111 at 8.25. A circular balanced test state gives 100%. These are fractions of squared matrix norm, not energy fractions.

### An exact obstruction to the uniform lift

Use [the archived apex and face convention](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md). Write $S=2T$. In each chamber the uniform lift has amplitude $(S_c u+S_f v)/\sqrt{32}$ off the central parents and $S_f w/\sqrt{32}$ for $f=c$, with the same value on each child. Here $u,v,w$ are arbitrary complex three-vectors and the Origin is zero. This nine-dimensional span includes all three-coordinate balanced polarizations.

Let $D$ be the lift, $H$ the resolved isolated-cell linear Hamiltonian and $R$ retain only unpaired children, subtracting their own mean inside each quartet. Then $RD=0$ and $RN=0$ for the contact nonlinearity. Direct integer multiplication in lift23.py gives

$$
D^\dagger D=G\otimes I_3,\quad (RHD)^\dagger RHD=K\otimes I_3,
\quad
G=\begin{pmatrix}3&-1&0\\-1&3&0\\0&0&1\end{pmatrix},\quad
K=\begin{pmatrix}10&2&2\\2&6&2\\2&2&3\end{pmatrix}.
$$

The determinant $\det(K-\lambda G)=-4(\lambda-2)(2\lambda^2-15\lambda+15)$ gives

$$
\frac{\|R\dot\psi\|}{\|\psi\|}\ge
\sqrt{\frac{15-\sqrt{105}}{4}}=1.09007445\ldots
$$

for every nonzero regular state in the lift. No global phase rate or change of the local contact strength can cancel that component. This rules out exact stationarity and even instantaneous closure of **this uniform family in the isolated resolved cell**. Nonuniform embeddings, exterior forcing, and effective laws with memory remain open.

## 3. The geometric intersection with Proof 29

On the Study 22 shell, subtract the mean energy of the negative winding group from the mean of the positive group. Freeze group labels at 8.25. With lattice coordinates $(x_i,y_i,z_i)$, the exact reflection form on the 17 sites is

$$
D_i=\tfrac14(z_i^2-y_i^2)
\begin{cases}a,&x_i>0,\\b,&x_i\le0.\end{cases}
$$

All sites where this can be nonzero lie at radius $\sqrt8$ and have $x_i=\pm2$. On that shell use unit coordinates $(X,Y,Z)$ and put $h=Y^2-Z^2$. The minimal angular extension is

$$
D=d_2 h+d_3 Xh,\qquad d_2=-(a+b),\qquad d_3=-\sqrt2(a-b).
$$

This equality on the sampled shell is exact. The continuation to all angles is a choice, since higher degrees can agree at finitely many sites. Both polynomials are harmonic. The second is a rotated version of the tetrahedral cubic, $Xh=2X Y' Z'$ with $Y'=(Y+Z)/\sqrt2$ and $Z'=(Y-Z)/\sqrt2$. Its axes differ from the original tetrahedral axes. The two winding groups distinguish an axis and break the full symmetry.

[Proof 29](https://github.com/fielddynamics/research/blob/main/proofs/aqual-angular-geometry/PROOF.md) forces a quadrupole from a translated dipole trace. For a dipole along $X$ that mode is $P_2(X)=(3X^2-1)/2$. The observed $h$ is orthogonal to it by exchanging $Y,Z$. Their shared degree does not identify the two shapes.

The nonlinear intersection is sharper. With angle brackets denoting the mean over the unit sphere,

$$
\langle h^2\rangle=\frac4{15},\qquad
\frac{(X^2-Y^2)^2+(Y^2-Z^2)^2+(Z^2-X^2)^2}{3}
=\frac4{15}+\left(X^4+Y^4+Z^4-\frac35\right).
$$

Thus averaging the squared quadrupole over the three cyclic axis choices gives exactly a scalar plus the first nonconstant fully symmetric harmonic in Proof 29. The mixed product also has a dipole because $3\langle X^2 h^2\rangle=4/35$. This predicts which angular responses can occur. To obtain their strengths we must solve a radial problem.

## 4. Static response and boundary conditions

Use the proof's dimensionless annulus $1\le r\le8$, $\mu=x/(1+x)$ and pre-existing background $r^2x\mu=1$. Thus $x=(1+\sqrt{1+4r^2})/(2r^2)$ and $A=d(x\mu)/dx$. Our control reproduces the published translated-dipole experiment, with an induced quadrupole peak of **0.052306 at 1.56** on the 0.01 radius grid.

For the extension, prescribe the first-order potential $\epsilon(d_2 U h+d_3 V Xh)$, where $U,V$ equal one on the inner sphere and zero on the outer sphere. Their equations are $(r^2 A U')'=6\mu U$ and $(r^2 A V')'=12\mu V$. Using the measured energy difference as a potential trace, up to a common factor $\epsilon$, is a trial identification. The oscillator does not provide the units conversion or prescribe these boundaries.

### A mean potential shift can occur with zero added source

For a pure unit quadrupole $h$, let $W_0$ be the angular mean of the order-$\epsilon^2$ potential. Expanding the radial flux and using $\langle|\nabla_S h|^2\rangle=6\langle h^2\rangle$ gives a constant $K_0$,

$$
K_0=r^2 A W_0'+B(r),\qquad
B(r)=\frac4{15}\left(\frac{r^2 A_x}{2}(U')^2+3\mu_x U^2\right).
$$

Here $A_x,\mu_x$ denote derivatives in field strength. The radial primes on $W_0,U,V$ are derivatives in $r$. At fixed total flux $K_0=0$, so $W_0'=-B/(r^2A)$ and the mean potential changes. Fixing the mean potential to zero at both boundaries instead gives

$$
K_0=\frac{\int_1^8 B/(r^2A)\,dr}{\int_1^8 1/(r^2 A)\,dr}>0.
$$

| Conditions on the second-order mean | $W_0(2)$ | Additional radial flux per solid angle, coefficient of $\epsilon^2$ |
|---|---:|---:|
| Fixed source, zero outer mean | +0.00592006 | 0 |
| Both mean potentials fixed | −0.03287534 | +0.04299495 |

The second experiment requires a change in the supplied boundary flux. Both use a background that already carries unit flux. Neither constructs a gravitational monopole from an empty vacuum. For a pure unit $Xh$ trace the corresponding fixed-potential coefficient is 0.00806397. For the combined trace the two mean contributions add with weights $d_2^2,d_3^2$ because the cross term is odd in $X$.

### A falsifiable test of the mixed dipole

Write the mixed second-order dipole as $\epsilon^2 d_2 d_3 W_1(r)X$. Projecting the quadratic flux gives

$$
F=r^2 A W_1'+\frac4{35}(r^2 A_x U' V'+8\mu_x UV),\qquad
F'=2\mu W_1+\frac4{35}\mu_x(4U'V-2V'U).
$$

With zero second-order dipole at both boundaries, $W_1(2)=-0.02125025$. The following comparison tests whether one fixed proportionality at a common radius would map this potential signal to the observed axial energy dipole of odd versus even inputs. The observables have different units. Only the sign pattern is used.

| Time | $d_2 d_3$ | Trial potential coefficient at 2 | Measured axial energy dipole |
|---|---:|---:|---:|
| 8.25 | +4.2994 × 10⁻⁷ | −9.1363 × 10⁻⁹ | +2.4173 × 10⁻⁵ |
| 10 | −9.3901 × 10⁻⁶ | +1.9954 × 10⁻⁷ | +1.0355 × 10⁻⁵ |
| 12 | +4.5741 × 10⁻⁶ | −9.7201 × 10⁻⁸ | −1.5227 × 10⁻⁴ |

No single proportionality of either sign works at all three times. The test rejects this particular instantaneous identification. A spatially nonlocal or delayed coupling would be a different model.

## 5. What would settle the remaining question?

The oscillator realizes the local response under a specified read. [Proof 43](https://github.com/fielddynamics/research/tree/main/proofs/proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit) supplies a static variational problem and [Proof 48](https://github.com/fielddynamics/research/tree/main/proofs/proof-48-recursive-field-closure-and-conservation-of-the-source) separates total source from directional boundary information. The amplitude and physical calibration of [Proof 35](https://github.com/fielddynamics/research/tree/main/proofs/hadamard-gravity) are separate inputs. None of these numerical comparisons measures $G_N$ or $a_0$.

The next decisive step is to allow the unequal children to respond, eliminate them with their actual boundary response, and then check whether the effective work of a four-face drive has the shared radial cost. The angular test should use the resulting source and boundary traces. It should predict both the mean flux and the sign of the mixed dipole without fitting a separate map at each time.

### Reproduction

The numerical audit recomputes all sixteen aligned inputs using the engine equations, verifies the exact nine-direction Gram matrices and tests a known circular polarization. The annulus solver uses two tolerances. Independent spherical quadrature of centered differences of the full nonlinear flux checks the second-order terms at five radii. These are perturbation coefficients about a nonzero spherical background. No time-dependent AQUAL equation is assumed.

    OPENBLAS_NUM_THREADS=1 python -B study23.py
    python -B lift23.py
    python -B bundle.py
    python -B study23_browser_test.py

The source manifest sources23.json records the GitHub paths and blob identifiers consulted. The offline viewer uses precomputed numerical trajectories. The simulation and verification code are included in the source archive.
