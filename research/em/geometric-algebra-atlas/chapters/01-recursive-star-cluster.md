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

See [source register](../SOURCES.md) for the inherited mathematical context.
