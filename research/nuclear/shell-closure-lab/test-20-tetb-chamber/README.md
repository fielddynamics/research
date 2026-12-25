# Test 20 · Can the exterior see every contact in TetB?

**Completed. Exact incidence counts and finite optimization under a proposed resonant contact rule.**

[Protocol](PROTOCOL.md) · [Verifier](verify_chamber.py) · [Figure PDF](chamber.pdf) · [Counts](geometry.csv) · [All contacts](contacts.csv) · [Every occupancy](packing.csv) · [Checks](results.json)

## Hypothesis

The faces could be traces of a single recursively occupied chamber. The familiar planar gasket retains three half-size corner triangles. In a tetrahedron the analogous construction retains four half-size corner tetrahedra. With each refinement a single exterior face shows three surviving children, while the chamber has four. Nothing about the outline fixes a temporal filling order.

[Proof 23](https://github.com/fielddynamics/research/tree/e2b5cd41c63301abad76d9f1881c518dff9cb732/proofs/recursive-triforce-closure) instead subdivides each face into four triangles including the center. Its paired face register has $4\times4^2=64$ entries. [Proof 26](https://github.com/fielddynamics/research/tree/e2b5cd41c63301abad76d9f1881c518dff9cb732/proofs/recursive-field-closure-response) distinguishes the register from the state. The present chamber uses $4^3=64$ words. Its contact graph is exactly the Sierpiński graph $S(3,4)$ already used in the repository's [recursive quartets](https://github.com/fielddynamics/research/blob/main/research/isobar-contrast/RECURSIVE_QUARTETS.md) and Test 01. Here we derive which of its couplings are interior and optimize over unrestricted configurations.

![A Sierpiński face, the first chamber division and the deeper junctions](chamber.png)

## Geometry · A reason to start with the chamber

Let $v_i$ be the four sign triples of product −1, the tips of TetB, with TetB their convex hull and TetA, the upright tetrahedron, its inversion. Write $x=\sum_i\lambda_i v_i$ with nonnegative coordinates summing to one. Since $\sum_i v_i=0$, the barycentric coordinates of $x$ in the inverted tetrahedron are $1/2-\lambda_i$. Thus

$$x\in B\cap A\quad\Longleftrightarrow\quad\max_i \lambda_i\le1/2\quad (x\in B).$$

That central octahedron is precisely the region set aside at the first split. The four closed corner regions $\lambda_i\ge1/2$ are the images of $B$ under $x\mapsto(x+v_i)/2$. Their union is the closure of the part of B outside A. Boundaries are shared. Interpreting the overlap as an interface and repeating the split internally are additional assumptions. After $d$ steps the total retained volume fraction is $2^{-d}$. This is a sparse scaffold with limiting dimension two embedded in three dimensions.

**Lattice restriction.** The midpoint lattice of Proof 23 has maximal complete dyadic depth two. Only 34 of the 130 distinct depth-three vertices lie on that lattice. The 12 new interior junctions are all off it. This lab treats the diagram as a possible connectivity of resonance states. A literal finer spatial lattice would require additional physics.

## Exact count and a discriminating example

A cell word $i_1\ldots i_d$ denotes the four vertices $(\sum_{t=1}^d2^{d-t}e_{i_t}+e_j)/2^d$ in barycentric coordinates. It touches exterior face $l$ precisely when the word omits $l$. Each face therefore sees $3^d$ cells with overlaps between faces.

| Depth | Cells | Per face | Cells touching no outer face | All contacts | Interior contacts |
|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 3 | 0 | 6 | 0 |
| 2 | 16 | 9 | 0 | 30 | 0 |
| 3 | 64 | 27 | 0 | 126 | 12 |
| 4 | 256 | 81 | 24 | 510 | 120 |

Every pair of children of a parent meets at one point. The contact recursion is $E_d=4E_{d-1}+6$, giving $2(4^d-1)$. Each exterior face has $3(3^d-1)/2$ planar contacts. Subtract the double count of $2^d-1$ contacts along each of six edges. At depth three this gives 114 exterior contacts. The other 12 have coordinates given by the permutations of $(4,2,1,1)/8$. They lie on the internal octahedron's triangular faces, three per face. They are internal to B despite every small tetrahedron reaching its exterior.

Use a unit cost for each contact between an occupied and an unoccupied cell. The configurations {012, 013} and {012, 023} use base-four labels. Both have six unlike exterior contacts. In the first arrangement the occupied cells share a buried contact. In the second they leave two different buried contacts unmatched. The full scores are **6 and 8**. This distinguishes the two cost laws at the same total occupancy. It does not establish that arbitrary boundary measurements lose all interior information.

The deletion control keeps the cells and removes 12 links. A separate count on a fully tiled two-level tetrahedron surface with shared-edge adjacency gives 96 links. The latter is a different graph, and no optimality comparison against that mesh is claimed.

## Which modes can detect the difference?

For the 12 removed links $ij$, stack the rows $e_i-e_j$ into $M$. They are disjoint pairs. Hence $MM^T=2I$ and $P=M^TM/2$ is a rank-12 projector. For any real amplitude vector $b$ the change in the quadratic contact cost is exactly $2\|Pb\|^2$. This result also holds for complex amplitudes with squared magnitudes.

Each link joins siblings in one terminal quartet. Its difference lies entirely in the finest detail space. Simultaneous cyclic rotation fixing digit 0 permutes the links in four triples. With $Q=(I+R+R^2)/3$ the projector $QP$ has rank four. Thus **four of the 16 invariant fine directions** are sensitive to the added cost, with a 12-dimensional orthogonal complement within that grade. The script clears denominators and checks idempotence, traces, containment and orthogonality over integers. These four directions are distinct from the middle grade of rank four.

## Packing · Allow the current configuration to rearrange

For $k$ occupied cells minimize the cut $\sum_{ij}(b_i-b_j)^2$ over binary states with $\sum_i b_i=k$. Also maximize occupied contacts $\sum_{ij}b_i b_j$ separately. The optimizer uses no walk order. Each recursive child exports its count and the bits on the four extreme cells. All connections to other children use just these bits. For every state keep the best partial value, number of ties and one witness. When joining siblings add the cost of each newly completed link once. Induction over the tree proves the recurrence exact. Brute force through 16 cells checks both values and degeneracies. The table encodes witnesses as hexadecimal masks with bit zero for 000.

- On the full graph the first $k$ words in ordinary base-four order achieve both optima for all 65 counts. The cut question is a finite edge-isoperimetric problem on a Sierpiński graph. There is no claim of a new general isoperimetric theorem.
- Removing the interior contacts changes the minimum cut at 36 counts. The prefix misses the minimum at 16 counts and the contact maximum at 10. At $k=2$ the exterior minimum is four and the prefix gives five.
- Apart from complements, the smallest positive cut of three occurs only at 1, 4 and 16. There are exactly four minimizers at each. At 16 each is one complete corner. Its four quartets contribute $4\times6=24$ occupied contacts and six more join the quartets. The exterior control has 27 occupied contacts and the same minimum cut of three.
- The first two depths have no interior-only contacts. A complete 16-cell chamber at depth two differs from 16 occupied cells within a 64-cell chamber. The latter has three links to empty siblings.

## Summary and reproduction

A sequential walk can emerge as one optimal representative of a history-independent problem here. The model supplies neither a unique walk nor a rule assigning protons, neutrons or alpha clusters to addresses. A cost depending only on total $k=A$ would cancel in every Test 13 contrast. A discriminating nuclear calculation needs species-dependent amplitudes or a derived response on the four sensitive modes. No mass prediction or physical preference follows from the combinatorics alone.

Run `python test-20-tetb-chamber/verify_chamber.py --plot` from the lab root with NumPy and Matplotlib.
