# Two sixfold patterns and a signed Hadamard read

**Geometric study · 13 December 2026**
The strongest shared feature is a hexagon surrounded by a near doubling of its radius along the same six rays. The six directions *between* the rays are where the two photographs differ. A single triangular grid plus a radial move of its six side midpoints is one way to draw both arrangements.

![Comparison of the manual landmarks and the exact lattice](comparison.png)

## 1. Testing the outer positions

A regular hexagon of circumradius 2 has side midpoints at radius $2\cos(30^\circ)=\sqrt3$. Moving those midpoints out to the circumcircle preserves the twelve directions and changes only the radius. The required scale factor is $2/\sqrt3$, an increase of 15.47%.

For each inline photograph I estimated six inner landmarks by eye, in clockwise order starting near the top. In A these are the six split disks. In B these are the six junctions around the central flower. Fitting an affine map from a regular unit hexagon to these landmarks accounts approximately for camera angle and scale. The outer positions were excluded from that fit. I then mapped the outer estimates back to the normalized plane.

| Measure in units of the inner radius | A, circular motifs | B, linked petals |
|:--|--:|--:|
| Median of the six main outer radii | 1.96 | 2.00 |
| Median of the six intermediate radii | 1.96 | 1.70 |
| RMS distance of intermediate marks from the circle model | 0.070 | 0.314 |
| RMS distance of intermediate marks from the lattice model | 0.229 | 0.071 |

RMS is the square root of the mean squared two-dimensional distance to the corresponding predicted points, including any angular displacement. The comparison uses the larger intermediate perimeter dots in A and the intermediate junctions in B. The fitted inner hexagon cannot independently establish the geometry assumed in fitting it.

**Limitations.** These are hand-selected estimates from the displayed images. There was no survey or calibrated camera model. In B the lower-right outer landmark is particularly uncertain and lies about 0.53 unit from its predicted location. It is retained in the diagram. The ordering of the two models on the intermediate marks survives a projective fit and leaving any one intermediate point out. Those checks do not account for misidentified features. The curves, small dots and petal interiors were not fitted. An exact common tiling cannot be inferred from these observations.

## 2. An exact 19-site construction

Project the eight vertices of a unit cube along $(1,1,1)$. Two vertices coincide at the centre, and six occupy the vertices of a regular hexagon. Count every ordered pair of vertices including pairs with the same start and end. **The resulting diagram is a map of displacements.** It is different from a drawing of the eight vertices themselves.

Let the start and end be $a,b\in\{0,1\}^3$, and $d=b-a$. In triangular coordinates with unit projected edge length,

$$
u=d_x-d_z,\qquad v=d_y-d_z,\qquad r^2=u^2-uv+v^2 .
$$

The basis vectors make an angle of 120 degrees. Enumeration gives

| Radius | Positions | Pairs per position | Pairs |
|:--|--:|--:|--:|
| $0$ | 1 | 10 | 10 |
| $1$ | 6 | 6 | 36 |
| $\sqrt3$ | 6 | 2 | 12 |
| $2$ | 6 | 1 | 6 |
| Total | 19 | | 64 |

For example, there are eight self-pairs and two directed pairs between the axial vertices at the origin. The twelve positions at radii $1$ and $\sqrt3$ are exactly the projected ordered differences of the four same-chamber tetrahedral vertices, as in Chapter 07 of the GFD atlas after rescaling. The six positions at radius $2$ come from opposite outer vertices. All 19 positions can also be constructed with a ruler on a triangular lattice.

### The connection to the three sweeps

A possible assignment of the 64 addresses uses one ordered bit pair per Cartesian axis. Write $w_i=2a_i+b_i$. This is a bijection of the eight-by-eight pair table with the four-by-four-by-four address table. It is an added assignment. The repository's face, child and grandchild labels have a different geometric interpretation. The arithmetic alone does not equate the two actions.

Use the normalized four-point Hadamard matrix with rows $(1,s_i)/2$ in tetrahedral order $(+++),(+--),(-+-),(--+)$. The Round 05 tensor is $T=H^{\otimes3}\epsilon$, where $\epsilon$ vanishes on the mean index and is alternating on the remaining three. Then

