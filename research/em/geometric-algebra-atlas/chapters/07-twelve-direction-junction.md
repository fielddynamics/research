# Plate 07 — Twelve-direction junction

[Atlas index](../README.md) · [Editable SVG](../figures/07-twelve-direction-junction.svg)

![Idealized vector construction](../figures/07-twelve-direction-junction.svg)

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

**Verification:** `test_08_tetra_edge_polar_axial_isometry`–`test_12_twelve_direction_structure_factor`, `test_17_sixfold_anisotropy_in_structure_factor`.

See [source register](../SOURCES.md) for the inherited mathematical context.
