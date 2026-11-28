# Plate 01 — Recursive star cluster

[Atlas index](../README.md) · [Editable SVG](../figures/01-recursive-star-cluster.svg)

![Idealized vector construction](../figures/01-recursive-star-cluster.svg)

## Geometric reading
Five large six-point modules appear around a smaller central module, with repeated satellite stars. The drawing uses five equally spaced module centres and a local six-point star template; exact angles and satellite counts are illustrative, not measured. This is a **local sixfold / global fivefold** construction, not a four-port unit cell.

## Algebraic intersection
Let $w_j=\exp(2\pi i j/5)$ and let $V$ be a set of local star coordinates. A substitution system is $F_j(x)=R_j\rho x+t_j$, where $t_j=R(\Re w_j,\Im w_j)$, $R_j$ rotates by $2\pi j/5$, and $0<\rho<1$. Repeated composition creates $5^d$ labelled copies at depth $d$ (overlap can reduce the number of distinct positions). This is different from GFD's $4^d$ address tree. An exact representation of a five-cycle by permuting four ports is impossible: no element of $S_4$ has order five. The distinction is useful: a larger network could select a fivefold boundary arrangement without changing a constituent cell.

For a cyclic nearest-neighbour amplitude equation $i\dot a_j=a_{j-1}+a_{j+1}$, the eigenfrequencies are
$$\lambda_m=2\cos(2\pi m/5),\quad m=0,\ldots,4.$$
The spectrum is $2,(\sqrt5-1)/2$ (twice), $-(1+\sqrt5)/2$ (twice). A common central hub coupled with equal amplitude $g$ reads only $m=0$; the other four modes vanish at the hub. In the normalized common-mode/hub basis the matrix is $\begin{pmatrix}0&\sqrt5g\\\sqrt5g&2\end{pmatrix}$, with frequencies $1\pm\sqrt{1+5g^2}$. This is an explicit reduced comparator for the difference between a shared Origin read and global circulation.

## Research implication
A fivefold exterior should not be forced into the tetrahedral symmetry group. Explore patches of the diamond network whose *effective boundary operator* has five approximately equivalent lobes; calculate symmetry breaking, compare with sixfold patches, and report the mismatch. The comparator is not a native H36 five-port Hamiltonian. The fivefold count alone supplies neither a physical resonance nor a new coupling constant.

**Verification:** `test_01_fivefold_cycle_and_hub`; see the [common response and closure synthesis](../SYNTHESIS.md).

## Further algebra and relation to GFD

**The Origin as a hub on the four faces [T].** Couple a central node with weight $g$ to the four faces of the tetrahedron, which couple to each other with weight 1 (the complete graph $K_4$). The common sector is $\begin{pmatrix}0&2g\\2g&3\end{pmatrix}$, so the two collective frequencies are $\tfrac12\left(3\pm\sqrt{9+16g^2}\right)$; the three face contrasts stay at $-1$. The five-node system has the full symmetry $S_5$, which contains rotations of order five, **only at $g=1$**, when the centre is coupled exactly like a fifth face. For every other $g$ its symmetry is $S_4$, which has no element of order five.

**Relation to GFD.** In GFD the Field Origin is not a fifth face: its coupling state $s=0$ gives $f(4,0)=17$, distinct from the chambers' 21 and 13. And a fivefold cell would be the simplex of four dimensions, which fails the closure condition $2(D+1)=2^D$ ($10\neq16$); $D=3$ is its only solution. So within GFD a fivefold order cannot belong to one cell. If it appears, it has to come from how closed cells are arranged above the cell, which is what the plate's global arrangement of local sixfold stars suggests. This says where to look; it does not predict that such arrangements occur.

**Tests:** `test_01_hub_common_sector`, `test_01_fivefold_symmetry_only_at_equal_coupling`, `test_01_closure_selects_three_dimensions_not_four` in [`test_gfd_relations.py`](../test_gfd_relations.py).

See [source register](../SOURCES.md) for the inherited mathematical context.