$$
T_{ijk}=\tfrac18\det(s_i,s_j,s_k).
$$

Only 24 entries are nonzero. Each equals $+1/2$ or $-1/2$. None occur at the origin or at radius 2. The counts in the table are multiplicities of pairs, not counts of independent modes.

## 3. Where alternating signs survive

Sum $T$ over all pairs giving the same displacement. **Every sum vanishes**, even before projection. The reason can be seen directly on the three ordered bit pairs.

- If a label repeats, the determinant is zero.
- If there are two unchanged bits, the two labels 00 and 11 can exchange places without changing the displacement. The determinant changes sign. Source parity stays the same.
- If there is one unchanged bit, the other two labels must be 01 and 10. Replacing 00 by 11 or vice versa negates the determinant and flips source parity. These are exactly the six displacements at radius $\sqrt3$.

Weighting by $(-1)^{a_x+a_y+a_z}$ subtracts the two source tetrahedra. The first two cases still vanish. The last case now adds constructively, giving alternating $+1,-1$ on the six side midpoints. This result concerns a signed amplitude. A photograph gives neither the phase nor the chamber assignment.

### A second calculation on the six outer vertices

Instead of summing by displacement, keep the starting and ending addresses as row and column of $K_{ab}=T_{w_xw_yw_z}$. The axial vertices have zero rows and columns. On the other six in cyclic order,

$$
K_{mn}=\frac1{\sqrt3}\sin\!\left(\frac{2\pi(n-m)}3\right).
$$

Thus $K$ has rank two and $K^3=-3K$. It retains the two conjugate ring harmonics $m=\pm2$. Opposite vertices have identical rows. This is one way a six-point pattern can encode three paired directions. These Fourier labels describe an operator on a ring. They do not identify an atomic orbital.

Let $X$ be the matrix of the three sign functions $(-1)^{a_i}$, $D$ the diagonal matrix of source parities and $N v=(1,1,1)\times v$. Factoring the determinant gives

$$
K=\tfrac18 DXNX^TD,\qquad KX=0,\qquad DKDX=XN.
$$

In particular the bare reshaped operator annihilates a grade-one flywheel record $XC$. With parity applied at both ends it measures the transverse rotation $(1,1,1)\times C$. A circulation aligned with the viewing axis gives zero even then. This is a different contraction from the six-edge map in the earlier atlas study. A proposed physical read must specify which indices are actually combined.

### Reproduction and scope

