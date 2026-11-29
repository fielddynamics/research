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


## Algebraic investigation — Arbitrary edge refinement and exact closure

For an edge split into $n$ bonds define $U_0=1,U_1=z,U_j=zU_{j-1}-U_{j-2}$ (Chebyshev polynomials at $z/2$). The interior chain resolvent has diagonal endpoint $U_{n-2}/U_{n-1}$ and opposite endpoint $1/U_{n-1}$ by tridiagonal cofactors. Hence $K_n=[(zU_{n-1}-3U_{n-2})I-A_\square]/U_{n-1}$. The determinant is $U_{n-1}^4\det[(zU_{n-1}-3U_{n-2})I-A_\square]$, by Schur elimination of twelve chains; extend polynomially at poles. For $n=3$ this reproduces the chapter's cubic. This gives an exact family of frequency-dependent closure pointers; it does not establish a physical subdivision clock or the native Triforce recursion.

**Verification:** `test_chapter_investigations.py`, task 04. The analytical extension uses the model and geometry specified above.


## Second investigation — Exceptional modes and the static limit of recursive spectral closure

**Question.** The ideal 31-position diagram hides one axial coordinate and has a chain of subdivisions on every edge. We previously obtained a rational boundary response, but the denominator vanishes at a family of internal chain frequencies. What information actually disappears at these poles?

### 1. All exceptional frequencies

Let each cube edge contain $n$ unit bonds, so the graph has $8+12(n-1)$ vertices. At an interior chain pole

$$z_k=2\cos(k\pi/n),\quad k=1,\ldots,n-1,$$

put zero amplitude on the eight original vertices and on edge $e$ use

$$\psi_e(j)=f_e\sin(k\pi j/n),\qquad j=1,\ldots,n-1.$$

The interior recurrence is exactly the eigen-equation. The original vertices impose a signed incidence condition $B_k f=0$, with entries 1 at the edge's initial vertex and $(-1)^{k+1}$ at its terminal vertex. For even $k$ this is ordinary oriented incidence; for odd $k$ it is unsigned incidence. The cube is connected and bipartite, so both have rank seven (a sign flip on one bipartition relates their ranks). Therefore there are exactly five independent zero-boundary modes at each pole.

The full multiplicity follows from the previous polynomial $U_{n-1}^4\det(p_n(z)I-A_\square)$, $p_n=zU_{n-1}-3U_{n-2}$. At $z_k$, $p_n=3(-1)^k$, an extremal simple cube eigenvalue. Chebyshev differentiation gives $p_n'(z_k)=-z_kU'_{n-1}(z_k)/2$. Thus for nonzero poles the extra factor is simple: the full multiplicity is five. When $n=2m$ and $k=m$, $z_k=0$ and the first nonzero term of $p_n-p_n(0)$ has coefficient $(-1)^{m-1}m(3m-1)/2$ at $z^2$. Hence the zero-frequency multiplicity is six. Its extra eigenstate has original-vertex values satisfying $\psi_v=(-1)^k\psi_u$ across each cube edge and interior amplitudes $\psi_u\cos(\pi j/2)$. It is visible at the retained vertices.

![Exceptional frequencies of subdivided cubes](../figures/advanced-04.svg)

The distinction is particularly relevant to Chapter 05: these are compact cycle modes invisible to the retained vertex read, but now realized inside a finite refined cube, not in the filtered H36 diamond lattice. Both use an incidence kernel; their frequencies and physical premises are different.

### 2. Static potential closure is a different operator

For the graph Laplacian $L=\operatorname{diag}(\deg)-A$ with unit conductances, fixing endpoint potentials on one chain minimizes its energy at the linear interpolation $\phi_j=(1-j/n)\phi_u+(j/n)\phi_v$. Substitution yields $\sum_{j=0}^{n-1}(\phi_{j+1}-\phi_j)^2=(\phi_v-\phi_u)^2/n$. Consequently exact static elimination on the cube gives

$$L_{\rm eff}=\frac1n(3I-A_\square).$$

This is distinct from setting the spectral variable $z=0$ in the adjacency resolvent. An equal-conductance path series reduces boundary stiffness, but not by the same rule as the wave's spectral decimation. To preserve a physical continuum conductivity upon mesh refinement, conductances must be normalized for the geometric cell sizes; topology alone does not prescribe that normalization.

### 3. Intersection with GFD

The combination of the rational spectral response, exceptional internal inventory, and exact static conductance is a useful model for a closure pointer that tracks more than one type of response. Proof 26's Schur construction should not be interpreted as retaining every internal eigenmode; dark residues can disappear. Chapter 11's gravitational settlement is variational and uses a scalar potential, so static rather than adjacency-frequency elimination is the directly comparable construction. The next problem is to construct a nonlinear tetrahedral settlement boundary operator under actual Triforce refinement and quantify its scale-dependent coefficients. Neither an edge refinement frequency nor its integer pole multiplicity establishes a physical timing rule.

**Reproduce:** `test_04_pole_modes` explicitly constructs the five internal modes at each chain pole for $n=2,\ldots,8$, checks the sixth at zero, and independently diagonalizes each graph; `test_04_static_laplacian_decimation` computes the static Schur complement for four lengths.

