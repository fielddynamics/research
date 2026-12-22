# Proof 16 · Lean coverage

[Source](lean/BondCurrents.lean) · [Workflow](../../.github/workflows/lean-vortices-of-the-stellated-octahedron.yml)

The module uses two real coordinates at each site.

- `fromHamiltonian` derives the determinant and its sign from the complex bond formula.
- `reverseBond`, `conjugate` and `standing` check the two sign reversals and the real-state control.
- `siteBalance` proves conservation from the real and imaginary parts of an eigenvector row.
- `quarterTurn` and `thirdTurn` evaluate the phase steps on the square and triangle.
- `cutCurrent` combines the ring and corner readings given the corner locking identity.

The graph construction, spectral interlacing, orbit decomposition, crossing count and genericity certificates remain in the paper and Python checks. No continuous spatial field is assumed.

All eight declarations built locally with Lean and Mathlib 4.36.0. The axiom audit accepted only standard axioms. Reproduce with `lake build` and `lake env lean BondCurrents.lean` inside `lean/`.
