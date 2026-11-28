# EM08 · Electromagnetic closure and boundary registration

**Question.** What electric field information survives when a bound field object is registered as one closure? Can the closure-of-closures work be extended to electromagnetism?

**Inherited:** field closure and recursive registration, closure surface proof, net-field rule, prior boundary-response suite, SST Maxwell.

## Initial derivation

For a static isotropic medium Z(x)>0 on a region Ω, let electric potential V and charge ρ obey −∇·(Z∇V)=ρ. The boundary energy for prescribed trace v is the minimized functional

$$\mathcal B[v;\rho,Z]=\inf_{V|_{\partial\Omega}=v}\int_\Omega\left(\tfrac12 Z|\nabla V|^2-\rho V\right)d^3x.$$

Its trace derivative is Z ∂_n V (outward normal), opposite the outward electric displacement D_n=−Z∂_n V. For fixed Z and ρ this is an affine boundary response: its second derivative is the symmetric Dirichlet-to-Neumann operator. Nested minimization reproduces the full minimization when internal traces are shared and sources are counted once. For two closures, varying the shared interface value forces opposing outward derivatives to cancel absent a surface source. This is the variational analogue of the earlier linear Schur complement discovery, now explicitly electromagnetic.

For a spherical exterior and enclosed charge Q, Gauss gives D_r=Q/(4πr²), E_r=Q/(4π Z(r)r²), and the exterior field energy is

$$U(R)=\frac{Q^2}{8\pi}\int_R^\infty\frac{dr}{Z(r)r^2}.$$

For constant Z it becomes Q²/(8πZR). With Z=e^{-2Φ/c²} and Newtonian Φ=−GM/r, write b=2GM/c²; then U(R)=Q²(1−e^{-b/R})/(8π b) in rationalized units. This is an illustrative flat-medium computation, not a full curved solution near a compact object. The spherical monopole follows from flux, but an arbitrary exterior requires boundary angular modes as well.

## Research work

1. Compute boundary operators for actual tetrahedral/octahedral domains under alternative Z profiles. Compare spherical, distorted and nested closures; derive low-order multipole compression errors.
2. Couple a central source to a multi-cell network and compare its exact exterior potential to hierarchical boundary records, retaining energy and charge separately. Investigate when a scalar charge record is sufficient.
3. For neutral atoms or opposite signed vortex drives, calculate dipole and polarizability rather than infer zero internal energy from zero net charge. Connect to electron configurations and orbital recruitment.
4. Extend to time-dependent impedance and frequency-domain boundary maps, observing radiation and whether a child record needs memory. Compare with the existing settlement rate studies without imposing their rate law on EM.

**Output:** variational boundary derivation, multipole and response atlas, analytic radial benchmarks, energy accounting. Radial integral is verified symbolically.
