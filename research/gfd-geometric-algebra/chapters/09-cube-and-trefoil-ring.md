# Plate 09 — Cube and trefoil ring

[Atlas index](../README.md) · [Editable SVG](../figures/09-cube-and-trefoil-ring.svg)

![Idealized vector construction](../figures/09-cube-and-trefoil-ring.svg)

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

## Further algebra and relation to GFD

**The cube's corners are a Fano plane [T].** Take the seven corners other than the scalar 1, and call three of them a line when one is the product of the other two, up to sign. That gives the seven points and seven lines of the Fano plane, $\mathrm{PG}(2,2)$. TetA's three bivector corners form one line: they close under multiplication, as the units of the quaternions do. TetB's four corners contain no line at all. The threefold rotation about the $1$–$I$ axis preserves every structure here.

**Proof 26's plane is three Fano planes [T].** Proof 26's 21 invariant directions are the points of $\mathrm{PG}(2,4)$, counted $1+4+16$, which is $f(4,+1)=1+K+K^2$. That plane splits into three disjoint Fano planes (Baer subplanes), one of which is its binary points: $21=7+7+7$.

**Relation to GFD.** The incidence geometry of one cube's corners sits inside Proof 26's 21 directions three times over. The two threefold operations differ, though. This plate's is a rotation of the cube's axes; Proof 26's is multiplication by a cube root of unity in the field of four elements. The partition is an exact fact about the two planes, not an identification of either with physics.

**Tests:** `test_09_fano_plane_on_the_cube`, `test_09_proof26_plane_is_three_fano_planes`.

See [source register](../SOURCES.md) for the inherited mathematical context.


## Algebraic investigation — Pair Gram versus collective overlap

For three unit disks at equilateral separation one, the Gram matrix is $C=(\pi-A_2)I+A_2\mathbf1\mathbf1^T$. Its common eigenvalue is $\pi+2A_2$ and its contrast eigenvalue is $\pi-A_2$ twice. The triple intersection is instead $A_3=(\pi-\sqrt3)/2$; it enters the cubic occupancy moment. If $n(x)=\sum_i1_{D_i}(x)$, then $\int n^2=3\pi+6A_2$ and $\int n^3=3\pi+18A_2+6A_3$. The latter distinguishes genuine three-way overlap from a quadratic pair response. This motivates comparing quadratic EM hopping with collective nonlinear settlement, but does not derive the GFD vacancy law or coupling constants. Independent vertical quadrature verifies the triple area.

**Verification:** `test_chapter_investigations.py`, task 09. The analytical extension uses the model and geometry specified above.


## Second investigation — Deriving the nonlinear common/contrast energy of a trefoil

**Question.** The repeated three-lobed motifs surrounding a cube-like centre invite a distinction between pairwise overlap and collective overlap. Rather than merely calculating areas, derive an exact nonlinear interaction for complex amplitudes occupying three overlapping disks, then see which part could resemble the common/contrast algebra of GFD.

### 1. Integrate an actual geometry-dependent energy

Use the previously defined ideal trefoil: three unit disks $D_i$ with centres at equilateral separation one. Let $A_2$ and $A_3$ be the pair and triple intersection areas from the earlier derivation. There are three regions of exactly one particular disk with area $u=\pi-2A_2+A_3$, three regions of exactly a particular pair with area $v=A_2-A_3=\pi/6$, and one triple region of area $w=A_3$. For complex amplitudes $a_i$, define the model field $f(x)=\sum_i a_i1_{D_i}(x)$ and candidate quartic overlap energy $E_4=\int |f|^4dx$. The exact occupancy decomposition gives

$$\boxed{E_4=u\sum_i|a_i|^4+v\sum_{i<j}|a_i+a_j|^4+w|a_1+a_2+a_3|^4.}$$

Here no kernel weights are fitted: they follow from the assumed unit-disk geometry. The quartic law is a new comparator, not the inherited constitutive potential. Independent vertical interval quadrature evaluates the spatial integral for real and complex examples; this tests the formula without using pair/triple areas inside the integrator.

### 2. A surprising cancellation in the contrast sector

Suppose $a_1+a_2+a_3=0$. Then $a_i+a_j=-a_k$, and $u+v=\pi-A_2$. The triple area cancels **exactly**, even though the three disks overlap physically. For any positive exponent $p$, the corresponding $\int|f|^p$ reduces to $(\pi-A_2)\sum_i|a_i|^p$. For the quartic case define $s=a^*a$ and $p_c=a^Ta$. In a real orthonormal basis of the zero-sum two-plane, the three amplitude coordinates form a tight equilateral frame. Its fourth moment gives

$$\sum_i|a_i|^4=\frac{2s^2+|p_c|^2}{6}.$$

Thus the zero-sum quartic energy is bounded at fixed $s$ by $(\pi-A_2)s^2/3\le E_4\le(\pi-A_2)s^2/2$. Circular complex contrast states, with $p_c=0$, attain the lower bound; real contrasts up to global phase attain the upper. This parallels Chapter 10's complex orientation ellipse but in a two-dimensional contrast space, with a distinct energy law. It is not evidence that physical vortices minimize this quartic energy.

### 3. Coupling the common and contrast amplitudes

For real $a_i=t+x_i$, $\sum_i x_i=0$, expand the exact energy:

$$\begin{aligned}E_4={}&(3u+48v+81w)t^4\\&+(6u+24v)t^2\|x\|^2\\&+(4u-8v)t\sum_i x_i^3\\&+(u+v)\sum_i x_i^4.\end{aligned}$$

On the real contrast plane, $\sum x_i^4=\|x\|^4/2$, while in angular coordinates $x_i=\sqrt{2/3}\,r\cos(\theta+2\pi i/3)$ the cubic sum is $r^3\cos3\theta/\sqrt6$. Therefore a nonzero common amplitude introduces a genuine threefold anisotropy through the mixed term. For this trefoil $4u-8v\simeq1.369706513$ and $3u+48v+81w\simeq86.388058531$. The full energy respects simultaneous reversal of all amplitudes; a fixed common amplitude need not respect reversal of the contrasts alone.

![Common-amplitude-induced angular response](../figures/advanced-09.svg)

### 4. Intersection with GFD

The cancellation provides a concrete example of why a contrast-only observation can be blind to collective overlap, even for a nonlinear energy. A common mode can recover sensitivity to the triple region and introduces symmetry-allowed terms absent in a purely radial vacancy law. Proof 27 chooses a shared isotropic quadratic capacity and derives a radial constitutive energy conditionally; threefold geometric symmetry alone does not select that energy. This calculation therefore supplies an alternative overlap construction to explore, not a competing gravitational law. It also ties the common and contrast sectors to Chapter 02's signed interface and Chapter 06's threefold representation, while keeping them distinct. The next experiment is to evaluate corresponding moments of the *actual subtriangle eigenmodes* and compare the resulting mixed coefficient with the native core-loading response.

**Reproduce:** `test_09_trefoil_quartic_geometry` and `test_09_common_contrast_mixed_term`. The unobserved portions of the supplied geometry remain idealized; the calculations are for the stated disk construction only.

