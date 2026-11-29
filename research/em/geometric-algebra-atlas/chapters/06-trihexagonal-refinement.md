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


## Algebraic investigation — Orthogonal four-child multiresolution read

At depth $d$ there are $4^d$ leaves. Use one normalized common vector and three normalized Hadamard contrasts at each internal parent, extended constantly over each child subtree. Different levels are orthogonal because a finer contrast sums to zero within its parent. The dimension is $1+3\sum_{j=0}^{d-1}4^j=4^d$. At depth three the contrast increments are $3,12,48$, not $1,4,16$; the latter count parents. This is an exact hierarchical read distinct from a global tensor Walsh transform, although both are orthogonal and related by a change of basis. It clarifies what a four-child read can retain for Proof 26 and the three-sweep research without identifying the physical schedule.

**Verification:** `test_chapter_investigations.py`, task 06. The analytical extension uses the model and geometry specified above.


## Second investigation — Reflection structure of the 21 invariant contrasts

**Question.** The triangular clusters suggest a repeated four-child geometry and a threefold rotation. Proof 23 establishes an actual simultaneous address action; Proof 26 uses its rotation-invariant nonconstant subspace. What additional information is present if we preserve reflection parity as well?

### 1. Exact representation from the inherited address action

Use words $(i_1,\ldots,i_d)\in\{0,1,2,3\}^d$, where $d=3$ means face, child and grandchild (two refinement steps after the face). This is Proof 23's address system, not a new interpretation of physical channel count. Select axis 0. Let $R$ cycle labels 1,2,3, and $M$ swap 1,2 while fixing 0,3. Both act simultaneously on all indices. They obey $R^3=M^2=I$, $MRM=R^{-1}$. Let

$$Q=(I+R+R^2)/3,\qquad Q_\pm=Q(I\pm M)/2.$$

The two projections are orthogonal, because $M$ commutes with $Q$. Fixed-word counts are $4^d$ for the identity, 1 for either nontrivial rotation, and $2^d$ for each reflection. Taking traces gives

$$\boxed{\dim Q_\pm=\frac{4^d+2\pm3\,2^d}{6}.}$$

At $d=3$ the rotation-invariant space has dimension 22 (Proof 26), and splits into 15 even and seven odd. Removing the common constant direction subtracts one from the even sector only. Therefore

$$\boxed{21=14_{\rm even}+7_{\rm odd}.}$$

Successive prefix-detail grades have the following dimensions; the prefix projectors commute with both symmetries because they average over all descendants in each prefix.

| Grade | Rotation invariant | Reflection even | Reflection odd |
|---|---:|---:|---:|
| Face | 1 | 1 | 0 |
| Child | 4 | 3 | 1 |
| Grandchild | 16 | 10 | 6 |
| Total | 21 | 14 | 7 |

![Reflection-resolved invariant contrasts](../figures/advanced-06.svg)

This does not replace the 1/4/16 split or the determinant premise. It refines the representation. A reflection-invariant **linear** scalar read on the rotation-invariant space annihilates the seven odd contrasts; their squared norms can still contribute to a nonlinear scalar read. Rotational invariance and reflection invariance are not interchangeable.

### 2. Intersecting physical pointing with reflection

Proof 23's physical pointing operator at three address indices is diagonal with sign $(-1)^{[j=i]+[k=i]}$. It commutes with the full simultaneous permutation action. Its signed trace in the entire 64-space is $40-24=16$, and in either nontrivial rotation the sole fixed word has positive sign. A reflection fixes two labels, and for each fixed face the sum of pointing signs over its four fixed children/grandchildren is $(1-1)^2=0$. Thus $\operatorname{tr}(Q\,\Pi)=6$ and $\operatorname{tr}(Q_+\Pi)=\operatorname{tr}(Q_-\Pi)=3$, where $\Pi$ denotes pointing. This gives 9 positive and 6 negative directions in the even sector, and 5 positive and 2 negative in the odd sector.

After removing the constant direction, the remaining mean-orthogonal space has a mixed pointing eigenvalue $-1/4$ (Proof 26). Since the mean belongs to the reflection-even sector, the separate compressed spectra are

$$Q_{+,0}:\quad (+1)^8,\ (-1)^5,\ -1/4;\qquad Q_-:\quad (+1)^5,\ (-1)^2.$$

Their union is exactly Proof 26's thirteen positive, seven negative, and one mixed eigenvalue. This also distinguishes the abstract depth grading from physical pointing. The first numerical expectation for the separate signed traces was incorrect (5,1); counting fixed words and independently evaluating the two projectors gives the correct (3,3). That correction is retained in the audit.

### 3. A stronger distinction than matching 10/6 counts

At a fixed face, the two-child pointing split is 10/6, the same dimensions as symmetric/antisymmetric four-by-four tensors. However under the reflection swapping two corners, the traces of the pointing-even and pointing-odd spaces are 2 and 2. The symmetric and exterior-square tensor traces are 4 and 0: for the child permutation $U$, $\operatorname{tr}U=2$, $\operatorname{tr}U^2=4$, so the two traces are $(2^2\pm4)/2$. Equal dimensions but different characters rule out an equivariant identification under this reflection. This is a concrete obstruction to inferring torsion carriers from the 40/24 numerical partition alone.

### 4. Intersection with GFD

This chapter now connects the visual threefold geometry to the exact inherited address representation rather than a generic threefold ring. The odd seven-dimensional sector supplies a well-defined signed contrast read distinct from the even sector. The symmetry does not say that it is physically axial, hidden in TetB, or a necessary contributor to gravitational normalization. The natural next question is whether the actual intercell transport commutes with these projectors and whether complete registration retains the reflection-odd information through a linear or quadratic record. This can be tested only after establishing an operator on the actual 64 addresses, not by identifying them with H36 coordinates.

**Reproduce:** `test_06_rotation_reflection_split`, `test_06_pointing_not_tensor_transpose`, `test_06_signed_compression_matches_proof26`. Source: [Proof 23](https://github.com/fielddynamics/research/tree/main/proofs/recursive-triforce-closure), [Proof 26](https://github.com/fielddynamics/research/blob/main/proofs/recursive-field-closure-response/PROOF_26.md).

