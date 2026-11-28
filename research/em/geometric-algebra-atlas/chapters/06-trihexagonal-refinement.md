# Plate 06 — Trihexagonal refinement

[Atlas index](../README.md) · [Editable SVG](../figures/06-trihexagonal-refinement.svg)

![Idealized vector construction](../figures/06-trihexagonal-refinement.svg)

## Geometric reading
An inscribed dual-triangle star contains three repeated triangular clusters and a curved central three-arm separator. The small triangular shapes appear in successive rows, with spaces resembling hexagons. The vector plate uses 4+3+2+1 motifs in each cluster as a candidate idealization; curvature and exact row counts are not claimed as metrical measurements.

## Algebraic intersection
A triangular grid with $n$ subdivisions along an edge contains $n(n+1)/2$ elementary upward triangles and $n(n-1)/2$ downward ones (relative to a chosen orientation); together $n^2$. At $n=4$ these counts are 10 and 6, with total 16. At dyadic depth $d$, $n=2^d$, giving $4^d$ elementary triangles. This intersects the four-child refinement of Proof 23. The oriented 10/6 count also equals the symmetric/antisymmetric dimension split of a four-by-four matrix, but this numerical equality does not identify their representations. Do not add the visible motifs of three regions to infer the 64-address ledger.

There is a second, distinct construction. A honeycomb graph has three edges incident to an interior vertex; taking edge midpoints and connecting those sharing an endpoint gives a Kagome line graph, with elementary triangles around vertices and hexagons around cycles. The full four-port diamond graph gives a pyrochlore line graph. With incidence oriented from the first sublattice to the second, $B^TB-2I$ is the ordinary line-graph adjacency. Thus
$$ Bf=0\implies (B^TB-2I)f=-2f.$$
A finite 60-vertex, 75-edge layer has cycle dimension 16. Its lift to the actual filtered H36 lattice works at each of fourteen contrast-root frequencies: $16\times14=224$ eigenvectors. This is the precise intersection between triangle/hexagon connectivity and the native compact-mode model.

## Research implication
Overlay the geometric subdivision and the line-graph construction separately. They should not be conflated merely because both contain triangles. Investigate whether the midpoint graph of a finite four-child Triforce patch supports a recursion-compatible incidence kernel, and whether its invariant contrast spaces have the same representation as Proof 26. The central curved separator can be explored as an envelope or a boundary, not as a prescribed time axis.

**Verification:** `test_07_triforce_versus_triangular_rows`, `test_14_cycle_lift_metric_and_exterior`, `test_15_line_graph_cycle_bands`.

## Further algebra and relation to GFD

**The triangle counts are Proof 23's pointing partition [T].** In four-child refinement, the three corner children keep their parent's orientation and the central child reverses it. The numbers of upward and downward triangles therefore follow

$$\begin{pmatrix}u\\v\end{pmatrix}_{d+1}=\begin{pmatrix}3&1\\1&3\end{pmatrix}\begin{pmatrix}u\\v\end{pmatrix}_d,$$

whose eigenvalues are $4$ and $2$. Hence $u_d,v_d=(4^d\pm2^d)/2$, exactly the planar counts $n(n\pm1)/2$ at $n=2^d$. The total grows as $D+1=K=4$, from three corner children and one central; the orientation difference grows as $D-1=2$.

**Relation to GFD.** This is [Proof 23](../../../../proofs/recursive-triforce-closure/)'s Theorem 4 on one face. At depth 2 each face has 10 upward and 6 downward tiles; on the four faces that is $40/24$, the count of the affine connection's 40 root-blind components and 24 torsion components. Proof 23 also settles the caution above about representations: an equivariant map exists under rotations, and reflections obstruct it. The plate's triangles are the Triforce refinement drawn flat.

**Test:** `test_06_pointing_recursion_and_proof23`.

See [source register](../SOURCES.md) for the inherited mathematical context.
