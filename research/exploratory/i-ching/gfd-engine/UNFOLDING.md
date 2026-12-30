# Resolving a port into sixteen child triangles

The resolved interface gives **49 positive overlaps and rank 13**. Its restriction to normalized parent averages recovers the four-channel Flower matrix exactly. The uniform interface also recovers that matrix and has rank four. A test exciting only fine detail distinguishes the two rules at the first time derivative.

## Where the source stops

[Unified Hadamard field dynamics, section 4](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/UNIFIED_HADAMARD_FIELD_DYNAMICS.md#4-exact-overlap-geometry-becomes-a-full-cell-interface-td) specifies opposite lateral routing, a physical central base and overlap areas of two midplane sections. The [upstream verifier](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/verify_unified_flower.py#L29-L59) checks the four primary labels. [Study 19](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer/refine.py) supplies midpoint refinement within a cell.

We add two assumptions. First, each surface tile maps by a similarity onto its assigned section tile, and points on each shared base edge must agree. Second, each section child carries a constant amplitude in a unit-normalized indicator basis. The first assumption fixes a routing, and the second specifies how to turn the geometry into a matrix. Physical dynamics choosing these assumptions remain open.

## Derivation and uniqueness

Let $s_i$ be a TetA tip, $s_i\cdot s_j=4\delta_{ij}-1$, and place the next cell at $s_i$ with identical axes. Its facing tip is locally $-s_i$. The source base has vertices $b_j=(s_i+s_j)/2$ for $j\ne i$. The section plane $s_i\cdot x=3/2$ intersects each segment from $s_i$ to $b_j$ at

$$
Q_j=s_i+\tfrac34(b_j-s_i)=\tfrac18(5s_i+3s_j).
$$

The section centroid is $s_i/2$. The destination section is the image under $x\mapsto s_i-x$.

Take distinct labels $i,j,k,l$. Lateral $j$ has vertices $s_i,b_k,b_l$. Unfolding it into the base plane about the line $b_kb_l$ fixes both hinge points. There are two equilateral third vertices in that plane. One is $b_j$ and overlaps the base. The other is $b_k+b_l-b_j=-s_j$. Only the latter gives a non-overlapping net. The resulting full triangle has corners $-s_j$ for $j\ne i$. Apply the same similarity to all four triangles,

$$
T(U)=s_i/2-\tfrac38(U-s_i/3).
$$

It sends $-s_j$ to $Q_j$ and $b_k$ to $(Q_j+Q_l)/2$. Each lateral maps to the section corner opposite its omitted base vertex, and the base maps to the central triangle. Conversely the shared edge of lateral $j$ and the central section fixes the image of the entire hinge as a set. Intersecting two such hinges fixes the image of each base vertex. Then the free apex of each lateral must map to its assigned $Q_j$. Three noncollinear point correspondences fix each similarity uniquely. This argument uses agreement on the three hinges. The other edges of the net are cut.

Under the transported child labels the lateral permutation is $(i\,j)(k\,l)$. The apex child $i$ goes to section corner $j$, the middle child $j$ becomes $i$, and the two hinge labels interchange because $b_k$ maps to the midpoint of $Q_j,Q_l$. Thus the section child is $u\mathbin{\mathrm{XOR}}i\mathbin{\mathrm{XOR}}j$. On the base the label stays $u$. The engine acts directly on physical coordinates. The test reconstructs the assignment separately from $Q_j$ and the hinge points.

## Exact area and compression

For equal-area section children $A_a$ use

$$
R_{ab}=\frac{|A_a\cap(s_i-A_b)|}{|A_a|}.
$$

The common scale from $T$ cancels. In the unfolded triangle the scaled barycentric coordinates $q_j=3(1-U\cdot s_j)$ sum to 12. Each child is a box in this plane, with interval widths 3. The inverted triangle has coordinates $8-q_j$. Intersect both sets of intervals and call the resulting lower bounds $L_j$ and widths $d_j$. An empty or zero-width interval gives zero weight. Otherwise subtract the lower bounds and clip a simplex at the upper bounds by inclusion-exclusion,

$$
R_{ab}=\frac19\sum_{J\subseteq\{j,k,l\}}(-1)^{|J|}
\left(12-\sum_r L_r-\sum_{r\in J} d_r\right)_+^2 .
$$

Only the final division needs noninteger arithmetic. The three lateral apex children have zero overlap with the opposite section. Removing their rows and columns leaves a $13\times13$ matrix with $\det(9R_{\rm active})=10\,201\,788$. The zero rows describe direct links only. Local dynamics can redistribute amplitude.

Let $E$ distribute one parent coefficient equally over four children with coefficient $1/2$. Since the intersections partition the parent overlap, each parent block sums to four times its coarse weight. Hence

$$
E^\mathsf{T}RE=W=\tfrac19
\begin{pmatrix}
0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6
\end{pmatrix}.
$$

The previous lift $EWE^\mathsf{T}$ couples all 208 child pairs with positive parent overlap. It annihilates every zero-mean child contrast. Both rules use $-\kappa$ times the weight in the Hamiltonian and the transposed block in reverse. Compression alone does not establish equality of trajectories.

## A measurable distinction

The bridge preparation places $+1/\sqrt2$ on the base centre child and $-1/\sqrt2$ on one base corner child, with the rest empty. For their two rows of $9R$ the squared norms are 39 and 15, and the inner product is 10. The neighbouring cell therefore starts with

$$
\lim_{t\to0}\frac{P_{\rm neighbour}(t)}{t^2}
=\frac{39+15-2(10)}{2\cdot9^2}\kappa^2
=\frac{17}{81}\kappa^2.
$$

The same coefficient under uniform coupling vanishes. This comparison probes the surface-to-section rule independently of later intrachamber dynamics.

Run **node interface_test.js**. It checks the overlaps by polygon clipping in the actual midplane, the determinant by integer elimination, all 24 label permutations, compression, the bridge coefficient, reciprocity and conservation across 17 cells, and snapshot migration. Version 1 snapshots use uniform coupling and port zero. Version 2 records both choices.
