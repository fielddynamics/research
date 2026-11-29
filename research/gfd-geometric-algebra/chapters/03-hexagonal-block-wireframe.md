# Plate 03 — Hexagonal block wireframe

[Atlas index](../README.md) · [Editable SVG](../figures/03-hexagonal-block-wireframe.svg)

![Idealized vector construction](../figures/03-hexagonal-block-wireframe.svg)

## Geometric reading
A hexagonal frame encloses an angular, stepped, block-like structure with three-dimensional visual cues. The exact interior connectivity is ambiguous; the plate reconstructs the stepped silhouette with a central isometric cube candidate. It is not a claim that every interior segment is an edge of a cube.

## Algebraic intersection
In the $[111]$ projection, the positive-coordinate faces of $[-1,1]^3$ project into three rhombi. Each side is $2\sqrt{2/3}$, the two generating side vectors have mutual cosine $-1/2$, and each area is $4/\sqrt3$. Their sum $4\sqrt3$ equals the area of the outer regular hexagon, whose radius is $\sqrt{8/3}$. The three faces can therefore appear as a filled hexagonal block without three independent spatial chambers.

In the eight-corner GFD Walsh dictionary, let $X_i$ flip bit $i$ and $A_1=X_1+X_2+X_3$. Since the flips commute, the eigenvalues are $3-2|b|$ on Walsh character $\chi_b$, with multiplicities $1,3,3,1$. The antipodal pair maps to the same planar coordinate, but the two associated vectors in the eight-dimensional space remain independent. The omitted depth is an algebraic degree of freedom, not evidence that it is time or TetB's physical location.

A useful extension is to distinguish the visible surface graph (three rhombi and only three centre spokes) from the all-edge projection (six spokes) and from the actual cube graph. They have different adjacency matrices. Plate 04 develops the exact Schur complement needed to restore a hidden coordinate. Reconstructing the actual stepped pattern would require segment correspondences and rectification of the supplied view.

**Verification:** `test_03_cube_projection_area_and_hidden_coordinate`, `test_05_axial_quotient_schur`.

## Further algebra and relation to GFD

**Each cube face carries one edge of each tetrahedron [T].** Every face of the cube has two diagonals. One joins two TetA corners and is an edge of TetA; the other joins two TetB corners and is an edge of TetB. They cross at right angles at the centre of the face. In the Clifford labels, the link between the ends of each diagonal is the face's own bivector: $e_{23}$ for the two faces normal to $x$, $e_{13}$ for $y$, $e_{12}$ for $z$. So the six faces correspond one to one to the six edges of TetA, and to the six edges of TetB, and opposite faces correspond to opposite edges, which share one axis.

**Relation to GFD.** The three rhombi this plate shows are three planes of rotation, $e_{23}$, $e_{13}$ and $e_{12}$: the three components of $\mathbf B$ in the cube's algebra. Each holds one edge of each tetrahedron. This places [Plate 07](07-twelve-direction-junction.md)'s edge field on the cube: the six edges of a tetrahedron, which carry one field $F$, are the six faces of the cube that encloses it. The hidden three faces are the same three planes seen from the other side.

**Vortex reading.** A bivector is a plane of rotation, so each face is one plane of circulation, crossed by one edge of each tetrahedron.

**Test:** `test_03_faces_hold_one_edge_of_each_tetrahedron`.

See [source register](../SOURCES.md) for the inherited mathematical context.


## Algebraic investigation — Recovering the hidden coordinate dynamically

Let $h=(e_{---}-e_{+++})/\sqrt2$, $P=I-hh^T$ and $A$ be cube adjacency. Then $Ph=0$, but $\|PAh\|^2=3$. The stacked observation $[P;PA]$ has rank eight: a static merged projection loses one degree, while the first derivative of the read under $i\dot x=Ax$ restores it. Explicitly $h^Tx=(PAh)^T(PAx-PAPx)/3$. This is a candidate observation principle for GFD closure, not evidence of observational access to TetB. It depends on the chosen cube comparator and availability of complex derivative data.

