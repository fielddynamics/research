# Tetrahedral mode conversion in the two AQUAL regimes

This study extends the angular correspondence in [Proof 29](../../../proofs/aqual-angular-geometry/). It compares the drained AQUAL law and the documented bound law under the same dimensionless Dirichlet drive. The comparison uses the bound law as a static constitutive model on an annulus. An atomic interpretation would require an electron coupling.

## From energy to a boundary response

Let \(b=0\) denote the drained branch and \(b=1\) the bound branch, with \(x(1-\mu_b)^{b+1}=\mu_b\). In dimensionless units the gradient energy is \(E_b(p)=F_b(|p|^2)/2\), where \(F_b'(y)=\mu_b(\sqrt y)\). Its first derivative is the flux \(J_b(p)=\mu_b(|p|)p\), which appears in the vacuum equation \(\nabla\cdot J_b=0\). This is the same energy obtained by constitutive integration, with the drained branch also derived by eliminating the settlement variable. [Energy proof](https://github.com/fielddynamics/research/blob/main/research/aqual/chapters/02_energy_and_proof.md) · [Settlement derivation](https://github.com/fielddynamics/research/blob/main/research/aqual/chapters/07_settlement_bridge.md) · [Bound branch](https://github.com/fielddynamics/research/blob/main/research/aqual/chapters/04_dualities.md)

Two further derivatives have different uses.

- \(D^2E_b=DJ_b\) gives the linear response, with radial coefficient \(A=\mu+x\mu_x\) and tangential coefficient \(\mu\). Spherical symmetry gives the common angular eigenfunctions \(Y_{\ell m}\), and the two constitutive laws give different radial responses.
- \(D^3E_b=D^2J_b\) predicts mode conversion. Its boundary observable is the order-\(\epsilon^2\) coefficient of the outward current under an order-\(\epsilon\) imposed potential. That current is the quantity entering an AQUAL interface matching condition.

More generally, let \(\Lambda\) map the boundary potential to \(n\cdot J_b\), and let \(u_f,u_g,u_h\) be the linearized Dirichlet solutions for boundary patterns \(f,g,h\). On a finite annulus around a nonzero radial background the coefficients are smooth and elliptic. The small-trace solution and its derivatives follow by the elliptic implicit function theorem as in Proof 29. The weak equations give the reciprocal boundary identity

$$
\int_{\partial\Omega} h\,D^2\Lambda[f,g]\,dS
=\int_\Omega D^3E_b[\nabla u_f,\nabla u_g,\nabla u_h]\,dV.
$$

Indeed, differentiation twice gives the current \(DJ_b\nabla v+D^2J_b[\nabla u_f,\nabla u_g]\), where the mixed derivative \(v\) of the potential has zero boundary trace. Integrate this current against \(\nabla u_h\). The term involving \(v\) vanishes by the linear equation for \(u_h\) and the symmetry of \(DJ_b\). The identity is symmetric in the three patterns. A measurement of the interaction of two tetrahedral modes against a cubic test mode determines the same trilinear coefficient as a tetrahedral–cubic drive against a tetrahedral test mode, using the same boundary normalization.

## Driving the tetrahedral harmonic

Take the annulus \(1\le r\le S\). Here radius is divided by the inner radius \(R\), potential is divided by \(a_0R\), and the spherical background is chosen so that the inner share is \(m\). The first-order trace is \(Y=XYZ\) at \(r=1\) and zero at \(S\), where \(X,Y,Z\) are unit-sphere coordinates. Its linear extension is \(U(r)Y\). The order-\(\epsilon^2\) trace vanishes on both spheres.

On the unit sphere the harmonic decomposition of \(Y^2\) is

$$
Y^2=\frac1{105}-\frac1{22}H_4+H_6,\qquad
H_4=X^4+Y^4+Z^4-\frac35.
$$

Here \(H_6=Y^2+H_4/22-1/105\) has the normalization used throughout this study. In homogeneous Cartesian coordinates, the Laplacian of \(X^2Y^2Z^2\) is \((2/5)r^4-H_4^{\rm solid}\). Also \(\Delta(r^2H_4^{\rm solid})=22H_4^{\rm solid}\) and \(\Delta r^6=42r^4\), which gives the decomposition. The angular identity \(|\nabla_{S^2}Y|^2=\Delta_{S^2}(Y^2)/2+12Y^2\) determines how each component enters the quadratic flux. Conservation, symmetry and uniqueness also imply that invariant scalar modes of degrees one and two are absent at all orders for these tetrahedrally symmetric traces.

Put \(\lambda_j=j(j+1)\), \(C=\mu_x+x\mu_{xx}/2\), and let \(c_j\) be the coefficient of \(H_j\) in \(Y^2\) with \(H_0=1\). After projecting the second-order flux, its inhomogeneous radial coefficient \(R_j\) and the coefficient \(T_j\) along \(\nabla_{S^2}H_j\) are

$$
R_j=c_j\left[C (U')^2+\frac{\mu_x}{2r^2}
\left(12-\frac{\lambda_j}{2}\right)U^2\right],
\qquad
T_j=c_j\frac{\mu_x U U'}{2r}.
$$

To see this, expand \(J_b(p+\epsilon \nabla u)\) about \(p=x e_r\). If \(a\) and \(t\) are the radial and tangential parts of \(\nabla u\), the coefficient of \(\epsilon^2\) is \((Ca^2+\mu_x|t|^2/2)e_r+\mu_x a t\). Substitute \(a=U'Y\) and \(t=(U/r)\nabla_{S^2}Y\), then project. The generated potential coefficient \(V_j\) and total radial current times \(r^2\), \(P_j\), satisfy

$$
P_j=r^2(A V_j'+R_j),\qquad
P_j'=\lambda_j(\mu V_j+rT_j),\qquad
V_j(1)=V_j(S)=0.
$$

For example, in the exact deep-field law \(\mu=x=1/r\), a decaying exterior drive is \(U=r^{-\sqrt6}\). Its degree-four and six potentials with zero inner trace and decay at infinity are

$$
V_4=\frac{\sqrt6}{154}\left(r^{-\sqrt{10}}-r^{-2\sqrt6}\right),
\qquad
V_6=3\sqrt6\left(r^{-\sqrt{21}}-r^{-2\sqrt6}\right).
$$

These exterior formulas concern the second-order anisotropic equations with that decaying drive. The finite-annulus comparison below imposes an outer trace of zero at finite \(S\) and solves the corresponding radial equations.

## Two exact results for the boundary current

Let \(h_j\) solve the homogeneous linear radial equation of degree \(j\) with values \(1,0\) at the inner and outer spheres. In the unit inner radius convention the inner outward current coefficient is \(\mathcal B_j=-P_j(1)\). Multiplying the mode equation by \(h_j\) and integrating by parts gives

$$
\mathcal B_j=\int_1^S\left[h_j' r^2R_j+\lambda_j h_j r T_j\right]\,dr .
$$

This formula eliminates the generated potential from the boundary calculation. It is the radial version of the reciprocal boundary identity with the usual factor \(1/2\) for the Taylor coefficient.

**The cubic current is strictly positive in both regimes.** The normalized homogeneous modes satisfy \(U,h_4>0\) in the interior by the maximum principle. Also \(U',h_4'<0\). For either mode, \(r^2 A u'\) increases in the interior and is negative on the outer boundary, because a nonzero solution with zero value there has strictly negative derivative. The constitutive derivatives are

$$
\mu_x=\frac{(1-\mu)^{b+2}}{1+b\mu},\qquad
\frac{C}{\mu_x}=
\begin{cases}
1-\mu,& b=0,\\
(1+\mu)^{-2},& b=1 .
\end{cases}
$$

Since \(c_4=-1/22\) and \(12-\lambda_4/2=2\), these signs give \(R_4<0\) and \(T_4>0\). Both terms in the boundary integral are positive throughout the interior. This holds for any finite \(S>1\) and \(0<m<1\). The sign refers to the convention \(H_4=X^4+Y^4+Z^4-3/5\) and the normal pointing out of the annulus at its inner sphere.

**The bound-law cubic current vanishes one power faster near full share.** Set \(\delta=1-m\). Conservation of \(r^2 x\mu\) gives, uniformly on any fixed finite annulus as \(m\to1\),

$$
\frac{1-\mu(r)}{\delta}\ \longrightarrow\ r^{2/(1+b)},\qquad
\frac{\mu_x(r)}{\delta^{b+2}}\ \longrightarrow\
\frac{r^{2(b+2)/(1+b)}}{1+b}.
$$

The linear mode solutions converge in value and first derivative to their Newtonian finite-annulus modes by continuous dependence of their radial equations on the coefficients. The formula for \(C/\mu_x\) has a finite limit on each branch. Thus \(\mathcal B_4/\delta^{b+2}\) has a finite limit. It is strictly positive because the tangential term in the rescaled integral has a strictly positive limit in the interior. The leading orders for the same imposed potential are therefore \(\delta^2\) for the drained branch and \(\delta^3\) for the bound branch.

## Numerical example and atomic implication

Use \(S=8\). At the same inner share \(m=0.5\) and the same unit first-order trace coefficient, the boundary currents are as follows. The values multiply \(\epsilon^2 H_j\), with the normalization above.

| Mode | Drained current | Bound current |
| --- | ---: | ---: |
| Uniform, \(j=0\) | \(-0.00332861\) | \(-0.00122576\) |
| Cubic, \(j=4\) | \(+0.06866799\) | \(+0.02375341\) |
| Degree six, \(j=6\) | \(-1.57175031\) | \(-0.54513979\) |

The cubic boundary current is about \(2.89\) times larger for the drained branch in this normalization. At \(m=0.45\) the cubic *potential* at \(r=2\) is \(+8.31\times10^{-5}\) for the drained law and \(-3.46\times10^{-5}\) for the bound law. These are numerical results for the stated trace and geometry. The imposed amplitude is matched in units of \(a_0R\). Its fraction of the background field can differ between the branches because their inner \(x\) values differ.

For an isolated \(d\) shell, a cubic potential term \(V_4(r)H_4\) gives angular matrix elements \(4/35\) on the two \(d_{z^2},d_{x^2-y^2}\) modes and \(-8/105\) on the three \(d_{xy},d_{xz},d_{yz}\) modes. The splitting would be \(4/21\) times the radial matrix element of the cubic term. The degree-six term has zero matrix elements within this shell because products of two degree-two harmonics have degrees at most four. A physical spectroscopic prediction requires the electron Hamiltonian to specify how the AQUAL field enters its potential and to set the size of the tetrahedral drive.

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
python tetrahedral_response.py
~~~

The script checks the energy derivatives, harmonic decomposition, constitutive derivatives, exterior deep-field solutions and shell matrix elements symbolically. It solves the finite-annulus problems numerically and compares each outward current with the integrated identity independently. Use `--shares` and `--outer-radius` to change the comparison.
