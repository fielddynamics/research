# Spherical field envelopes, Gauss law and electromagnetism

*GFD engine synthesis · Research note 11 · Historical DFP + current GFD*

![Spherical field envelopes, Gauss law and electromagnetism](../diagrams/engine-synthesis/11-spherical-flux.svg)

## Radial geometry

The original field-theory tests correctly identify the $4\pi$ area factor of the unit two-sphere in three-dimensional Euclidean space. For a spherical flux with no enclosed additional sources, $4\pi r^2 E_r=Q/\epsilon_0$. The inverse-square law follows from flux conservation **and** radial symmetry, not from merely drawing a sphere. For a general field the integral fixes net flux rather than the pointwise radial profile. Tetrahedral tight-frame second moments provide a route to leading isotropy, but not all higher angular moments.

The classical electron radius $r_e=\alpha\hbar/(m_ec)$ is a conventional electromagnetic length scale, not the measured physical radius of an electron. The historical GFM identifies it with a field envelope and compares it to $4\sqrt{Gm_e/a_0}$. Because $a_0$ may itself have been defined from those quantities, audit shared inputs before claiming independent corroboration.

## Bridge from local vortices

A bound-field electric-vortex hypothesis requires a gauge-compatible source read and field dynamics. An internal circulating amplitude cannot simply be declared electric charge. A U(1) invariant norm is not automatically an electromagnetic gauge charge; show the coupling to a gauge potential, continuity equation and force law. If a central cell excites its neighbours, measure the resulting vector field over spherical shells, fit angular multipoles and compare with Gauss flux. A circulating field and a radial electric field can be related through a constitutive model, but one is not the other without a defined map.

**Next:** compute the discrete flux through a closed triangulated shell and show interior link cancellation; compare isotropic and anisotropic sources with identical total flux. Derive charge sign independently from retained inventory and phase. Use the shell integral as an acceptance test, not an imposed numerical target.

## Historical test traceability

The following 5 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_coulomb_four_pi_geometric_origin.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/calculations/field_theory/test_coulomb_four_pi_geometric_origin.py): `CoulombFourPiFromUnitSphere`, `InverseSquareExponentFromDimension`, `GaussLawSurfaceAreaDecomposition`, `FineStructureAlphaFourPi`.
- [test_classical_electron_radius_field_envelope.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/calculations/field_theory/test_classical_electron_radius_field_envelope.py): `ClassicalElectronRadiusFieldEnvelope`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
