# Proof 49 · Lean coverage

[Source](lean/HadamardVortices.lean) · [Workflow](../../.github/workflows/lean-proof-49-hadamard-quadratures-and-face-vortices.yml)

- `edgeIntegral` proves the constant integrand along an affine edge. Integrating over the unit interval is done in the paper.
- `eyeIdentity` and `interiorWeights` prove the two zero identities and positivity and normalization of the three weights for either strict sign.
- `affineRotation` derives the two planar current components in coordinates centred at the zero.
- `equator` cancels the even and mixed quadratures on the four-step walk.
- `window` solves the sign inequalities after the two minima have been factored in the text.
- `sharedEdge` derives alternation on the equator from strict cyclic determinant signs on the faces. The text connects these signs to winding.
- `hybridBlock` checks the three reduced equations in Theorem XIII for positive tile-to-axis hopping.
- `carrierLift` lifts the incidence eigenvector equation to the two block equations of Theorem XIV, given the linear maps and squared eigenvalue.

The topology, interpolation hypotheses, trigonometric minimization, graph enumeration, minimality, remaining spectral analysis, long-time and kernel arguments are outside this Lean module. See the paper and [verification inventory](README.md#reproduce).

All nine declarations built locally with Lean and Mathlib 4.36.0. The axiom audit accepted only standard axioms.
