# How the three faces can fill together

The [follow-up resonance calculation](ARM_RESONANCE.md) tests whether these minimum connections persist in a two-chamber model.

[Diagram PDF](unfolded-fill.pdf) · [Verifier](verify_unfolded_fill.py) · [Results](unfolded-fill.json) · [Throat response](TIME_FACE.md)

![Three synchronized outer faces and an example of a minimum connection in the central face](unfolded-fill.png)

## What the net tells us

Choose the designated time face $T$ as the central triangle of a regular tetrahedral net. Each of its three edges is a hinge to an outer triangle. Folding identifies all three extreme corners marked $P$ as a single vertex. Each pair of outer faces also shares an edge when folded. The entire inverted triangle is a face. Its own medial triangle and the Field Origin are separate objects.

A visit to $P$ registers a corner of all three outer faces. A visit to a vertex of $T$ registers a corner of two outer faces and of $T$. Under the [historical vertex rule](https://github.com/fielddynamics/research/blob/main/docs/06-engine-synthesis/08-time-face-completion-clock-and-causal-propagation.md), the third distinct vertex finishes one face and the fourth finishes the other three. In the 24 possible first-visit orders, $T$ finishes first in six and ties for last in eighteen. It never finishes strictly after all three others. A separate rule is needed for occupation of fine tiles.

The [Paper XIII chart](https://github.com/fielddynamics/research/blob/main/papers/13-nuclear-binding-bidirectional-sst/Figures/Sierpinski%20Packing/gfd_sierpinski_packing_chart.py) uses a serial address order. In its 64-tile drawing the four faces occupy positions 1–16, 17–32, 33–48 and 49–64. A [recursive Triforce](../../proofs/recursive-triforce-closure/) retains the middle tile at every split. A classical Sierpiński gasket removes it. Giving *each* face 64 tiles instead of 16 adds one level of refinement and identifies four 64-position sectors with four faces. This is a hypothesis about the sector count.

## A synchronized fill from the shared tip

Take the height axis from $P$ towards $T$. On each outer face put $n$ unit edges along each side. The first $r$ complete rows form a similar triangle with $r^2$ tiles. Row $r$ adds $r^2-(r-1)^2=2r-1$. Equal progress on three sides gives

$$M(r)=3r^2,\qquad M(r)-M(r-1)=3(2r-1).$$

For $n=8$ the totals are **3, 12, 27, 48, 75, 108, 147, 192**. These are completed rows. A rotating read could visit equivalent positions in turn, or the three faces could respond together. Both give identical totals at the end of a complete round. The geometry does not select a timing, handedness, or starting tip.

For an edge-by-edge realization the tip cell is at distance zero. The two tile orientations in row $r>1$ are at distances $2r-3$ and $2r-2$. All three faces have the same distances. Folding joins equal-height boundary positions, preserving this progression. The first side tiles sharing a full edge with $T$ are in the last row.

## A conditional minimum on the fourth face

**Claim.** In the 8-by-side triangular mesh, a set of tiles on $T$ that contains the central tile, meets each side in a full unit edge, is connected by full edges within $T$, and is invariant under 120° rotation has at least 16 tiles. Exactly eight distinct sets realize this minimum when the triangle is held fixed.

**Proof.** Write $d$ for the minimum number of edge crossings to a tile sharing a full edge with the perimeter. Represent an upward unit tile by its componentwise minimum barycentric coordinates $(i,j,k)$ with sum 7. A downward tile has minima summing to 6. An upward tile with minimum coordinate $m$ has $d=2m$. A downward one has $d=2m+1$. Indeed, crossing from upward to downward decreases one coordinate by one, and crossing back increases one coordinate by one. To reach an upward tile with a zero coordinate, decrease a smallest coordinate at every downward step and increase another on the return step. Downward tiles have to take an initial upward step.

The only tile fixed by the rotation is the downward tile $(2,2,2)$, so $d=5$ there. Any connected path to the perimeter meets every distance layer from 5 to 0. The rotation preserves distance. In each layer 0 through 4 a selected tile requires a triple of distinct tiles. The center contributes one. Therefore

$$|S|\ge 1+3(5)=16.$$

A shortest path and its two rotations attain equality. Conversely, at equality there is exactly one orbit in each layer. Connectivity forces an edge between every consecutive pair of layers, and rotation carries such an edge to every tile of the upper orbit. Hence a descending path exists and its rotations recover the entire set. Exhausting these paths and deduplicating the rotated unions gives eight sets. The plotted example chooses contacts near the side midpoints for clarity. This argument counts a static connection, independent of the order of assembly.

## Why the dynamics matter

| Additional rule after 192 | Totals through first contact with the center |
|---|---|
| Add three shortest arms in symmetric steps, then the center | 195, 198, 201, 204, 207, **208** |
| Fill every available edge layer from the whole perimeter | 213, 231, 243, 252, 255, **256** |
| Permit point contact between tiles, minimize a symmetric connection with full-edge perimeter contacts | **199** at minimum |

The original 16-tiles-per-face resolution gives 48 plus 7, or **55**, under the same minimum rule. The 64-tiles-per-face resolution gives 192 plus 16. The 16 here are spread across three arms and a center. A single filled 16-tile corner block breaks the rotation, and the 16-tile medial block has no full edge on the perimeter.

These checks separate a possible count from a nuclear prediction. Neither the mapping of mass to tiles nor a preference for a minimal connected set follows from the net. The important test for a resonance model is whether an independently specified coupling selects one threefold family of paths over the full edge layer. A symmetric superposition of several paths need not have the support of any one of them. The earlier [time-face calculation](TIME_FACE.md) reads four amplitudes and cannot resolve that distinction.

Run `python verify_unfolded_fill.py` in this directory using the standard library. Add `--plot` with Matplotlib installed to regenerate both figures. The verifier constructs triangular lattices with 2, 4, 8, 16 and 32 segments per side, checks row counts and distances and enumerates the minimum sets for 8 segments.
