# Plate 04 — Trisected cube network

[Atlas index](../README.md) · [Editable SVG](../figures/04-trisected-cube-network.svg)

![Idealized vector construction](../figures/04-trisected-cube-network.svg)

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

## Further algebra and relation to GFD

**Any subdivision, in closed form [T].** Put $m$ interior sites on each edge of a cube whose corners have degree $D$. Eliminating the interior sites gives a Schur complement on the corners that depends only on the cube's adjacency, so the spectrum is

$$zU_m(z/2)-D\,U_{m-1}(z/2)=D-2j\quad\text{(Walsh grade $j$, multiplicity $\tbinom Dj$)},$$

together with the interior roots of $U_m(z/2)=0$, each four times (the number of edges minus corners). Here $U_m$ is the Chebyshev polynomial of the second kind. This was checked against the full graphs for $m=1,2,3$.

**The 4 in $z^3-4z$ is $K$ [T].** For trisection, $m=2$, the map is $zU_2-DU_1=z^3-(D+1)z$. With $D=3$ corners meeting at each vertex, the coefficient is $D+1=K=4$. It follows from the cube, not from counting.

**Registration never mixes Walsh grades [T].** The corner response is diagonal in the Walsh basis, with eigenvalue $\dfrac{z^3-4z-(3-2j)}{z^2-1}$ on grade $j$. Eliminating hidden sites changes how strongly each grade responds at each frequency, but never mixes one grade with another.

**Relation to GFD.** In Proof 26 a closed child registers by its boundary record and is not reopened. In this exact model, the record a subdivided cell leaves on its corners is a function of the cube's Walsh grades alone, grade by grade. This is edge subdivision, not the Triforce subdivision of faces; it is a solvable testbed for registration, not a derivation of it.

**Tests:** `test_04_general_subdivision_spectrum`, `test_04_trisection_map_is_z_cubed_minus_K_z`, `test_04_registration_never_mixes_walsh_grades`.

See [source register](../SOURCES.md) for the inherited mathematical context.
