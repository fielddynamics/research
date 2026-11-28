# Coupling polynomial, alpha-21 and gravitational normalization

*GFD engine synthesis · Research note 12 · Historical DFP + current GFD*

![Coupling polynomial, alpha-21 and gravitational normalization](../diagrams/engine-synthesis/12-coupling-hierarchy.svg)

## Historical structural formula

The original G-derivation module evaluates $K=4$, $1+K+K^2=21$, and $(K^2+1)/((K-1)K+1)=17/13$. Its Newton constant is

$$G_{tree}=\frac{17}{13}\alpha^{21}\frac{\hbar c}{m_e^2}.$$

The prefactor is the ratio $f(4,0)/f(4,-1)$ with $f(K,s)=1+sK+K^2$. Changing the integer exponent by one multiplies the result by $\alpha$ or its reciprocal, so the match to the measured $G$ is a sensitive test. The exponent is not chosen to fit: 21 is $f(4,+1)$, the null-rotation character $1+4s+16$ at $s=1$ [T], and the dimension of the read's invariant contrast space in Proof 26 [T+L]. $G$ is graded derived [D]; its premises are one factor of $\alpha$ per coupling level and the combination rule (21 as exponent, 17/13 as ratio). The sensitivity is quantified: with the one-loop factor the formula lies within 12 ppm, inside $G$'s 22 ppm uncertainty, and among 1,953 alternatives $(p/q)\alpha^n$ only this one lands in either window ([look-elsewhere test](../../research/g_from_topology/)). A dimensional generalization that retains the same three-dimensional quantum scale does not establish the dimensionful gravitational constant in other spatial dimensions. Three electron-mass routes need a dependency graph because inputs such as the classical electron radius may already contain $m_e$.

## Modern closure-action link

The $1,4,16$ invariant grade dimensions sum to 21. If a contrast amplitude is attenuated by $t=\sqrt\alpha$, the determinant intensity on the combined contrast space is $\alpha^{21}$. This is an exact conditional identity; each individual contrast is attenuated once, not 21 times. A unitary junction has determinant intensity one, so the four-port Hadamard law alone cannot produce this factor. A lossless dilation can preserve total norm while routing contrast into complementary registers, That the physical source reads this determinant, and that $\lvert t\rvert^2=\alpha$, are the premises Proof 26 states for its conditional $G$ conclusion.

The ratio $17/13$ is the coupling polynomial's $f(4,0)/f(4,-1)$ [T]. It does not depend on a registration schedule or a stiffness model. The microscopic research asks how the read realises it: a balanced schedule, with one common record and sixteen ordered pairs of which four are diagonal returns, gives the mean TetB stiffness $\kappa_B/\kappa_*=13/17$ exactly, with the schedule as a stated premise. The lowest Bloch band of the original H36 Hamiltonian is a different quantity; its coefficients do not equal $17/13$, and no normalisation by sixteen is introduced to make them.

**Next:** trace source and response units through the inter-field kernel, and establish why the collective read couples to matter. The formula for $G$ is the fixed target of that work: a microscopic model that does not reproduce it is incomplete, and the formula is never adjusted to fit a model. [Microscopic stiffness](../../research/unified-closure-action/research/MICROSCOPIC_STIFFNESS_DERIVATION.md).

## Proof alignment — November 2026

The proof catalogue now settles part of what this note treats as open. Engine tests and proofs are different kinds of evidence: a historical `PASS` checks the engine against its own criteria, while a proof package establishes a statement under stated premises, often machine-checked in Lean.

| Established | Proof |
|---|---|
| 21, 17 and 13 are the graded character $1+s\chi+\chi^2$ of a null rotation, $\chi=\lvert \mathrm{Tr}A\rvert ^2=4$. TetA, TetB and the Field Origin are three exact operators, and $G$ reads the Sierpiński blocks' diagonal. | [g null rotation](../../proofs/g-null-rotation/) |
| The 21 is the dimension of the read's order-three-invariant contrast space (the 21 points of $PG(2,4)$). 17/13 is inherited as $f(4,0)/f(4,-1)$ with no ad hoc normalization, and the collective response $(17/13)\lvert t\rvert ^{42}$ follows if the native action reads the determinant. 36 Lean theorems. | [recursive field closure response](../../proofs/recursive-field-closure-response/) |

## Historical test traceability

The following 6 selected classes are assigned to this note. Source links point to the pinned DFP commit; this is a source-based synthesis, not a fresh execution report.

- [test_G_derivation.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/calculations/emergent_constants/test_G_derivation.py): `CouplingHierarchy`, `TopologicalPrefactor`, `GDerivation`, `DimensionalGeneralization`.
- [test_exponent_sensitivity.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/calculations/emergent_constants/test_exponent_sensitivity.py): `ExponentSensitivityOfGDerivation`.
- [test_electron_mass_three_routes.py](https://github.com/fielddynamics/dfp-gravity-field-model/blob/301d5661ebd71b5966176eed6052e41abfc8260e/gravity_field_model/calculations/cross_checks/test_electron_mass_three_routes.py): `ElectronMassThreeRoutes`.

[Full test crosswalk](../../tests/engine-synthesis/TEST_COVERAGE_INDEX.md) · [Synthesis home](README.md)
