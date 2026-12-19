# AQUAL angular geometry and nonlinear mode mixing

Proof 29 · Static vacuum AQUAL, central-field quantum mechanics, and tetrahedral symmetry

## 1. The shared angular problem [T]

Work in dimensionless units. Let \(\Phi_0(r)\) be a spherical AQUAL vacuum background on an annulus, with \(x=\Phi_0'(r)>0\). The vacuum equation is \(\nabla\cdot\mathbf J(\nabla\Phi)=0\), where \(\mathbf J(\mathbf q)=\mu(|\mathbf q|)\mathbf q\). Write \(A=(x\mu(x))'\), with the prime in this definition denoting differentiation in \(x\). Assume \(A,\mu>0\), as holds for the drained law \(\mu=x/(1+x)\) at \(x>0\).

For a perturbation \(u\), the radial derivative of the flux has coefficient \(A\), and its two tangent derivatives have coefficient \(\mu\). In spherical coordinates the linearized equation is

$$
Lu=\frac{1}{r^2}\partial_r(r^2 A\,\partial_r u)+\frac{\mu}{r^2}\Delta_{S^2}u=0.
$$

Consequently, the angular eigenfunctions are exactly the spherical harmonics \(Y_{\ell m}\). Their eigenspace \(\mathcal H_\ell\) has eigenvalue \(-\ell(\ell+1)\) under \(\Delta_{S^2}\), and dimension \(2\ell+1\). Substituting \(u=U_\ell(r)Y_{\ell m}\) gives

