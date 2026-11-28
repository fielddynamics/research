# EM02 · Join the SST action to the Clifford Maxwell equation

**Question.** How does the SST's gravitationally dependent impedance operate in the eight-grade equation, and what does it do to duality and energy exchange?

**Inherited:** `COVARIANT_ACTION`, `aqual_energy_functional`, Maxwell from SST, Maxwell on the cube, covariant time-leg proof. Use Heaviside–Lorentz units c=1 for algebra; restore c in potential exponents.

## Initial derivation

Denote the EM two-form by F (distinct from the AQUAL scalar energy) and the constitutive factor by Z=e^{-2Φ/c²}=N^{-2}. In form conventions with the signed current three-form chosen consistently,

$$dF=0,\qquad d(Z\star F)=\mathcal J.$$

In flat-space Clifford notation let M=∂t+∇, F_c=E+IB and j_c=ρ−J. Let P_s project onto grades 0,1 and P_h onto 2,3. The exact medium equation is

$$P_s M(ZF_c)=j_c,\qquad P_h M F_c=0.$$

Equivalently, the sourced grades are $P_s M F_c=Z^{-1}j_c-P_s[(M\ln Z)F_c]$. Thus one must not scale F in the homogeneous equations. Spatial variations act as induced charge −∇ln Z·E and effective current terms when Ampère's equation is written as ∇×B−∂t E=J/Z−∇ln Z×B+(∂t ln Z)E. The explicit Ampère equation fixes the effective-current convention.

For a source-free region define F′=Z⋆F, Z′=1/Z. Then dF′=0 and d(Z′⋆F′)=−dF=0 in Lorentzian four dimensions. Thus variable-medium duality exchanges reciprocal constitutive factors, not necessarily a symmetry of one fixed medium. Constant Z reduces to ordinary normalized duality. This may be a fruitful comparison to GFD's reciprocal odds map; identifying Z with the odds is a separate model choice and is not made here.

The energy equation follows directly by dotting Ampère with E and Faraday with ZB:

$$u=\tfrac12 Z(E^2+B^2),\quad S=Z E\times B,$$
$$\partial_t u+\nabla\cdot S=-J\cdot E+\tfrac12\dot Z(B^2-E^2).$$

The last term exchanges energy with the constitutive background; it vanishes for a locally null plane wave even when Z varies in time. Constant Z leaves c unchanged, but changes wave impedance. For a step from Z1 to Z2 the electric reflection amplitude at normal incidence is (Z1−Z2)/(Z1+Z2), and the power is its square.

## Research work

1. Derive the curved-tetrad version, including spin connection and Hodge star; compare physical orthonormal components with coordinate fields.
2. Solve 1D and spherical propagation with smooth and abrupt Z profiles; separate reflected power, conserved flux, amplitude transport and phase. Explore source-free reciprocal dual media, not just fixed-medium vacuum.
3. Derive the full stress tensor and energy exchange for a dynamical lapse. Examine null, electrostatic and magnetostatic backgrounds separately.
4. Compare Z=N^{-2}, a normalized host-boundary lapse, and a cosmological background as distinct constitutive hypotheses. Their physical equivalence or difference is a research question (EM12).

**Output:** exact unified equations, source-gradient dictionary, energy-balance and wave-scattering calculations. Initial energy identity checked symbolically.
