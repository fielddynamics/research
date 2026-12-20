# Can the hexagon determine the khronon inertia?

[Reproduce](modes.py) · [Exact output](modes.txt) · [Khronon paper, Theorem 5](https://github.com/fielddynamics/research/blob/main/proofs/sst-khronon-preferred-frame/sst_khronon_preferred_frame.tex)

## 1. Separate two meanings of longitudinal

The six sites are spatial samples. A Fourier harmonic on their ring has a label for oscillations around the ring. In the continuum calculation the parallel and perpendicular directions are defined by the background acceleration. The two labels cannot simply be identified. A scalar field gradient in a plane imprints a first harmonic on the ring. Both its components belong to that same harmonic.

Let $R$ be the one-site shift, $L=2I-R-R^T$, and $P_{j,:}=(\cos(j\pi/3),\sin(j\pi/3))$. The geometry alone gives

$$
\operatorname{spec}(L)=\{0,1,1,3,3,4\},\qquad LP=P,\qquad P^TP=3I_2.
$$

More generally every real symmetric rotation-invariant six-site matrix has form $K=aI+b(R+R^T)+c(R^2+R^{-2})+dR^3$. It gives $KP=(a+b-c-d)P$. Thus no fixed such kernel splits two in-plane dipole directions. If the host is face-normal, the planar samples miss the normal gradient altogether.

For a three-dimensional test take four tetrahedral unit normals $n_i$ and local orthonormal tangent frames $E_i$ with $E_i E_i^T=I-n_i n_i^T$. Then

$$
\sum_i E_i E_i^T=8I_3/3.
$$

Equal weighting across the four faces recovers all directions but is isotropic at quadratic order. An external direction permits a splitting without fixing its magnitude.

## 2. Try an explicit boundary load before prescribing the response

Use $\mathbf X=\mathbf g/a_0$, $x=|\mathbf X|$ and allow a nonnegative dimensionless ratio of neighbour to local stiffness $\lambda(x)$. Consider this trial energy for six internal amplitudes on each face, using the same total field magnitude on all faces.

$$
\mathcal E_i(y_i)=\tfrac12\|y_i-P E_i^T\mathbf X\|^2+
\tfrac{\lambda(x)}2\,y_i^T L y_i.
$$

Minimize at **fixed background**. The unique solution and the normalized reconstruction are

$$
y_i=\frac{P E_i^T\mathbf X}{1+\lambda(x)},\qquad
\mathbf b=\tfrac18\sum_i E_iP^Ty_i=f(x)\mathbf X,\qquad
f=\frac1{1+\lambda}.
$$

The factor $1/8$ makes the unloaded response the identity. Projecting only the in-plane magnitude into each load would define a different generally anisotropic model.

To compare to the continuum, hypothesize that $\mathbf b$ is the normalized residual acceleration and that its Jacobian is the dimensionless inertia $H=4\pi G h$. This is a separate physical identification. An internal stiffness, an equilibrium susceptibility and a kinetic coefficient have different definitions. No action deriving this identification has been supplied. In particular this Jacobian is not obtained by differentiating the minimized energy with respect to the applied field. A radial potential having this Jacobian as Hessian would be $\int_0^x t f(t)\,dt$.

Differentiating the vector readout while allowing the load to follow the background gives

$$
H=f I+x f'\hat g\hat g^T,\qquad
H_\perp=\frac1{1+\lambda},\quad
H_\parallel=f+xf'=\frac{1+\lambda-x\lambda'}{(1+\lambda)^2}.
$$

If the load is frozen during the perturbation, the derivative instead gives $fI$. Specifying the load relaxation time therefore matters for any dynamical comparison.

## 3. Necessary and sufficient condition

Without using any formula for $\mu$,

$$
\boxed{H_\parallel-H_\perp^2=
\frac{\lambda-x\lambda'}{(1+\lambda)^2}.}
$$

On $x>0$ the square relation holds exactly when $d(\lambda/x)/dx=0$. Thus $\lambda=Cx$. If $H_\perp(1)=1/2$, then $C=1$ and the two weights are $1/(1+x)$ and $1/(1+x)^2$. Their ratio minus one is $x$. Geometry determines how a given load is filtered. The field dependence of that load remains to be established. For example, independent additive increments of stiffness over nonnegative acceleration intervals with no baseline imply linearity by monotonicity of a nonnegative additive function. The hexagon supplies no such additivity law.

The same obstruction applies beyond this network when a residual field is radial. Given $f>0$, one can always define $\lambda=1/f-1$. Requiring $f+xf'=f^2$ then already selects the simple response up to scale. This prevents circular use of the proposed kinetic weights to prove the field law.

## 4. A counterexample retaining the crossover and exchange

Take a second loading on the identical ring,

$$
\lambda_2=x\frac{1+2x+3x^2+x^3}{1+3x+2x^2+x^3}.
$$

Both loads are increasing and give positive Jacobian eigenvalues for $x>0$. Both obey $\lambda(1/x)=1/\lambda(x)$ and $f(1/x)=1-f(x)$. Each satisfies $1-f\sim x$ at small $x$ and $f\sim1/x$ at large $x$. Even the normalized limiting residual $xf\to1$ agrees. For the second model

$$
H_\parallel=\frac{2x^6+2x^5+5x^4+12x^3+14x^2+6x+1}
{(x^4+4x^3+4x^2+4x+1)^2}.
$$

| Load at the same crossover | $H_\perp(1)$ | $H_\parallel(1)$ | $H_\perp/H_\parallel-1$ |
|---|---:|---:|---:|
| Linear | $1/2$ | $1/4$ | 1 |
| Rational alternative | $1/2$ | $3/14$ | $4/3$ |

The script proves positivity using polynomial coefficients. These are counterexamples to uniqueness under the listed constraints, not claims of two complete, stable relativistic theories. An independent small-signal measurement at the crossover could distinguish them. The alternative violates the degree-one premise of the [constitutive analysis](https://github.com/fielddynamics/research/tree/main/proofs/constitutive-law-tug-of-war).

## 5. Carrier status

The repository's preferred-frame calculation gives a nonpropagating short-wavelength khronon oscillation across the background field about a point mass in its specified regime. It does not yield a radiative transverse S-matrix there. Neither a global absence theorem for all modes nor a low-frequency shell condition follows from that local calculation. The [electromagnetic experiment](layer.md) uses a distinct hypothetical carrier.
