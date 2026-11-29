# 03 — Collective nonlinear settlement on the twelve-direction lattice

This is a new spatial realization of the **conditional energy in Proof 27**, not a derivation of its constitutive law from the native Stage VII action. Let Φ be a real candidate gravitational potential on the A (FCC) sublattice. Each B site sits at the centre of a tetrahedron of four A sites at offsets −as_i. With y_i the four values of Φ, define the exact affine gradient

$$g=-\frac1{4a}S^Ty,\qquad x=g/a_0,\qquad z=\tfrac12 Sx=-\frac{Py}{2aa_0},\quad P=I-J/4.$$

This is the same normalized face-contrast map as Proof 27. Its local magnitude satisfies

$$R^2=\|x\|^2=\|z\|^2=\frac{\sum_{i<j}(y_i-y_j)^2}{16a^2a_0^2}.$$

Thus the shared vacancy reads all six pairwise potential differences in a tetrahedron. It is not six independent scalar saturation laws. For affine Φ this gradient equals its actual spatial gradient exactly. For smooth Φ it converges as a→0.

![Shared vacancy star](figures/shared-vacancy-star.svg)

Under Proof 27's collective degree-one response and work-conjugacy premises the corrective face response and net face flux are $q=z/(1+R)$ and $z-q=\mu(R)z$, where $\mu=R/(1+R)$. The inherited minimized work density is $F(R)=R^2/2-R+\ln(1+R)$.

## Exact lattice energy and flux

Use the physical volume per tetrahedron $V_c=16a^3$. The proposed spatial action is

$$\mathcal S_a=\frac{V_c a_0^2}{4\pi G}\sum_{B}F(R_B)+V_c\sum_A\rho_A\Phi_A.$$

Differentiate the first term on a single star. Since $F'(R)=R\mu(R)$,

$$a_0^2\frac{\partial F}{\partial y_i}=\frac{\mu(R)}{16a^2}\sum_{j\ne i}(y_i-y_j).$$

Every undirected FCC edge belongs to precisely one B-centred tetrahedron; every A site belongs to four tetrahedra, each containing three of its twelve neighbours. Assembling the action therefore yields the exact nonlinear stationarity equation

$$\boxed{\frac1{16a^2}\sum_{w\in N_{12}(v)}\mu(R_{B(v,w)})(\Phi_w-\Phi_v)=4\pi G\rho_v.}$$

The physical normalization follows from the imported Proof 27 action, not from H66; G and a0 remain inherited inputs. Each of the three edges belonging to the same B star at a given A site uses the same collective μ. The potential differences on the rest of that star participate in R. This is the explicit connection between four-face settlement and the twelve-direction Laplacian. Taking μ→1 gives the normalized linear operator −L12/(16a²), identical geometrically to the massless native scalar operator after division by its distinct coefficient. Taking R→0 yields a collective cubic energy, not a sum of independently cubed edge differences.

## Conservative closure and exact tangent

Define oriented edge flux $J_{vw}=\mu(R_{B(v,w)})(\Phi_w-\Phi_v)/(16a^2)$. Then $J_{wv}=-J_{vw}$. Summing the equation over a finite region cancels all internal fluxes exactly:

$$\sum_{v\in\Omega,w\notin\Omega}J_{vw}=4\pi G\sum_{v\in\Omega}\rho_v.$$

Multiplying by V_c converts it to a volume-weighted charge/flux record. Nested sums cancel shared internal boundaries. This is a discrete Gauss identity compatible with recursive closure registration, not evidence for a particular physical pointer mechanism.

For R>0 the local tangent Hessian (without V_c/(4πG)) is

$$K_B=\frac1{16a^2}S[\mu I+R\mu'(R)nn^T]S^T,\quad n=g/|g|.$$

Its common-mode eigenvalue is zero. Its three contrast eigenvalues are $\mu/(4a^2)$ twice and $(\mu+R\mu')/(4a^2)$ once, where $\mu+R\mu'=R(R+2)/(1+R)^2$. This is precisely the Proof 27 longitudinal/transverse susceptibility after the geometric gradient normalization. At R=0 it degenerates continuously to zero. The energy is strictly convex modulo constants on a connected finite periodic graph (the norm-radial F is strictly convex), although its Hessian need not be positive definite at zero-gradient stars. A zero-mean source is required for periodic solvability. A manufactured-potential minimization test independently reconstructs the original potential modulo constants.

## Continuum intersection

With smooth fields and a→0, the tetrahedron gradients converge to ∇Φ and the volume sum to the continuum energy. Its variation is the inherited AQUAL equation $\nabla\cdot[\mu(|\nabla\Phi|/a_0)\nabla\Phi]=4\pi G\rho$. For a spherical mass M and g=|∇Φ|, the flux law yields $g^2/(a_0+g)=GM/r^2$. Hence

$$g=\frac{g_N+\sqrt{g_N^2+4a_0g_N}}2,\qquad g_N=GM/r^2.$$

At small radii in the Newtonian regime g≈g_N. In the low-acceleration regime $g\sim\sqrt{GMa_0}/r$, and circular speed satisfies $v^4\sim GMa_0$. AQUAL therefore has a logarithmic low-acceleration potential rather than the native *linear* massless 1/r envelope. These spherical results are inherited consequences of the constitutive law, not new microscopic derivations. The finite lattice has cubic anisotropy and does not have exact spherical symmetry.