**Verification:** `test_chapter_investigations.py`, task 03. The analytical extension uses the model and geometry specified above.


## Second investigation — The time-separated information content of a projected cube

**Question.** The cube-like block can display a common centre while concealing the difference of two axial vertices. Can the visible dynamics recover that difference? We now calculate the complete finite-time conditioning of this observation, not merely its formal rank.

### 1. Walsh decomposition of the missing coordinate

Take cube adjacency $A=X_1+X_2+X_3$. Let $h=(e_{---}-e_{+++})/\sqrt2$ and $P=I-hh^T$. The normalized Walsh expansion of $h$ is supported only on odd grades: three grade-one characters with eigenvalue 1 and one grade-three character with eigenvalue -3. Each coefficient has squared magnitude $1/4$. Therefore

$$c(t)=h^*e^{-itA}h=\frac34e^{-it}+\frac14e^{3it},$$

$$|c(t)|^2=1-\frac34\sin^2(2t).$$

This follows directly from the eight-corner Walsh algebra in `gfd_algebra.py`. It makes no assignment of the eliminated difference to physical time or to a chamber hidden from observation.

### 2. Optimal separation of two coherent reads

Suppose the complex projected amplitude is measured twice, at 0 and $t$, with the comparator Hamiltonian known. The measurement Gram matrix is

$$G_2=P+e^{itA}Pe^{-itA}=2I-hh^*-h_t h_t^*,\quad h_t=e^{itA}h.$$

The last two projectors have nonzero eigenvalues $1\pm|c(t)|$. Hence the exact observation spectrum is

$$\{2\ (6\text{ times}),\ 1+|c(t)|,\ 1-|c(t)|\}.$$

The weakest observable direction is best resolved at $t=\pi/4$ modulo $\pi/2$, where its Gram eigenvalue is $1/2$. At multiples of $\pi/2$ the missing coordinate is invisible again, despite having taken two reads. The best singular-value condition number is $\sqrt{2/(1/2)}=2$. The original derivative reconstruction $\|PAh\|^2=3$ is the infinitesimal limit: $1-|c(t)|\sim3t^2/2$.

![Conditioning of projected reads](../figures/advanced-03.svg)

### 3. Generalization to repeated reads

For $m$ observations at times $t_j$, $G_m=mI-\sum_jh_{t_j}h_{t_j}^*$. All missing directions lie in a two-dimensional subspace spanned by the normalized grade-one projection of $h$ and the grade-three character. In that basis the sum of missing projectors has diagonal $(3m/4,m/4)$ and off-diagonal proportional to $\sum_j e^{4it_j}$. Its largest eigenvalue is at least $3m/4$, so $\lambda_{\min}(G_m)\le m/4$. The bound is attained by phases with $\sum_j e^{4it_j}=0$. In particular more samples improve absolute conditioning but cannot make this observation isotropic. This follows by a two-by-two eigenvalue calculation and gives an explicit sampling design within this comparator.

### 4. Intersection with GFD

This is an example of the difference between **coordinate visibility, dynamic observability and physical accessibility**. Proof 26's lossless closure read can retain a missing coordinate through a calibrated dynamical observation or a Schur response (Chapter 04). A visually complete projected envelope alone supplies neither. The finite-time example also illustrates why repeated read schedules cannot be justified solely by address coverage. All time variables here are dimensionless graph evolution parameters. The measurement premise is access to complex projected amplitudes, not mere image intensities, and the cube comparator is not the native H36 Hamiltonian. The next extension would apply the same Gram calculation to H36 Origin and port histories with unknown neighbour inputs.

**Reproduce:** `test_03_finite_time_observability` compares the formula with a full matrix exponential; `test_03_multiple_read_bound` checks optimal schedules with 2, 3 and 5 samples; see also the previous first-derivative reconstruction test.

