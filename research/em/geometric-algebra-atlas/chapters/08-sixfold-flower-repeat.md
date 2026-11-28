# Plate 08 — Sixfold flower — repeated reference

[Atlas index](../README.md) · [Editable SVG](../figures/08-sixfold-flower-repeat.svg)

![Idealized vector construction](../figures/08-sixfold-flower-repeat.svg)

## Geometric reading
This supplied reference is the same visible geometric design as plate 05, so its SVG deliberately uses the same construction. It is retained as a separate catalogue entry because it was supplied twice. It is not independent corroboration of a geometric or physical claim.

## Algebraic intersection: observation versus winding
The repeated image motivates a distinction between an identical scalar intensity read and a different complex state. On the sixfold comparator, normalized phase windings $a^{(m)}_j=e^{2\pi imj/6}/\sqrt6$ have identical coordinate intensities $|a_j|^2=1/6$. Their nearest-neighbour current is proportional to $\sin(2\pi m/6)$ and reverses under $m\mapsto6-m$, whereas their eigenfrequency $2\cos(2\pi m/6)$ is unchanged. A scalar picture cannot recover chirality.

The same lesson holds for real native compact modes $u,v$ of identical eigenfrequency: $u\pm i v$ have identical pointwise intensities and opposite signed microscopic currents. The total energy is also unchanged for equal normalization. Their boundary invisibility survives linear superposition if both modes have zero boundary coupling. This is why the GFD pointer needs separate accounting of energy, boundary response and phase-sensitive observables when those quantities matter; a static envelope alone is insufficient to reconstruct the field state.

## Research implication
Calculate projected images of phase-conjugate compact states and compare intensity, axial moments and boundary-current maps. A geometry-only comparison may match both and cannot choose the underlying phase. Use the [first flower chapter](05-sixfold-flower.md) for its geometric construction and the inherited H36 lift.

**Verification:** `test_06_sixfold_hub_dark_windings`, `test_14_cycle_lift_metric_and_exterior`, `test_18_phase_conjugate_intensity_and_current`. These checks are shared with plate 05 and not counted twice.

See [source register](../SOURCES.md) for the inherited mathematical context.
