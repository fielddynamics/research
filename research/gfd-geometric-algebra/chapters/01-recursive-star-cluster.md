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


## Algebraic investigation — Recursive boundary memory

Eliminating the five children gives the hub self-energy $\Sigma(z)=5g^2/(z-2)$, hence $G_{00}(z)=[z-\Sigma(z)]^{-1}$. The residue is positive and equals the squared norm of the hub coupling. More generally, for child operator $A$ and coupling $v$, $\Sigma=v^\dagger(zI-A)^{-1}v$ and $\Sigma'=-\|(zI-A)^{-1}v\|^2$ on real resolvent intervals. Thus the frequency derivative measures recruited child norm per unit hub norm. This intersects Chapter 11's recruitment calculation and Proof 26's boundary response: the pointer can retain a rational function rather than a scalar count. The fivefold example is a comparator, not a native five-port cell. The next experiment is to replace its children with actual four-port patch responses.

**Verification:** `test_chapter_investigations.py`, task 01. The analytical extension uses the model and geometry specified above.


## Second investigation — When recursive closure becomes a spatial loop

**Question.** The visual construction nests five modules around a hub, each with its own local star. Does a recursive boundary description remain exact when different branches of an actual GFD network join? This question is more substantial than counting fivefold motifs. We investigate both the ideal polygon hierarchy and the native diamond lattice, separately.

### 1. Exact nested polygon response

Give every parent $m$ children, with parent-child hopping $g$ and a cycle of sibling hopping $t$. The scalar graph is a comparator for the idealized plate. The normalized uniform state on level $j$ is $e_j=m^{-j/2}\sum_{|w|=j}|w\rangle$. Since every node has the same number of children and two siblings (except the root), the subspace of these states is invariant. Its exact Jacobi matrix has diagonal $(0,2t,\ldots,2t)$ and off-diagonal $\sqrt m g$. Thus the root resolvent of a hierarchy with $1+m+\cdots+m^d$ nodes equals that of a chain of $d+1$ nodes. For complex spectral variable $z$:

$$R_d(z)=[z-\Sigma_d(z)]^{-1},\qquad \Sigma_d(z)=\frac{mg^2}{z-2t-\Sigma_{d-1}(z)},\quad \Sigma_0=0.$$

This is an exact closure recursion for the specified geometry. The root sees $d+1$ simple poles if $g\ne0$ (irreducible tridiagonal matrix); all orthogonal radial contrasts are root-invisible. At three refinement levels the fivefold comparator has 156 sites but only four root-visible dimensions; the fourfold comparator has 85 sites and four visible dimensions. The compressed root read nevertheless preserves the entire radial norm, because its embedding is isometric. It does not reconstruct the invisible modes. This extends the single-level formula without identifying fivefold branching with GFD's four-child Triforce address tree.

### 2. Native GFD: exact onset of the loop correction

Use the actual H36 cell Hamiltonian $H$, four native intercell blocks $B_i=F_iWF_{i+4}^T$ (or the filtered kernel), and the inherited reciprocal hopping $-B_i$. Construct the three-shell diamond ball (41 cells, 52 links) and the unfolded nonbacktracking tree (53 cells, 52 links). The latter duplicates cells that are reached by different paths, but preserves each path's port labels. Write $M_n=E_0^*H_{\rm network}^nE_0$ for the full 36-coordinate central moment, with $E_0$ the central-cell embedding.

The two networks agree for every central moment through $n=15$. The reason is not generic tree symmetry: the shortest nontrivial diamond cycle has six intercell hops and five internal changes of port before returning to the root. Distinct ports on one side have $F_j^*F_i=F_j^*HF_i=0$; each turn requires at least two internal hops. Hence no path that detects a loop can contribute before $6+2(5)=16$ microscopic steps. At order 16 the missing paths are the 24 ordered triples of distinct directions $(i,j,k)$, following the port sequence $i,j,k,i,j,k$ around a six-cell ring.

Put $D=H^2$. The explicit first correction is

$$\Delta M_{16}=\sum_{i,j,k\ {\rm distinct}} B_k D B_j^*D B_i D B_k^*D B_j D B_i^*.$$

The six negative intercell hopping signs cancel. Each summand maps distinct root ports, so its trace vanishes. The four Origin coordinates are disjoint from the ports. The Origin-to-Origin read first sees these loops two hops later, at order 18; at that order the trace can also differ. This is a precise selection effect of the observation operator, not a physical time delay in seconds.

**Verification:** all moments through 15 agree exactly in two modular checks of the integer matrix $54H_{\rm network}$; the explicit path sum agrees with the first nonzero difference modulo both primes. Direct unscaled floating-point subtraction is less accurate at high powers due to cancellation. Direct path-sum Frobenius norms are 98.503813735 (filtered) and 224.539127409 (full). Nonzero residues and the path argument establish the onset; modular agreement is not presented as a general rational-identity proof.

![Native loop onset](../figures/advanced-01.svg)

### 3. Exact common/contrast form of the first loop correction

For the filtered model, $B_i=P_iQ_i^T$, with $P_i,Q_i$ the inherited coherent port vectors divided by $\sqrt{54}$. They have squared norm $39/54=13/18$. The distinct-port moment of the internal propagator is exactly $P_j^TH^2P_i=Q_j^TH^2Q_i=49/27$ for $i\ne j$, as derived in Chapter 11. All five turns of a six-cell ring therefore contribute the same scalar $(49/27)^5$. Each ordered pair of distinct start/end ports has two choices of the remaining port. The entire sum simplifies to

$$\boxed{\Delta M_{16}=2(49/27)^5P(J_4-I_4)P^T.}$$

Its nonzero spectrum consists of one common eigenvalue $3c$ and three contrast eigenvalues $-c$, with $c=2(49/27)^5(13/18)\simeq28.43560169$. The 32 complementary eigenvalues are zero. The trace vanishes identically. This is the exact same common/contrast decomposition underlying the tetrahedral Gram matrix, but with a signed spatial-loop correction rather than a constitutive capacity. It identifies a specific way that the recursive tree approximation misses collective interaction: at leading order the filtered ring paths enhance the common moment and subtract the contrast moment. The equation is a high-frequency resolvent coefficient, not a static force or physical gain. The full-overlap interface has a different matrix; its explicit path sum remains valid but the rank-one factorization does not apply.

### 4. Intersection with GFD

Proof 26 uses Schur elimination and recursive information registration. The result here identifies **when a tree-only approximation stops representing the actual spatial field**. Expanding the central resolvent for large $|z|$ gives $G_{00}=\sum_{n\ge0}M_n/z^{n+1}$; the first loop correction is $\Delta M_{16}/z^{17}$, and the first Origin-only correction is at $z^{-19}$. A parent that keeps the full frequency-dependent boundary record can include these contributions; a tree model that simply duplicates the two arriving branches cannot. This is directly relevant to distributed field processing and to the compact cycle inventory of Chapters 05–06. It does not prove a fivefold native junction or an absolute read frequency.

**Reproduce:** `test_01_nested_polygon_root_jacobi`, `test_01_native_tree_loop_moments`, `test_01_explicit_loop_coefficient`, `test_01_filtered_loop_common_contrast` in [the new suite](../test_chapter_algebra_advanced.py). The next experiment is to retain loop corrections under multi-cell Schur elimination, and quantify their effect on a selected stationary nonlinear branch.

