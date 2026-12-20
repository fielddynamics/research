# From the hexagonal frame to the AQUAL functional

[Vacancy derivation](README.md) · [AQUAL energy](../../../../proofs/aqual-energy-functional/) · [Proof 29](../../../../proofs/aqual-angular-geometry/PROOF.md) · [Collective tetrad settlement](../../../../proofs/collective-tetrad-settlement/PROOF.md)

## Angular geometry

For a face with normal $(1,1,1)/\sqrt3$, the six unit directions are the permutations of $(1,-1,0)/\sqrt2$. If $V_i$ contains them as rows then $V_i^TV_i=3(I-n_i n_i^T)$. Generate all four faces by diagonal sign matrices of positive sign product. The four tetrahedral unit normals satisfy $\sum_i n_i n_i^T=4I/3$. Hence the stacked matrix $V$ gives

$$
V^TV=8I_3,\qquad H=V/\sqrt8,\qquad H^TH=I_3.
$$

There are 24 labelled rows, 12 distinct unit directions and only three independent field components. The count 24 does not identify these rows with the Chapter 5 torsion addresses. With $T$ the four sign rows divided by 2, $HT^T$ is an isometry on the zero-sum tetrahedral face space into the three-dimensional image of $H$. Indeed $T^TT=I$ and $TT^T=I-\mathbf1\mathbf1^T/4$.

For every row $(X,Y,Z)$ of $V$, the degree-three and degree-four harmonics discussed in Proof 29 evaluate to

$$
XYZ=0,\qquad X^4+Y^4+Z^4-\tfrac35=-\tfrac1{10}.
$$

The cubic vanishes on every sample. The quartic is nonzero but indistinguishable from a constant on this set. The quadratic frame identity does not give exact fourth-order spherical quadrature. Neither the continuum dipole-to-quadrupole source in Proof 29 nor a physical shell jump is determined by these six samples alone.

## A collective work functional

Set $\mathbf X=\nabla\Phi/a_0$, $x=\|\mathbf X\|$, $z=H\mathbf X$. Then $\|z\|=x$. Use one shared internal corrective vector $q$ in the image of $H$, $b=\|q\|<1$. The fluctuation model supplies a scalar cost per normalized real pair. It does not identify the two fluctuating coordinates with the three directional components of $q$. They enter through the proposed common mean constraint $\mathbb E u=1-\|q\|$.

In field units let $\kappa>0$ be the total relative scale of the fluctuation free energy and the work term. With Newtonian quadratic energy and linear work conjugacy as in the settlement proof, take

$$
\mathcal E(z,q)=\tfrac12\|z\|^2-z\cdot q+\kappa W(\|q\|).
$$

For fixed $b$ the minimizing $q$ aligns with $z$. The radial force is $\kappa W'(b)=\kappa b/(1-b)$. Strict convexity in $q$ follows from the positive Hessian eigenvalues, including their continuous limits at zero. Therefore

$$
b=\frac{x}{\kappa+x},\qquad q_*=\frac{z}{\kappa+x},\qquad
\mathcal E_*=\frac{x^2}{2}-x+\kappa\ln(1+x/\kappa).
$$

At $x=0$ take $q_*=0$. The field gradient of the dimensionless energy with respect to $\mathbf X$ is $\mathbf X-H^Tq_*$. Its small-$x$ linear coefficient is $1-1/\kappa$. In this normalization $b$ coincides with the active field fraction only for $\kappa=1$. The cancellation of the linear term in the deep-field response therefore requires $\kappa=1$ given unit coefficient for the work term. Simply changing the acceleration unit cannot remove an incorrect dimensionless cancellation. This is a physical normalization requirement, particularly for a stationary four-mode cost or several independent reservoirs.

For that normalization the elimination gives the exact identity

$$
\boxed{
\tfrac12 F(x^2)=\min_{\|q\|<1}\mathcal E(z,q)
=\frac{x^2}2-x+\ln(1+x).
}
$$

Allowing all 24 internal coordinates instead does not change this deterministic minimum, since projecting a candidate onto the direction of $z$ cannot increase the cost. That observation does not fix how many thermal degrees of freedom enter a partition function.

## Stiffness, residual response and port readout

Writing $y=x^2$, the normalized energy and current are

$$
F(y)=y-2\sqrt y+2\ln(1+\sqrt y),\qquad F'(y)=\mu(x)=\frac{x}{1+x}.
$$

Stationarity of the usual functional with density $a_0^2 F(y)/(8\pi G)+\rho\Phi$ then gives $\nabla\cdot(\mu\nabla\Phi)=4\pi G\rho$. The force split and the statistical variance have different meanings. In these units $b=\mu$ is the magnitude of the correction and $b/x=1-b$ is the fraction of the applied drive carried by that correction.

For $\kappa=1$ the vacancy Hessian has transverse eigenvalue $W'(b)/b=1/(1-b)$ and radial eigenvalue $W''(b)=1/(1-b)^2$. Their inverses determine the derivative of the settled correction. On the physical three-space, with $K=D_{\mathbf X}(H^Tq_*)$ and $A=D_{\mathbf X}(\mu\mathbf X)$,

$$
A+K=I,\qquad
K_\perp=(1+x)^{-1},\quad K_\parallel=(1+x)^{-2},
$$

$$
A_\perp=\frac{x}{1+x},\qquad
A_\parallel=\frac{x(x+2)}{(1+x)^2}.
$$

The AQUAL tensor is degenerate at $x=0$. At positive $x$, $A_\parallel/A_\perp=2-\mu$, giving $1.4$ at $x=1.5$. These eigenvalues match the [kinetic comparison](../carrier/kinetic.md) when $K=4\pi G h$ is adopted. The calculation here is static and does not establish a dynamical carrier.

The earlier dipole readout $1/(1+\lambda)$ reproduces the residual fraction for $\lambda=b/(1-b)=x$. One must distinguish that readout from the minimized quadratic network energy. In the normalization where its unloaded reconstruction is the identity, minimizing the quadratic fit plus neighbour penalty and dividing the sum over faces by 8 gives $x^2\mu/2$ at $\lambda=x$. Its total derivative exceeds $x\mu$ by $x^2/[2(1+x)^2]$. The collective work functional above is essential to the claimed energy identity.

Finally, evaluating the Chapter 6 signed trace at $s=2b-1$ yields $\mathcal P=17+4s=13+8F'(y)$. This connects the static constitutive curve to the three distinguished trace values under that readout. The proof supplies no autonomous clock and does not equate $g/a_0$ with a directed power ratio.