$$
\mathcal L_\ell U_\ell=(r^2 A U_\ell')'-\ell(\ell+1)\mu U_\ell=0.
$$

The angular term in the central-field Schrödinger equation is also \(\Delta_{S^2}\). Separating \(\psi=R_{n\ell}(r)Y_{\ell m}\) therefore gives the same space and, for the same real combination of harmonics, exactly the same angular nodes. An example is the \(d_{z^2}\) pattern \(3\cos^2\theta-1\), with nodal cones at \(|\cos\theta|=1/\sqrt3\). The signed amplitudes in the [angular atlas](figures/angular-mode-atlas.pdf) display \(Y\), whereas the angular factor in quantum probability is \(|Y|^2\). The \(s\) panel represents the angular monopole. A decaying vacuum exterior mode in the [spherical AQUAL boundary-response calculation](https://github.com/fielddynamics/research/tree/main/research/aqual/spherical-boundary-response) requires \(\ell\geq 1\); its monopole is treated through the radial flux condition. [AQUAL energy proof](../aqual-energy-functional/) · [Spherical boundary calculation](../../research/aqual/spherical-boundary-response/)

The radial problems differ. In the AQUAL exterior, a decaying mode with \(\ell\geq1\) and positive boundary amplitude is strictly positive at every finite radius outside the boundary. A negative value would force a negative interior minimum because the solution tends to zero. At a negative minimum both \((r^2 A U_\ell')'\geq0\) and \(-\ell(\ell+1)\mu U_\ell>0\), which contradicts \(\mathcal L_\ell U_\ell=0\). A zero at an interior minimum would give \(U_\ell=U_\ell'=0\) there and thus the identically zero solution by ODE uniqueness. Hydrogen, by comparison, has \(n-\ell-1\) radial nodes. The \(1s\) and \(2s\) states have identical \(Y_{00}\) and distinct radial profiles, with a node at \(2a_{\rm B}\) for \(2s\). [Hydrogen radial figure](figures/hydrogen-radial-nodes.pdf)

## 2. What the stellated octahedron can select [T]

Use the cube corners \((\pm1,\pm1,\pm1)\) and separate the two tetrahedra by the sign of \(XYZ\), where \(X,Y,Z\) are Cartesian coordinates. The symmetry group of the pair includes every coordinate sign flip and every permutation. The rotations of a single tetrahedron contain the even sign flips and the cyclic coordinate permutation.

Identify \(\mathcal H_\ell\) with homogeneous harmonic polynomials of degree \(\ell\) restricted to the unit sphere. Invariance under the even sign flips forces the three exponents of each monomial to have the same parity. This gives no invariant in degree one. In degree two it leaves only \(X^2,Y^2,Z^2\), and cyclic symmetry forces their coefficients to be equal. The resulting polynomial is a multiple of \(r^2\), whose Laplacian is \(6\), so its harmonic part in degree two is zero.

In degree three the only monomial with the required parity is \(XYZ\). It is harmonic and invariant under the rotations of the single tetrahedron. A single sign flip interchanges the two tetrahedra and reverses \(XYZ\), so it is absent from the full-pair invariant space. In degree four, full sign and permutation symmetry leaves a span of \(X^4+Y^4+Z^4\) and \(r^4\). Since their Laplacians are \(12r^2\) and \(20r^2\), its harmonic subspace is one-dimensional with generator

$$
X^4+Y^4+Z^4-\frac35r^4.
$$

On the unit sphere, \(|XYZ|\leq 1/(3\sqrt3)\) by the arithmetic–geometric mean inequality for \(X^2,Y^2,Z^2\). Equality holds exactly at the eight body-diagonal directions. The positive and negative lobes therefore peak on the two distinct tetrahedra. The cubic invariant takes the common value \(-4/15\) on all eight directions and \(2/5\) on the coordinate axes. [Tetrahedral harmonics figure](figures/tetrahedral-harmonics.pdf)

These are symmetry statements about scalar modes. The \(p\) and \(d\) modes can occur as symmetry-breaking perturbations, or as multiplets that the group acts on. Their projection onto the scalar invariant space is zero under the stated rotations. [Hadamard cube and dual tetrahedra](../hadamard-cube-frame/)

## 3. An exact nonlinear distinction [T]

Take \(\mu=x/(1+x)\) and choose units with \(r^2 x\mu(x)=1\), so \(r=\sqrt{1+x}/x\). On a fixed annulus \(0<r_1<r<r_2<\infty\), prescribe the traces \(\Phi_\epsilon=\Phi_0-\epsilon x(r_i)P_1(\cos\theta)\) on **both** spheres, where \(P_1(t)=t\) and \(P_2(t)=(3t^2-1)/2\). In particular the prescribed quadrupole is zero.

The perturbation expansion exists locally in \(\epsilon\) by the implicit function theorem on Hölder spaces. On this finite annulus the background gradient is bounded away from zero and the coefficients are smooth. The linearization with homogeneous Dirichlet data is uniformly elliptic with no zeroth-order term. The classical Dirichlet solvability theorem makes it an isomorphism from \(C^{2,\alpha}\) functions with zero trace to \(C^{0,\alpha}\). Applying the implicit function theorem after subtracting a smooth extension of the trace gives a smooth family.

The translation \(\Phi_0(|\mathbf r-\epsilon\mathbf e_z|)\) solves the same vacuum equation for sufficiently small \(\epsilon\), with possibly different traces beyond first order. Its first-order term is \(-x(r)P_1(\cos\theta)\), which therefore equals the linear solution by uniqueness. Its order-\(\epsilon^2\) term is \(\tfrac12\partial_z^2\Phi_0\), with quadrupolar coefficient

$$
Q(r)=\frac{x_r-x/r}{3},
\qquad x_r=\frac{dx}{dr}.
$$

Indeed, \(\partial_z^2\Phi_0=x_r\cos^2\theta+(x/r)\sin^2\theta\). Both families have the same first-order field, so the quadratic source from the second variation of the flux is the same. Subtracting their second-order equations shows that the difference of their quadrupolar coefficients solves the homogeneous \(\ell=2\) equation. Thus the coefficient \(W_2\) of \(P_2\) in the actual order-\(\epsilon^2\) term satisfies

$$
\mathcal L_2 W_2=\mathcal L_2 Q
=-\frac{4x^2(3x^4+26x^3+56x^2+48x+16)}
{3r(1+x)^2(x+2)^4},
\qquad W_2(r_1)=W_2(r_2)=0.
$$

The right-hand side follows by differentiating \(Q\) using \(x_r=-2x\mu/(rA)\). It is strictly negative. If \(W_2\) attained a nonpositive minimum in the interior, \((r^2 A W_2')'\) and \(-6\mu W_2\) would both be nonnegative there. The strict sign of the forcing rules this out, so \(W_2>0\) throughout the interior. This proof uses the coefficient of \(\epsilon^2\) in the Taylor series, which equals half the second derivative. The axisymmetric geometry comes from the imposed dipole axis, and translating the origin changes the trace at second order.

For the exact deep-field law \(\mu=x\), in the units \(x=1/r\), a simple limiting exterior calculation is available at inner radius \(r_1=1\). The sourced quadrupole equation is \((2rW_2')'-6W_2/r=-4/(3r^3)\). With zero quadrupole at \(r=1\) and decay at infinity it has the unique solution

$$
W_2(r)=\frac23\left(r^{-\sqrt3}-r^{-2}\right).
$$

This is the exterior second-order quadrupole equation considered by itself. The finite-annulus theorem above handles the full nonlinear Dirichlet problem. For the full drained law on \(1\leq r\leq8\), the numerical peak of \(W_2\) is about 0.05231 at \(r\approx1.56\) in the same transition-unit convention. For the Newtonian constant-\(\mu\) law the quadratic forcing is zero. [Nonlinear response figure](figures/dipole-quadrupole-mixing.pdf)

## 4. Comparison with the first eight atoms

The common angular basis supplies the \(s\) and \(p\) shapes used from hydrogen through oxygen. The standard neutral ground-state configurations below provide a benchmark for a future atomic model.

| Atom | Ground-state configuration | What the angular correspondence supplies |
| --- | --- | --- |
| H | \(1s^1\) | Constant \(s\) angular function |
| He | \(1s^2\) | Same spatial angular function as H |
| Li | \([\mathrm{He}]\,2s^1\) | Same \(s\) angular function for a new radial state |
| Be | \([\mathrm{He}]\,2s^2\) | Same \(2s\) angular function as Li |
| B | \([\mathrm{He}]\,2s^2\,2p^1\) | Three-dimensional \(p\) angular space |
| C | \([\mathrm{He}]\,2s^2\,2p^2\) | Same \(p\) space |
| N | \([\mathrm{He}]\,2s^2\,2p^3\) | Same \(p\) space |
| O | \([\mathrm{He}]\,2s^2\,2p^4\) | Same \(p\) space |

The repository's valence-shell construction fills states by explicitly prescribing the order \((n+\ell,n)\). The angular theorem supplies \(2\ell+1\) spatial functions. A model of electron configurations also needs a radial spectral operator that sets \(n\) and the energies, electron spin and antisymmetry, and electron interactions that resolve configurations and multiplets. An atomic interpretation of the nonlinear quadrupole needs a defined coupling between the AQUAL perturbation and an electron Hamiltonian. [NIST Atomic Spectra Database](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html) · [Repository valence-shell synthesis](<../../research/matter/Valence shell derivation/gfd_electron_config_synthesis.md>)
