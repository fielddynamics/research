# Gravitational wave tensor modes and continuum limit

*GFD engine synthesis · Research note 13 · Historical DFP + current GFD*

![Gravitational wave tensor modes and continuum limit](../diagrams/engine-synthesis/13-tensor-polarizations.svg)

## What the historical tests establish

The original wave-polarization module counts two chamber sets and constructs plus and cross matrices. In three spatial dimensions a symmetric spatial tensor has six independent components; transversality to a nonzero propagation wavevector gives three constraints, and tracelessness one, leaving two transverse-traceless components. For propagation along z the familiar basis tensors are $e_+=\operatorname{diag}(1,-1,0)$ and $e_\times$ with $xy=yx=1$ and other entries zero. These are standard GR benchmark identities. The historical GFM count implements a topology-based counting formula, not a dynamical proof that the additional modes are absent.

The four-port diamond graph with normalized bonds has $\Gamma(\mathbf k)=\sum_i e^{i\mathbf k\cdot n_i}$ and scalar Laplacian branches $\lambda_\pm=4\pm|\Gamma|$. Near the origin $\lambda_-=2|\mathbf k|^2/3+O(|\mathbf k|^4)$. Leading isotropy follows from the tight frame; quartic anisotropy remains. This proves neither a Lorentz-invariant continuum nor massless spin-2 propagation. A scalar mode and tensor gravitational waves are distinct.

## Acceptance test for a physical network

Construct a linearized action with explicit variables and constraints; calculate its principal symbol and dispersion for every mode, not just a scalar projection. Check positive kinetic energy, stable frequencies, gauge redundancy, speed and tensor coupling to conserved stress-energy. The modern scalar AQUAL response must not be mistaken for a complete relativistic theory. Any clock/lapse modification needs a consistent tensor and matter sector. The wave test should be a falsifiable constraint: if extra propagating modes persist or speeds are incompatible, revise the candidate dynamics.

## Historical test traceability

The following 4 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_gw_polarizations.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/calculations/field_theory/test_gw_polarizations.py): `BimetricStructure`, `GWPolarizationCountGR`, `GWPolarizationCountGFM`, `PlusCrossBasis`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
