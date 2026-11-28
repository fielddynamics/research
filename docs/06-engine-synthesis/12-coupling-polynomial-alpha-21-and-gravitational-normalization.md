# Coupling polynomial, alpha-21 and gravitational normalization

*GFD engine synthesis · Research note 12 · Historical DFP + current GFD*

![Coupling polynomial, alpha-21 and gravitational normalization](../diagrams/engine-synthesis/12-coupling-hierarchy.svg)

## Historical structural formula

The original G-derivation module evaluates $K=4$, $1+K+K^2=21$, and $(K^2+1)/((K-1)K+1)=17/13$. The candidate Newton constant is

$$G_{tree}=\frac{17}{13}\alpha^{21}\frac{\hbar c}{m_e^2}.$$

The prefactor is the ratio $f(4,0)/f(4,-1)$ with $f(K,s)=1+sK+K^2$. Changing the integer exponent by one multiplies the result by $\alpha$ or its reciprocal, so matching a measured $G$ is a sensitive consistency check; it is not by itself a derivation of the exponent. A dimensional generalization that retains the same three-dimensional quantum scale does not establish the dimensionful gravitational constant in other spatial dimensions. Three electron-mass routes need a dependency graph because inputs such as the classical electron radius may already contain $m_e$.

## Modern closure-action link

The $1,4,16$ invariant grade dimensions sum to 21. If a contrast amplitude is attenuated by $t=\sqrt\alpha$, the determinant intensity on the combined contrast space is $\alpha^{21}$. This is an exact conditional identity; each individual contrast is attenuated once, not 21 times. A unitary junction has determinant intensity one, so the four-port Hadamard law alone cannot produce this factor. A lossless dilation can preserve total norm while routing contrast into complementary registers, but selecting the determinant as the physical source and calibrating the attenuation remain separate.

A balanced registration schedule of one common record and sixteen ordered pairs with four diagonal returns gives a structural 17/13 comparison if the physical stiffness weights the returns as assumed. The microscopic Bloch stiffness calculation in the modern research does not independently equal that ratio. No arbitrary normalization by sixteen should be introduced merely to obtain the desired target.

**Next:** trace source and response units through the actual inter-field kernel. Derive effective stiffness from a specified energy, independently of the measured $G$, and establish why the collective read couples to matter. Preserve the historical formula as a regression benchmark, not an adjustable target. [Microscopic stiffness](../../research/unified-closure-action/research/MICROSCOPIC_STIFFNESS_DERIVATION.md).

## Historical test traceability

The following 6 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_G_derivation.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/calculations/emergent_constants/test_G_derivation.py): `CouplingHierarchy`, `TopologicalPrefactor`, `GDerivation`, `DimensionalGeneralization`.
- [test_exponent_sensitivity.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/calculations/emergent_constants/test_exponent_sensitivity.py): `ExponentSensitivityOfGDerivation`.
- [test_electron_mass_three_routes.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/calculations/cross_checks/test_electron_mass_three_routes.py): `ElectronMassThreeRoutes`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
