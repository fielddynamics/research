# Proof 40 · Lean scope

[GitHub Actions run 50665487394](https://github.com/fielddynamics/research/actions/runs/50665487394) · [Workflow](../../.github/workflows/lean-hexagonal-aperture.yml)

All 18 reports passed. Seven registration results cover the componentwise centroid equation, centroid offsets, inversion in the plane, cube corners, squared edge length, apex weight support and cube interval intersection. These are integer identities after scaling. The convex hull argument over real weights is given in the manuscript. Integer numerators over a common denominator encode the reflected simplex, tile cuts and active bounds. The ordered vertices in thirds use the equilateral metric and signed sector areas. The final ratios are cleared arithmetic checks. The manuscript supplies the convexity, similarity, solid intersection and rotation arguments.

Run `lake build` and `lake env lean HexagonalAperture.lean` in `lean/` with the pinned toolchain. CI checks every reported theorem for standard axioms and rejects warnings and placeholders.
