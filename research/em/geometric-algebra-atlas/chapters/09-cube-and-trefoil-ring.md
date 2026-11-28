# Plate 09 — Cube and trefoil ring

[Atlas index](../README.md) · [Editable SVG](../figures/09-cube-and-trefoil-ring.svg)

![Idealized vector construction](../figures/09-cube-and-trefoil-ring.svg)

## Geometric reading
A three-face cube-like wireframe is surrounded by concentric circular bands and overlapping threefold motifs. Part of the outer arrangement is outside the supplied view. The plate completes a sixfold ring for exploration; the unseen motifs and exact circle radii are not observed facts.

## Algebraic intersection
The projected cube uses the three equal rhombi of plate 03. For a local trefoil candidate, use three equal disks radius $R$ centred at the vertices of an equilateral triangle of side $R$. Their triple intersection is a Reuleaux triangle. Pair overlap is $A_2=(2\pi/3-\sqrt3/2)R^2$ and triple overlap is
$$A_3=(\pi-\sqrt3)R^2/2.$$
By inclusion-exclusion their union has area
$$A_{\cup}=3\pi R^2-3A_2+A_3=(3\pi/2+\sqrt3)R^2.$$
This provides an explicit nonlinear overlap measure: the triple area cannot be obtained by simply summing pair overlaps. The geometry is a possible way to design a boundary overlap integral, not a derivation of the existing Flower kernel or of $\alpha$.

A local three-channel cyclic read $C_3$ decomposes into one common mode and two conjugate nontrivial complex characters. Its eigenvectors $(1,\omega,\omega^2)$ and $(1,\omega^2,\omega)$, $\omega=e^{2\pi i/3}$, share intensity but have opposite oriented phase winding. The same threefold operation underlies the order-three address rotation used in Proof 26. However, a phase winding on three local motifs is not the proof's global 21-dimensional invariant contrast space; the action and representation must be specified first.

## Research implication
Use the exact pair/triple areas to compare additive versus collective overlap response, and explore a ring of coupled three-channel motifs using the inherited four-port boundary operator. Preserve hidden depth, and test whether the projected threefold patterns correspond to actual signed phase currents or are simply level-set geometry.

**Verification:** `test_02_star_overlap_and_lens`, `test_03_cube_projection_area_and_hidden_coordinate`, `test_13_trefoil_common_intersection`.

See [source register](../SOURCES.md) for the inherited mathematical context.
