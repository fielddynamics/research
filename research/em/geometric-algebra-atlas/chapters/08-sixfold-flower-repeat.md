# Plate 08 — Sixfold flower — repeated reference

[Atlas index](../README.md) · [Editable SVG](../figures/08-sixfold-flower-repeat.svg)

![Idealized vector construction](../figures/08-sixfold-flower-repeat.svg)

## Geometric reading
This supplied reference is the same visible geometric design as plate 05, so its SVG deliberately uses the same construction. It is retained as a separate catalogue entry because it was supplied twice. It is not independent corroboration of a geometric or physical claim.

## Algebraic intersection: observation versus winding
The repeated image motivates a distinction between an identical scalar intensity read and a different complex state. On the sixfold comparator, normalized phase windings $a^{(m)}_j=e^{2\pi imj/6}/\sqrt6$ have identical coordinate intensities $|a_j|^2=1/6$. Their nearest-neighbour current is proportional to $\sin(2\pi m/6)$ and reverses under $m\mapsto6-m$, whereas their eigenfrequency $2\cos(2\pi m/6)$ is unchanged. A scalar picture cannot recover chirality.

The same lesson holds for real native compact modes $u,v$ of identical eigenfrequency: $u\pm i v$ have identical pointwise intensities and opposite signed microscopic currents. The total energy is also unchanged for equal normalization. Their boundary invisibility survives linear superposition if both modes have zero boundary coupling. This is why the GFD pointer needs separate accounting of energy, boundary response and phase-sensitive observables when those quantities matter; a static envelope alone is insufficient to reconstruct the field state.

## Research implication
Calculate projected images of phase-conjugate compact states and compare intensity, axial moments and boundary-current maps. A geometry-only comparison may match both and cannot choose the underlying phase. Use the [first flower chapter](05-sixfold-flower.md) for its geometric construction and the inherited H36 lift.

**Verification:** `test_06_sixfold_hub_dark_windings`, `test_14_cycle_lift_metric_and_exterior`, `test_18_phase_conjugate_intensity_and_current`. These checks are shared with plate 05 and not counted twice.

## Further algebra and relation to GFD

**Phase conjugation is time reversal [T].** The windings $m$ and $6-m$ have the same intensities and opposite currents. On the cube the same operation is reversion, which leaves vectors and the scalar alone and flips the bivectors and $I$:

$$\widetilde F=\mathbf E-I\mathbf B,$$

the time-reversed field, with $\mathbf E$ kept and $\mathbf B$ reversed. The flywheel shows the same thing ([Plate 10](10-eightfold-collective-flywheel.md)): conjugating the orientation, $z\to\bar z$, keeps every port intensity $|q_i|^2$ and reverses the circulation $C$.

**Relation to GFD.** Intensities are even under time reversal; currents and circulation are odd. That is the exact reason an intensity-only picture cannot tell the two flowers apart, and why a GFD pointer that must distinguish handedness has to keep a phase-sensitive record.

**Vortex reading.** A vortex and the same vortex run backwards have the same pressure field and opposite swirl.

**Test:** `test_08_conjugate_windings_and_reversion`.

See [source register](../SOURCES.md) for the inherited mathematical context.


## Algebraic investigation — Phase-sensitive boundary records

For normalized sixfold winding $x_j=e^{2\pi imj/6}/\sqrt6$, define $Z=\sum_j\bar x_jx_{j+1}=e^{2\pi im/6}$. The ring energy is $2\Re Z$ and oriented current is proportional to $\Im Z$. Thus a complex bond read distinguishes conjugate windings that have identical intensity and energy. This provides a concrete candidate for the phase-sensitive part of a closure record. It is not a claim that the physical pointer stores Z, nor an independent geometric observation from Chapter 05.

**Verification:** `test_chapter_investigations.py`, task 08. The analytical extension uses the model and geometry specified above.


## Second investigation — Basis-independent circulation in the native two-ring eigenspace

**Question.** This is the repeated sixfold reference, so the geometry is shared with Chapter 05. Here the focus is different: when two compact modes overlap, what circulation is actually intrinsic to their two-dimensional eigenspace rather than to the chosen pair of basis vectors?

### 1. Remove the artificial equal-coefficient constraint

Let $u,v$ be real, normalized native eigenvectors at the same contrast root, with $c=u^Tv$. The earlier equal-amplitude family $u+e^{i\theta}v$ maximizes its signed current at $\cos\theta=-c$; however, changing to another real basis changes the value of $c$. To find a basis-independent optimum, orthonormalize the eigenspace to $e_1,e_2$ and write $\psi=\alpha e_1+\beta e_2$, $|\alpha|^2+|\beta|^2=1$. For real hopping and the outgoing-current convention $J_{j\to k}=-2H_{jk}\Im(\bar\psi_j\psi_k)$,

$$J_{j\to k}=-2H_{jk}\det\begin{pmatrix}e_{1j}&e_{2j}\\e_{1k}&e_{2k}\end{pmatrix}\Im(\bar\alpha\beta).$$

All bond currents within this two-real-mode space are proportional to a single coherence. Its maximum magnitude is $1/2$, reached at equal magnitudes and relative phase $\pm\pi/2$ **in the orthonormal basis**. Hence

$$\boxed{\max|J_{j\to k}|=|H_{jk}|\,|e_{1j}e_{2k}-e_{2j}e_{1k}|.}$$

Under a real orthogonal basis change the minor changes only by determinant sign. Thus the magnitude is basis invariant, and the same optimal states maximize any nonzero linear combination of bond currents and any positive homogeneous norm of the current vector. In a space of more than two real modes, different antisymmetric coherences need not have a common maximizer.

### 2. Native numerical investigation

Construct two adjacent hexagonal cycle lifts sharing one edge (Chapter 05) at the largest root of $r(\omega)=1$, $\omega\simeq3.4312970113$. Their overlap is $1/6$. In the nonorthogonal equal-amplitude family the positive phase optimum occurs at $\arccos(-1/6)=99.594068^\circ$. The basis-independent computation gives a largest tested **intracell bond** current of 0.02749501737 in dimensionless units for unit total norm. We computed the signed current as a Hermitian quadratic form on the actual two-dimensional subspace, found its extremal eigenvalues, and repeated the calculation after an invertible real basis change. The extremal values agree.

![Basis-independent bond current](../figures/advanced-08.svg)

This is stronger than picking a phase and seeing a current in a diagram. It establishes the maximum microscopic bond current possible within the chosen native subspace, with no invented intercell interaction. It is not a maximum over all degenerate lattice eigenvectors or all possible nonlinear stationary states. Intercell net transfer can still vanish despite microscopic currents, as in Chapter 10–11's earlier studies.

### 3. Intersection with GFD

The energy is constant across the degenerate subspace and the conjugate states have the same intensity. A signed circulation read supplies additional information. The two-mode construction is an explicit example of a phase-sensitive invariant that is independent of the choice of cycle basis. It naturally complements Chapter 10's orientation-Gram and signed current reads and the six-edge axial representation in Chapter 07. A future closure record might register the projected current operator on the retained space, not a phase angle tied to an arbitrary pair of overlapping rings. The mathematical current is not yet physical electric charge or magnetic moment, and the repeated reference provides no independent geometric evidence.

**Reproduce:** `test_08_basis_independent_current_optimum`; full residual and local norm of the same pair are checked by Chapter 05's tests.