The Python packet includes all 36 approximate landmarks, the 64 ordered pairs, the 19 displacement bins and the exact algebra. It draws the comparison from coordinates only. Run the scripts listed in RUN.md. The reference models are the [GFD Geometric Algebra Atlas](https://github.com/fielddynamics/research/tree/82cbad6/research/gfd-geometric-algebra) Chapters 05, 07 and 10 and the local Round 05 alternating tensor. The photographs motivate the comparison. They do not determine a three-dimensional source, a microscopic mechanism or a signed current.

**Follow-up** · [Hadamard cube recovery](02-cube-recovery/README.md) · [Four-page PDF](02-cube-recovery/recovery.pdf) · [27 exact tests](02-cube-recovery/test_recovery.py)

The follow-up identifies two independent signals lost even with all 3D displacements and gives an explicit decoder for the 21 contrasts and mean.

**Study 03** · [AQUAL angular response and the MeV benchmark](03-aqual-mev/README.md) · [PDF](03-aqual-mev/bridge.pdf) · [Results](03-aqual-mev/scores.csv)

The 26 nonzero cube directions give an exact weighted representation through the f shell. At a zero of the fixed-radius d difference the remaining f gaps have ratio 3 to 2 in the quadratic model. The proposed binding term slightly increases the mean error on both mass benchmarks.

**Study 04** · [Chamber rotations and the sixfold AQUAL response](04-shell-algebra/README.md) · [PDF](04-shell-algebra/shells.pdf) · [Tests](04-shell-algebra/tests.txt)

Source parity turns the chamber commutator into the quadratic inner-to-outer signal. The study checks how this algebra changes on the 19-site simplicial mesh, proves a convexity bound for the sextic contour and isolates the degree-six AQUAL potential at fixed radius.

**Study 05** · [AQUAL on the transverse lattice](05-aqual-contours/README.md) · [PDF](05-aqual-contours/contours.pdf) · [Nonlinear results](05-aqual-contours/nonlinear.csv)

The ordinary tetrahedral and circulation drives exchange the long and short axes of the weakly deformed equipotential. A third direction at 15 degrees distinguishes the nonlinear AQUAL solutions from the opposed-channel contour even after the two extreme radii agree. The note separates exact sign results from numerical evidence.

**Study 06** · [The Hadamard flywheel and static AQUAL](06-flywheel-aqual/README.md) · [Proof](06-flywheel-aqual/flywheel.pdf) · [Stationary states](06-flywheel-aqual/branches.csv)

The lower collective branch supports every positive overlap ratio and minimizes the vertex energy at fixed intensity in the balanced sector. Ring currents complete the transverse rotation to a three-dimensional isometry. The proof gives necessary and sufficient conditions for the local settlement model to yield static AQUAL and identifies the remaining physical assumptions.

**Study 07** · [From octahedral incidence to static AQUAL](07-hodge-chirality/README.md) · [PDF](07-hodge-chirality/hodge_chirality.pdf) · [Gaussian tests](07-hodge-chirality/verification.txt) · [33-site tests](07-hodge-chirality/stage_vii.txt)

The four-corner map turns a potential-weighted edge overlap into an exact spin-one coupling. A constrained Gaussian model then gives the vacancy cost at every prescribed current. The additional midpoint response comes from the trapped cavity sector. Direct substitution of the published flywheel currents gives zero for a shared polarization.

**Study 08** · [Walsh duality and gauge-driven cavity transfer](08-walsh-gauge/README.md) · [PDF](08-walsh-gauge/walsh_gauge.pdf) · [Exact checks](08-walsh-gauge/exact.txt) · [Seed experiment](08-walsh-gauge/stability.csv)

The symplectic Walsh partner of the central current couples the trapped and visible midpoint doublets without driving the axial direction. A static phase on this pattern has a 75% conversion ceiling. In the coupled model an equally populated trapped doublet can amplify a small perturbation over a finite interval of clock ratios.

**Study 09** · [From the Hadamard cube to atomic orbitals](09-orbitals-radial-scf/README.md) · [PDF](09-orbitals-radial-scf/orbitals.pdf) · [83 elements](09-orbitals-radial-scf/elements.csv) · [Exact checks](09-orbitals-radial-scf/angular.txt)

The rotation commutators complete the octahedral incidence block into the five orbital angular momentum states of the d shell. A 38-direction integration rule recovers the exact quartic splitting. On first ionization energies from hydrogen through bismuth, an experimental correlation model improves on exchange alone but trails standard Perdew–Zunger correlation.

**Study 10** · [From one pole to the Lindhard continuum](10-lindhard-kl/README.md) · [PDF](10-lindhard-kl/continuum.pdf) · [Integral evaluator](10-lindhard-kl/lindhard.py) · [83 elements](10-lindhard-kl/elements.csv)

The forward Gaussian cost equals the derivative of $r_s\epsilon_{\rm RPA}$ with respect to $r_s$ at fixed spin polarization. The local continuum model corrects the single-pole ruthenium configuration reversal and lowers mean first-ionization error from 0.468 to 0.376 eV. The PZ81 control gives 0.322 eV.

**Study 11** · [The missing spin information](11-spin-separation/README.md) · [PDF](11-spin-separation/separation.pdf) · [Four-corner benchmark](11-spin-separation/elements.csv) · [284 removals](11-spin-separation/pairs.csv)

A scalar kernel of the summed gas response cannot supply the exact high-density exchange constant at both spin endpoints. A two-bit Hadamard contrast separates baseline and spin effects. Their signs reinforce each other for La through Yb, with most of the calculated shift arising between three and six bohr.
