from pathlib import Path
P=Path(__file__).parent
chapters=[
('01-recursive-star-cluster','Recursive star cluster', r'''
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
'''),
('02-stellated-circular-envelope','Stellated circular envelope', r'''
## Geometric reading
Two interlaced equilateral triangles, inner cube-like lines, six large circular lobes and paired smaller circular loops between them. The outer lobes and small rings are idealized to retain their evident organization; their radii have not been fitted.

## Algebraic intersection
Let the cube corners be $v\in\{\pm1\}^3$, chamber label $p=v_xv_yv_z$, and viewing axis $n=(1,1,1)/\sqrt3$. Orthographic projection $\Pi=I-nn^T$ maps the axial pair to the centre and the other six to a regular hexagon with radius $R=\sqrt{8/3}$. Each chamber contributes one of two opposite equilateral triangles plus a central projected vertex. With general radius $R$, each triangle has area $3\sqrt3 R^2/4$; their intersection is a hexagon of radius $R/\sqrt3$ rotated by $30^\circ$ and area $\sqrt3 R^2/2$. The intersection is $2/3$ of each triangle and $1/2$ of their union. These planar fractions must not be equated to GFD's constitutive $\mu$, to the 3D octahedral volume, or to the Flower port matrix.

The six peripheral directions are three antipodal pairs from the original four tetrahedral axes. For equal-radius disks with separation $d$, the overlap is
$$A_2(R,d)=2R^2\arccos(d/(2R))-\tfrac d2\sqrt{4R^2-d^2},\quad 0\le d\le2R.$$
At $d=R$ the normalized overlap is $2/3-\sqrt3/(2\pi)$ of one disk. These are useful candidates for an area-weighted boundary kernel; they are not the inherited $W$ unless the actual subtriangle integral is derived. As in the earlier four-port work, separate geometry, weighting and dynamics.

## New question
Construct a projected overlap matrix $C_{ij}=A_2(R,|x_i-x_j|)$ with a separate inner/outer radius ratio, diagonalize its sixfold modes, and compare the common and contrast eigenvalues against the inherited Flower overlap. Test whether the circular arcs arise from level sets of a calculated response rather than imposed envelopes. The central axial pair remains two original registers.

**Verification:** `test_02_star_overlap_and_lens`, `test_03_cube_projection_area_and_hidden_coordinate`.
'''),
('03-hexagonal-block-wireframe','Hexagonal block wireframe', r'''
## Geometric reading
A hexagonal frame encloses an angular, stepped, block-like structure with three-dimensional visual cues. The exact interior connectivity is ambiguous; the plate reconstructs the stepped silhouette with a central isometric cube candidate. It is not a claim that every interior segment is an edge of a cube.

## Algebraic intersection
In the $[111]$ projection, the positive-coordinate faces of $[-1,1]^3$ project into three rhombi. Each side is $2\sqrt{2/3}$, the two generating side vectors have mutual cosine $-1/2$, and each area is $4/\sqrt3$. Their sum $4\sqrt3$ equals the area of the outer regular hexagon, whose radius is $\sqrt{8/3}$. The three faces can therefore appear as a filled hexagonal block without three independent spatial chambers.

In the eight-corner GFD Walsh dictionary, let $X_i$ flip bit $i$ and $A_1=X_1+X_2+X_3$. Since the flips commute, the eigenvalues are $3-2|b|$ on Walsh character $\chi_b$, with multiplicities $1,3,3,1$. The antipodal pair maps to the same planar coordinate, but the two associated vectors in the eight-dimensional space remain independent. The omitted depth is an algebraic degree of freedom, not evidence that it is time or TetB's physical location.

A useful extension is to distinguish the visible surface graph (three rhombi and only three centre spokes) from the all-edge projection (six spokes) and from the actual cube graph. They have different adjacency matrices. Plate 04 develops the exact Schur complement needed to restore a hidden coordinate. Reconstructing the actual stepped pattern would require segment correspondences and rectification of the supplied view.

**Verification:** `test_03_cube_projection_area_and_hidden_coordinate`, `test_05_axial_quotient_schur`.
'''),
('04-trisected-cube-network','Trisected cube network', r'''
## Geometric reading
Seven large nodes (one central, six peripheral) and two smaller nodes on each rim segment and spoke give a candidate with 31 visible nodes and 36 links. The diagram constructs these nodes by exact trisection of the twelve cube edges. The correspondence is combinatorial, conditional on the visual count, not an image-metric fit.

## Algebraic intersection: a new spectral decimation
Write $A_\square=X_1+X_2+X_3$ for the cube adjacency. Subdivide each edge into a chain of three unit-weight bonds. There are 8 original vertices and 24 interior vertices, for 32 coordinates. Let $H_{32}$ be this adjacency (positive hopping, unlike the usual sign of H36). Eliminating the two interior variables of an edge uses
$$ (zI-\begin{pmatrix}0&1\\1&0\end{pmatrix})^{-1}=
\frac1{z^2-1}\begin{pmatrix}z&1\\1&z\end{pmatrix}.$$
Every original vertex has degree 3. The Schur complement on the original vertices is
$$K(z)=\frac{(z^3-4z)I-A_\square}{z^2-1}.$$
Hence the exact polynomial identity, extended through $z=\pm1$ by polynomial continuation, is
$$\det(zI-H_{32})=(z^2-1)^4\prod_{j=0}^3(z^3-4z-(3-2j))^{\binom3j}.$$
This is a frequency-dependent recursive edge response. The cubic map $z\mapsto z^3-4z$ is determined by the two interior sites and the cube degree, not fitted. It is an edge-subdivision analog of the Schur elimination already used in Proof 26; it is not the same as subdividing Triforce faces.

## Hidden axial coordinate
Let $a,b$ denote opposite cube vertices and $e_\pm=(e_a\pm e_b)/\sqrt2$. The projection displays only their common geometric location. If the odd axial coordinate is eliminated, the exact retained resolvent is
$$G_{\rm keep}(z)=[zI-H_{\rm keep}-vv^T/z]^{-1},$$
where $v$ has three positive and three negative entries of magnitude $1/\sqrt2$ on the axial neighbours (or their first subdivision points). Its norm squared is 3. Thus the lost coordinate produces a rank-one frequency-dependent correction. A naive merge omits it. For the trisected cube, the actual cycle rank is $36-32+1=5$; the projected merged graph has rank $36-31+1=6$. The additional apparent cycle does not automatically correspond to native circulation.

## Research implication
This is an exact testbed for a closure pointer that preserves an eliminated response rather than equating spatial projection with information loss. Explore weighted or recursively repeated subdivision, compute pole residues, and compare with native paired-port resolvents. No new physical clock is assigned to the hidden axial channel.

**Verification:** `test_04_trisection_spectral_decimation`, `test_05_axial_quotient_schur`, `test_16_cube_axial_cycle_count`.
'''),
('05-sixfold-flower','Sixfold flower and nested rings', r'''
## Geometric reading
A central disk, six inner circular motifs, six perimeter crescents, and triangular linework inside an outer circular envelope. The idealized plate keeps the distinct inner and outer radial layers; it does not assume equal physical vortex radii. Plate 08 repeats the same reference.

## Algebraic intersection
Remove one bond direction from the diamond lattice generated by the four GFD sign vectors. The remaining three directions produce puckered honeycomb layers. A six-cell ring projects normally to a hexagon. Its projected radius is $\sqrt{8/3}$ and its two alternating height levels differ by $1/\sqrt3$ in the inherited unscaled sign-vector coordinates. Thus the three-dimensional ring is not planar. Six circular lobes can be treated as a proposed envelope around the six projected vertices, not an extra six-port cell.

For a sixfold circulant scalar comparator, define $R_6$ as the shift and $H_6=R_6+R_6^{-1}$. The spectrum is $2,1,1,-1,-1,-2$. The phase winding $a_j=e^{im\pi j/3}/\sqrt6$ has common sum zero unless $m=0$. A central common read couples only to $m=0$; an alternating read couples only to $m=3$. A real equal-coupling hub with coupling $g$ gives two eigenvalues $1\pm\sqrt{1+6g^2}$ and leaves the other five ring eigenvalues unchanged. This illustrates why local circulation, a central field and a vanishing net exterior read can coexist mathematically; it is not a replacement for the native cycle lift.

The actual filtered H36 model admits a compact ring when its signed edge amplitudes obey $Bf=0$ and $r(\omega)=\pm1$. On that eigenspace, $\langle T_\omega f,T_\omega g\rangle=-2r'(\omega)\langle f,g\rangle$. One-edge overlaps therefore have magnitude $1/6$ for equal six-edge rings. An inner and outer ring can be studied via coupled cycle amplitudes rather than an assumed circular force law.

## Research implication
Determine level sets of microscopic intensity and axial read for single and overlapping cycle states. Compare them with the ideal circular envelope using angular Fourier harmonics, rather than treating every drawn circle as a vortex. In particular, separate clockwise/counterclockwise phase winding from geometric rotation and compare filtered and full Flower overlap.

**Verification:** `test_06_sixfold_hub_dark_windings`, `test_14_cycle_lift_metric_and_exterior`.
'''),
('06-trihexagonal-refinement','Trihexagonal refinement', r'''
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
'''),
('07-twelve-direction-junction','Twelve-direction junction', r'''
## Geometric reading
Twelve arms around a common hub appear to connect inner and outer circular registers. The end motifs have three sectors. The diagram preserves these counts and uses a single normalized outer radius; that radius is a design idealization, not a literal projection of the twelve native vectors.

## Algebraic intersection: from four active ports to twelve directions
The two-hop same-sublattice displacements are $q_{ij}=s_i-s_j$ for $i\ne j$. Their twelve values have squared norm 8 and second moment $\sum q q^T=32I$. Their projected directions along $s_1$ give two hexagons offset by $30^\circ$, with radii $R=\sqrt8$ and $r=\sqrt{8/3}$. The projected angular set becomes a regular 12-gon only after normalizing the lengths. The original lattice structure factor satisfies
$$\tau(k)=\frac{1+3\phi(k)}4,\qquad \phi=\tfrac1{12}\sum_{i\ne j}\cos(k\cdot q_{ij}).$$
This is the same $\tau$ that enters the filtered H36 dispersion $(1-r_{\rm port}s_{\rm port})^2-(s_{\rm port}-r_{\rm port})^2\tau=0$. The twelve paths are not twelve new active ports.

## New sixth-order equation
For a unit in-plane wavevector $\hat k$ at angle $\theta$ from one outer ray, write $M_m=\sum(\hat k\cdot q)^m$. Then $M_2=32$, $M_4=160$, and
$$M_6(\theta)=\frac6{32}\left[10(R^6+r^6)+(R^6-r^6)\cos(6\theta)\right].$$
The coefficient follows from the Fourier expansion of $\cos^6\theta$; both hexagons cancel harmonics 2 and 4, but their sixth harmonics have opposite signs. Therefore the projected lattice structure factor for $k=t\hat k$ expands as
$$\tau=1-t^2+\frac5{12}t^4-\frac{M_6(\theta)}{11520}t^6+O(t^8).$$
The normalized twelve-spoke angular pattern hides a genuine sixth-order anisotropy in the native metric. For equal-radius normalized rays, the sixth harmonic would cancel; the original unequal radii matter. This is a potential high-order diagnostic for continuum recruitment.

## New electromagnetic edge dictionary
Pair opposite directed paths into six oriented tetrahedral edges. Let $B$ have columns $e_i-e_j$ for $i<j$, $S$ have rows $s_i$, and define the $6\times3$ matrices
$$D=B^TS,\qquad A_{ij}=s_i\times s_j.$$
They satisfy $D^TD=A^TA=16I$, $D^TA=0$, and $BA=0$. The explicit orthogonal map $U=[D\;A]/4$ identifies the edge-space gradient sector with a polar triplet and its cycle sector with an axial triplet. Under a signed permutation of oriented edges induced by tetrahedral symmetry $R$, this map gives $U^TE_RU=\operatorname{diag}(R,\det(R)R)$. This is much stronger than the observation that there are six electromagnetic components. See [the synthesis](../SYNTHESIS.md) for the duality and Maxwell-symbol extension.

**Verification:** `test_08_tetra_edge_polar_axial_isometry`–`test_12_twelve_direction_structure_factor`.
'''),
('08-sixfold-flower-repeat','Sixfold flower — repeated reference', r'''
## Geometric reading
This supplied reference is the same visible geometric design as plate 05, so its SVG deliberately uses the same construction. It is retained as a separate catalogue entry because it was supplied twice. It is not independent corroboration of a geometric or physical claim.

## Algebraic intersection: observation versus winding
The repeated image motivates a distinction between an identical scalar intensity read and a different complex state. On the sixfold comparator, normalized phase windings $a^{(m)}_j=e^{2\pi imj/6}/\sqrt6$ have identical coordinate intensities $|a_j|^2=1/6$. Their nearest-neighbour current is proportional to $\sin(2\pi m/6)$ and reverses under $m\mapsto6-m$, whereas their eigenfrequency $2\cos(2\pi m/6)$ is unchanged. A scalar picture cannot recover chirality.

The same lesson holds for real native compact modes $u,v$ of identical eigenfrequency: $u\pm i v$ have identical pointwise intensities and opposite signed microscopic currents. The total energy is also unchanged for equal normalization. Their boundary invisibility survives linear superposition if both modes have zero boundary coupling. This is why the GFD pointer needs separate accounting of energy, boundary response and phase-sensitive observables when those quantities matter; a static envelope alone is insufficient to reconstruct the field state.

## Research implication
Calculate projected images of phase-conjugate compact states and compare intensity, axial moments and boundary-current maps. A geometry-only comparison may match both and cannot choose the underlying phase. Use the [first flower chapter](05-sixfold-flower.md) for its geometric construction and the inherited H36 lift.

**Verification:** `test_06_sixfold_hub_dark_windings`, `test_14_cycle_lift_metric_and_exterior`. These checks are shared with plate 05 and not counted twice.
'''),
('09-cube-and-trefoil-ring','Cube and trefoil ring', r'''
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
''')]
# strings above are raw mathematical text; restore Python escape sequences via raw source literals in this generator.
for i,(slug,title,body) in enumerate(chapters,1):
    (P/'chapters'/f'{slug}.md').write_text(f'# Plate {i:02d} — {title}\n\n[Atlas index](../README.md) · [Editable SVG](../figures/{slug}.svg)\n\n![Idealized vector construction](../figures/{slug}.svg)\n\n'+body.strip()+'\n\nSee [source register](../SOURCES.md) for the inherited mathematical context.\n')
