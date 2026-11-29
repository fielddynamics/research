# 10 — Eightfold collective flywheel: phase, current and the shared core

> **Consolidated edition.** This plate is the primary reading location for the verified algebra developed in its successive research studies. The complete derivations below are retained alongside their original reproducible study files. “Low-acceleration regime” means $|\nabla\Phi|/a_0\ll1$; it is not a spatial statement about TetB. The internal chamber labels are model labels, not a claim of direct observation of TetB. The A/B lattice sublattices denote spatial neighbour classes, not TetA/TetB.

## Reading map

- Part A — Geometric foundation and original interface algebra.
- Part B — Orientation, temporal reconstruction and delayed activation.
- Part C — Stationary branches and full-state linear stability.
- Part D — Orientation invariants, energy landscape and turning-point scaling.

[Consolidated verification](../CONSOLIDATED_VERIFICATION.md) · [Model and notation dictionary](../MODEL_DICTIONARY.md)

## Part A — Geometric foundation and original interface algebra

*Geometric Algebra Atlas · Gravity Field Dynamics · Electromagnetic research · November 2026*

**Status.** [T] exact identities in specified algebra; [D] consequences of the inherited finite Hamiltonian; [E] proposed physical interpretation. No new physical clock, force normalization or independently imposed core oscillator is introduced.

![Eightfold collective flywheel](../figures/12-eightfold-collective-flywheel.svg)

### 1. Reading the geometry

The supplied visual reference has eight repeated curved blades, a central disk, an inner annulus, eight inward spokes and a large exterior boundary. The consistent blade orientation is a useful prompt for investigating relative phase and collective circulation. The plate regularizes the geometry; it is not a calibrated measurement. An eightfold planar cyclic rotation is **not** a symmetry of the cube. We use the wheel as a diagram of eight registers, not as a literal orthographic image of a stellated octahedron. In particular, a single consistent planar handedness does not prove eight identical outward current signs in space.

The mathematical starting point is the actual [Stage VII sustained flywheel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md), its [octahedral core extension](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/core-flywheel) and the [collective engine](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/collective-engine). The eight constituent vortices occupy stellations, each with three outer tiles. The core is the shared twelve-bond circulation on the eight octahedral faces. It is not an independent ninth oscillator, nor is it the single coordinate O. Stage VII and Stage IX have different weights; the original stationary witness is not silently promoted to the latter model.

### 2. Four paired directions, eight current records [T]

Use the canonical sign frame of [`gfd_algebra.py`](https://github.com/fielddynamics/research/blob/main/research/gfd_algebra.py):

$$S=\begin{pmatrix}1&1&1\\1&-1&-1\\-1&1&-1\\-1&-1&1\end{pmatrix},\quad S^TS=4I,\quad SS^T=4I-J.$$

The eight stellation normals are the rows of $\mathscr S=[S;-S]$. For a unit complex orientation $z\in\mathbb C^3$, let $q=Sz$, $C=-i\bar z\times z$. In the inherited inversion-even sector, the outer and core amplitudes are

$$X^\pm_{ij}=\rho(uq_i+vq_j),\quad y^\pm_i=\rho wq_i,\quad \rho=\sqrt3/8,\quad i\ne j.$$

The eight outward ring-mean currents obey the established law $j=A_0\mathscr S C$, $A_0=|v|^2/16$. Opposite records reverse sign. Their total signed sum is zero, but their squared sum need not vanish. Inverting the Walsh read gives

$$\boxed{C=\frac{\mathscr S^Tj}{8A_0}},\qquad \boxed{\|j\|^2=8A_0^2\|C\|^2}$$

when $A_0\ne0$. The eight currents lie in the three-dimensional grade-one character space. The other five Walsh coefficients vanish in this collective ansatz. This is the sense in which eight ring currents can be driven by one collective orientation. It does not assert that the complete H36 state has only three degrees of freedom.

The eightfold wheel layout can place opposite normals diametrically opposite. Such a numbering is an artificial cyclic coordinate: any sequence with $j_{k+4}=-j_k$ has zero even Fourier harmonics, because each pair contributes $1-(-1)^m$. Its odd harmonics are four real dimensions in general; the additional tetrahedral sum-zero constraint on the four appropriately signed representatives leaves three. An ordinary eight-site circulant hopping model therefore has different symmetry and generally a different spectrum. The Walsh read, not the circular Fourier index, is canonical here.

### 3. A handedness diagnostic and a limitation [T]

The grade-three **linear** read $\sum_s(s_xs_ys_z)j_s$ vanishes. The cubic read does not generally vanish:

$$Q_3=\frac18\sum_s(s_xs_ys_z)j_s^3=6A_0^3 C_xC_yC_z.$$

This inherited core-flywheel identity follows because only the mixed cubic monomial survives the sign sum. It transforms as a sign scalar under the tetrahedral symmetry, since C is axial. It changes sign under $z\mapsto\bar z$. The intensity records $|q_i|^2$ do not change under conjugation. Thus a static intensity-only drawing cannot determine circulation handedness. Nor does a vanishing $Q_3$ establish absence of circulation: an axis-aligned C gives zero while $\|C\|=1$. The existing core-Hodge analysis strengthens this observation to a symmetry obstruction for any phase-invariant sign scalar on that special ray.

### 4. The core is an exact differential read of the rings [T/D]

For distinct i,j, the inherited core current on $y_i^+\leftrightarrow y_j^-$ is

$$I_{ij}=B_0(s_i\times s_j)\cdot C,\qquad B_0=3|w|^2/64.$$

In the tetrahedral frame $s_i\times s_j=\epsilon_{ij}(s_k-s_l)$, where k,l are the complementary indices. The collective-engine oriented difference map D acts on the four means of one chamber:

$$(Dj)_{ij}=\epsilon_{ij}(j_k-j_l),\qquad D^TD=8I-2J.$$

Therefore

$$\boxed{I=\gamma Dj_A},\qquad \gamma=\frac34|w/v|^2.$$

The twelve directed core bonds have zero divergence at each octahedral face in this collective sector. Their squared norm is $4\gamma^2\|j_{\rm all8}\|^2$. The core angular moment is $L_{\rm core}=-|w|^2 C/6$. This recovers the existing current laws, not a new independent core field. The polar–axial edge basis of [Chapter 07](07-twelve-direction-junction.md) is another oriented incidence read: the tetrahedral cross products span the axial circulation space. These two maps have different domains (six unoriented edges versus twelve core bonds), and are linked by the common axial C, not by identifying their matrices entry for entry.

### 5. Which variable actually activates the core? [D]

Introduce the row-mean amplitude $m=u-v/3$. The row sum is $3\rho m q_i$, while $v$ controls winding and $w$ controls the base amplitude. The norm is

$$N=\frac98|m|^2+|v|^2+\frac38|w|^2.$$

The inherited Stage VII matrix in $(u,v,w)$ coordinates is

$$M_7=\begin{pmatrix}-2&1/2&-2\\-1/2&1&-1\\-5&-1&-89/10\end{pmatrix}.$$

It is self-adjoint in $G=\begin{pmatrix}3&-1&0\\-1&3&0\\0&0&1\end{pmatrix}$. Its stationary row-closed witness $(1/3,1,-4/15)$ has eigenvalue $11/10$; a common normalization is required for unit norm. The corresponding Stage IX **even** matrix, from the unmodified integer tile graph, is

$$M_9=\begin{pmatrix}-2&0&-1\\-1&1&-1\\-2&-2&1\end{pmatrix}.$$

Our code independently embeds all three orientation components into H36 and checks $HE=EM_9$, $E^TE=8\rho^2G$ for each real unit coordinate direction. In both models the scalar O is dark on this ansatz. In Stage IX the odd sector can excite the polar O; this does not make O the core current.

For the initial row-closed, empty-core preparation $(m,v,w)=(0,1,0)$, Stage IX gives

$$i\dot m(0)=-8/9,\qquad i\dot w(0)=-8/3.$$

Hence $w(t)=8it/3+O(t^2)$ and the core occupation is $8t^2/3+O(t^3)$. A rotating ring configuration can start with no core occupation and generate the shared core through the inherited cross-face couplings. The read $|w|^2$ does not resolve its relative phase: reversing the phase of w at fixed magnitude can reverse instantaneous energy/occupation exchange. This is why the annular core must be understood dynamically rather than as a static amplitude counter.

### 6. New intersection: winding and recruitment share a capacity identity [T]

Write $z=x+iy$, with real x,y. Then $C=2x\times y$. For a circular preparation $z=(e_1+ie_2)/\sqrt2$, where $e_1,e_2,C$ form an orthonormal triad,

$$|s_i\cdot z|^2=\tfrac12[(s_i\cdot e_1)^2+(s_i\cdot e_2)^2]=\frac{3-(s_i\cdot C)^2}{2}.$$

Combining this with the physical bond-current formula in the stated graph gives the new identity

$$\boxed{|q_i|^2+\frac{j_i^2}{2A_0^2}=\frac32.}$$

Thus a face with maximal outward winding has the smallest scalar amplitude available in that face's coherent record. If C lies along $s_1/\sqrt3$, the first port has $|q_1|^2=0$ and maximum $|j_1|=\sqrt3 A_0$; each other face has $|q_i|^2=4/3$ and $|j_i|=A_0/\sqrt3$. This is the opposite of interpreting a larger rotation automatically as a larger external scalar read. For an elliptic preparation the more general identity is $|q_i|^2=s_i^T(xx^T+yy^T)s_i$; the circular simplification is not universal.

![Signed winding and recruitment](../figures/14-winding-recruitment-duality.svg)

### 7. From internal circulation to four active ports [D]

The actual Flower overlap is $W=\frac19\begin{pmatrix}0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6\end{pmatrix}$. The filtered alternative is $W_f=hh^T/54$ with $h=(1,1,1,6)^T$. Notice $h^Th=39$, not 54: the inherited Wf is a scaled rank-one operator, **not an orthogonal projector**. This matters for absolute transfer coefficients. We retain the inherited normalization exactly.

In the apex/base port-side indexing used by the native model, the four channel records are

$$p_i=\rho\begin{pmatrix}m q_i+v(q_j+q_i/3)\;(j\ne i)\\wq_i\end{pmatrix}.$$

The three lateral contrasts sum to zero. Wf therefore ignores them directly. Its source norm is proportional to $|3m+6w|^2|q_i|^2$. The full W acts as $-2/9$ on these lateral contrasts, so an empty core does not imply an optically silent port. This is the microscopic origin of the interface-dependent reversal and timing laws developed in [Chapter 11](11-radial-vortex-recruitment.md).

The eight constituent rings, four paired directions and shared core are consequently linked by a small algebra: one complex orientation z, three collective amplitudes m,v,w, exact internal current maps and two inherited external channel operators. The geometry suggests the distinction between internal winding and exterior recruitment; the equations make it explicit.

### 8. Research continuation

1. Extend the current/port complement identity to arbitrary ellipticity by diagonalizing the real symmetric orientation tensor $xx^T+yy^T$ and keeping C as its null axis when rank two. Investigate how the extra eigenvalue ratio is visible in full optical histories.
2. Derive the self-consistent trajectory of m,v,w under four non-identical neighbouring fields. The isolated-cell invariant subspace need not remain invariant when loaded asymmetrically. Use the inherited H36 network rather than freezing the collective ansatz.
3. Compare opposite chirality with equal intensity and equal total model energy under the full and filtered interfaces. Which exterior phase-sensitive observables distinguish them?
4. Explore whether the native Stage VII nonlinear feedback preserves the current–port complement or generates additional Walsh grades. Do not assume a universal current–charge normalization or infer a physical drain from a circulating stationary state.

### Further algebra and relation to GFD

**The flywheel as four vortex tubes through the Field Origin.** The outward ring currents satisfy $j_{-s}=-j_s$ [T]. Measured about the common axis through $s$ and $-s$, a stellation and its antipode therefore circulate the same way: they are the two ends of one vortex tube that passes through the Field Origin, with the same circulation at both ends. There are four tubes, one along each tetrad axis, with strengths $A_0\,s_i\cdot C$. Since $S^TS=4I$, the four tubes rebuild the collective rotation exactly,

$$C=\frac{S^Tj_A}{4A_0},$$

so TetA's four records already carry everything and TetB's four are their continuations. The total $\sum_sj_s$ vanishes.

![The flywheel as four vortex tubes](../figures/17-flywheel-as-four-vortex-tubes.svg)

**Vortex reading.** Helmholtz's theorem says a vortex tube keeps its circulation along its length and cannot end inside the fluid. Here each tube enters at one stellation and leaves at the antipodal one, through the throat. That is GFD's vortex picture, spiral, throat, spiral; the antisymmetry $j_{-s}=-j_s$ is exactly what it requires. Reading the pairs as tubes is the interpretation; the identities are exact.

**One tetrahedral tensor [T].** The third moment $\sum_i s_{ia}s_{ib}s_{ic}=4|\epsilon_{abc}|$ is the only cubic invariant of the frame. It gives this chapter's handedness read $Q_3=6A_0^3C_xC_yC_z$, and it gives the second-order term of the source in [Plate 11](11-radial-vortex-recruitment.md).

**Tests:** `test_10_four_tubes_through_the_origin`, `test_10_11_one_tetrahedral_tensor`.

### 9. Reproduction and provenance

Run `python -m pytest -q test_flywheel_recruitment.py` from the atlas root. The twelve tests jointly cover both chapters. The collective embedding, current dictionary, Walsh reconstruction, cubic read and capacity law are checked independently; the interface calculations are compared to the actual H36 hopping blocks. The earlier core Hodge and geometry proofs are cited, not rerun. See [Chapter 11](11-radial-vortex-recruitment.md) for the spatial continuation, [source register](../SOURCES.md), and [verification](../VERIFICATION.md).


---

## Part B — Orientation, temporal reconstruction and delayed activation

*Source study: [10-eightfold-collective-flywheel.md](../studies/collective-flywheel-and-recruitment/10-eightfold-collective-flywheel.md). Original verification and numerical data are retained in that study directory. Earlier research agendas are historical; see the final synthesis for unresolved questions.*

*Gravity Field Dynamics · Collective algebraic investigation I · November 2026*

**Scope.** Exact identities [T], deductions from the specified dimensionless Hamiltonians [D], numerical continuation [N], physical interpretation [O]. This chapter extends the atlas, rather than replacing its earlier results. It asks what information and dynamics are already present in the eight-ring collective state.

![Eightfold collective flywheel](../studies/collective-flywheel-and-recruitment/figures/12-eightfold-collective-flywheel.svg)

The eight same-handed blades and shared annulus suggest a collective phase architecture. The drawing is an idealized eight-register diagram, not a calibrated spatial projection. In particular, the cube has no eightfold rotational symmetry. The ring normals remain the eight cube sign vectors; the core is the twelve shared-edge currents of the octahedron, not a ninth independently assigned oscillator. The Stage VII and Stage IX models have different weights and must remain distinct.

### 1. Begin with the existing engine, not a new one

Let $s_i$ be the rows of $S=((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))$. Then $S^TS=4I$, $SS^T=4I-J$. The eight-ring normals are $\mathscr S=[S;-S]$. The inherited inversion-even collective ansatz is

$$q=Sz,\quad X^\pm_{ij}=\rho(uq_i+vq_j),\quad y_i^\pm=\rho wq_i,\quad \rho=\sqrt3/8,\quad z^\dagger z=1.$$

The scalar Origin is zero on this sector. With $m=u-v/3$, the norm is

$$N=\tfrac98|m|^2+|v|^2+\tfrac38|w|^2.$$

The mean ring current is $j_s=|v|^2s\cdot C/16$, where $C=-i\bar z\times z$. The opposite ring reverses its outward signed current. The collective core current on the ordered central bond $(i,j)$ for Stage VII at the original gain is $3|w|^2(s_i\times s_j)\cdot C/64$. Thus one orientation determines both current records. It does not follow that the scalar Origin carries this angular momentum or that a drain exists.

Sources: [Stage VII sustained flywheel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md), [collective engine](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/collective-engine), [Stage IX](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/COUPLED_FIELD_ORIGINS.md), [`gfd_algebra.py`](https://github.com/fielddynamics/research/blob/main/research/gfd_algebra.py).

### 2. Generalize the winding complement to elliptic orientation [T]

The previous circular formula $|q_i|^2=[3-(s_i\cdot C)^2]/2$ assumed unit helicity. For arbitrary $z=x+iy$ define the real orientation tensor

$$Q=xx^T+yy^T,\qquad C=2x\times y.$$

Then $Q\succeq0$, $\operatorname{tr}Q=1$, $QC=0$. Taking the cross products of columns of Q gives

$$\boxed{\operatorname{adj}Q=CC^T/4.}$$

The nonzero eigenvalues therefore solve $\lambda^2-\lambda+|C|^2/4=0$:

$$\lambda_\pm=(1\pm\sqrt{1-|C|^2})/2.$$

The magnitude of circulation fixes the ellipticity but not the axes of the ellipse. At $|C|=1$, $Q=(I-CC^T)/2$; at $C=0$, Q is rank one. The intensity read is $I_i=s_i^T Qs_i$. This generalization explains why the circular complement is not a universal scalar law: a generic elliptic orientation also has an independent in-plane anisotropy. The adjugate identity was tested on complex triplets, not only the circular cases. It is an algebraic phase capacity, not a physical energy bound.

### 3. A new joint Walsh reconstruction [T]

The four intensity samples alone are invariant under conjugation. The eight signed circulation samples reverse under it. Combine the two rather than treating them as separate engines.

Since the product of the three coordinates of every row of S is +1, the intensity is

$$I=\mathbf1+2S(Q_{yz},Q_{zx},Q_{xy})^T.$$

Hence $S^TI/8$ gives the three real off-diagonal entries. The signed ring means determine $C=\mathscr S^Tj/(8A_0)$ for $A_0=|v|^2/16\ne0$. Define $R=zz^\dagger$. Its three cyclic off-diagonal entries are

$$\boxed{(R_{yz},R_{zx},R_{xy})^T=\tfrac18 S^TI-\tfrac i2 C.}$$

Call these entries a,b,c. The rank-one relations imply

$$R_{xx}=|bc/a|,\qquad R_{yy}=|ca/b|,\qquad R_{zz}=|ab/c|.$$

The Hermitian matrix R is therefore exactly reconstructed for all three nonzero triplet components. Its normalized eigenvector of eigenvalue one recovers z up to global phase. This is an explicit nonlinear inverse for the combined read. It is not a 36-state inverse: it assumes the collective ansatz, known normalization and nonzero winding calibration. Nor is it a phase-independent determination of m,v,w; those are separate coordinates studied below.

#### Exceptional records

With two nonzero components, the trace and off-diagonal product determine an unordered pair of populations. For example $(\sqrt{0.8},i\sqrt{0.2},0)$ and $(\sqrt{0.2},i\sqrt{0.8},0)$ have identical I and C but different R. With one component, all four intensity samples are one and C is zero, independent of the selected Cartesian axis. Thus generic injectivity has a real singular set. A complete measurement strategy cannot silently assume away these cases. Measuring a diagonal contrast would resolve the example; no native read selecting that contrast is proved here.

#### Angular variance and handedness

For circular z, $I_i-1=-s_i\cdot(C_yC_z,C_zC_x,C_xC_y)$, giving

$$\boxed{\sum_i(I_i-1)^2=4(C_x^2C_y^2+C_y^2C_z^2+C_z^2C_x^2).}$$

The minimum zero occurs for a coordinate-axis C; the maximum 4/3 occurs for body-diagonal C. The latter makes one port dark and the other three have intensity 4/3. The existing cubic handedness read is $6A_0^3 C_xC_yC_z$. Together these show that anisotropy and handedness are distinct invariants: equal intensities along a coordinate-axis orientation need not mean no rotation, and chirality cannot be extracted from I alone. Reflection acts axially on C. A drawing of uniform blades does not determine the actual chirality.

### 4. The coherent port read obeys its own exact third-order equation [T/D]

Transform the inherited Stage IX even matrix into $(m,v,w)$ coordinates:

$$i\dot a=Ma,\quad a=(m,v,w)^T,\quad M=\begin{pmatrix}-5/3&-8/9&-2/3\\-1&2/3&-1\\-2&-8/3&1\end{pmatrix}.$$

Its metric is $G_m=\operatorname{diag}(9/8,1,3/8)$, and $G_mM=M^TG_m$. In the filtered Flower interface the coherent scalar factor is $b=h a=3m+6w$, $h=(3,0,6)$. The actual four port records are $\rho b q_i$ (before the $1/54$ kernel normalization).

From the characteristic polynomial $\lambda^3-7\lambda+2$ obtain

$$\boxed{[(i\partial_t)^3-7i\partial_t+2]b=0.}$$

This eliminates all three internal amplitudes without inventing an external time law. It is the exact homogeneous response of this isolated sector, in dimensionless model time.

The first three temporal moments have a particularly simple matrix:

$$\begin{pmatrix}b\\i\dot b\\-\ddot b\end{pmatrix}=\mathcal O a,\qquad \mathcal O=\begin{pmatrix}3&0&6\\-17&-56/3&4\\39&-8&34\end{pmatrix}.$$

$$\boxed{\det\mathcal O=3376\ne0.}$$

Thus a single calibrated coherent history factor resolves all three amplitudes in this sector, even though an instantaneous record does not. This is not the earlier result about the ten invisible directions of the entire filtered H36: those directions are outside this particular three-amplitude ansatz. The independent numerical test differentiates the matrix exponential and reconstructs complex initial coefficients. This is relevant to the three-sweep read as a **temporal moment inverse**, not a derivation of the proposed 64-address scheduler or a physical clock.

### 5. New preparation: suppress the first two launch moments [T/D]

Solving $ha=hMa=0$ gives the unique line

$$\boxed{a_*\propto(-2,57/28,1)^T.}$$

The next moment is $hM^2a_*=-422/7$ before normalization, while the norm of the unscaled state is $7071/784$. The initial state has nonzero winding and nonzero core occupation; their coherent filtered record cancels. The first derivative also cancels. Its coherent read starts at order $t^2$, as opposed to order $t$ for the original row-closed, empty-core preparation. There is no permanent darkness within this restricted model because the read matrix is invertible. The full interface remains bright for this preparation.

The corresponding neighbouring-cell amplitude starts at order $t^3$ because one further intercell hop is required. The direct squared norm starts at order $t^6$. Chapter 11 shows that the delay is inherited by all radial shells, not just the first neighbours.

![Coherent read histories computed from the native reduced matrix](../studies/collective-flywheel-and-recruitment/figures/collective-read-histories.svg)

This is an example of internal phase organization controlling the availability of external excitation without changing the field's geometry. It is not an imposed controller; the preparation was obtained by taking the kernel of the native temporal read. It is not a proof that the field selects the delayed state spontaneously.

### 6. Sharp capacity bound for the filtered read [T]

By Cauchy–Schwarz in the norm metric,

$$|ha|^2\le(hG_m^{-1}h^T)(a^\dagger G_ma)=104N.$$

Equality requires $a\propto G_m^{-1}h^T=(8/3,0,16)^T$. This brightest preparation has no winding. For normalized z and a, sum the four actual filtered source norms:

$$\sum_i L_i^{(f)}=4\rho^2\frac{39}{54^2}|b|^2\le\boxed{169/648}.$$

Here 39 is the squared norm of the inherited port vector $(1,1,1,6)$; the divisor 54 is retained. This is a maximum squared source amplitude per unit state norm for this sector, not a maximum physical electromagnetic power. Brightness and circulation can be varied separately. The equality state and original H36 source blocks are tested, rather than merely checking an inequality.

### 7. Intersection with GFD closure and electromagnetic algebra

The results expose three different kinds of information that a collective field object contains:

| Read | Exact information in this sector | Information lost |
|---|---|---|
| Signed ring means | C, given winding scale | Elliptic axes and overall phase |
| Intensity Walsh record | Real off-diagonal coherences | Handedness, diagonal ambiguities |
| Coherent filtered time history | m,v,w given q and phase convention | Other H36 sectors |
| Joint intensity and current | Generic rank-one orientation R | Exceptional supports, global phase |

The six real off-diagonal coherences are the real/polar and imaginary/axial data of the triplet density. This relates to the earlier six-edge polar/axial atlas basis, but is not an identification of the density tensor with the Maxwell field strength. Their transformation laws and physical units must be mapped explicitly. The reconstruction shows why a snapshot of circulation alone cannot be a complete boundary record; temporal phase and the independent energy ledger matter. Proof 26's 21 invariant contrasts remain a distinct space. Neither the cubic characteristic polynomial nor the determinant 3376 is a new fundamental physical constant.

### 8. Further research questions generated by the algebra

Explore the exceptional supports with independent local phase probes; extend the history inverse to the inversion-odd collective branch and then to coupled cells; calculate how the coherent state changes under the existing nonlinear gain; compare the two interface channels' boundary energy responses; investigate whether the joint read can supply sufficient data for closure registration without losing the antisymmetric temporal information. The Stage VII nonlinear branch investigation and native spatial propagation are developed in [Chapter 11](../studies/collective-flywheel-and-recruitment/11-radial-vortex-recruitment.md).

### 9. Reproducibility

`collective_algebra.py` implements the orientation inverse, exact matrices and delayed preparation. `test_collective_algebra.py` checks arbitrary ellipticity, exceptional supports, capacity, temporal derivatives and the native block release. `generate_findings.py` produces the temporal histories. All model units are dimensionless. The copied `flywheel_recruitment.py` and `native_h36.py` preserve the previous atlas implementation. See [verification](../studies/collective-flywheel-and-recruitment/VERIFICATION.md) for scope and results.


---

## Part C — Stationary branches and full-state linear stability

*Source study: [12-eightfold-flywheel-stability-and-branch-selection.md](../studies/collective-flywheel-and-recruitment/12-eightfold-flywheel-stability-and-branch-selection.md). Original verification and numerical data are retained in that study directory. Earlier research agendas are historical; see the final synthesis for unresolved questions.*

*Task I · Continuation of [Chapter 10](../studies/collective-flywheel-and-recruitment/10-eightfold-collective-flywheel.md) · November 2026*

**Question.** The existing collective state has a nonlinear self-consistency law, a three-amplitude temporal read, and a core-dependent recruitment response. Does its stationary branch survive perturbations outside the three-amplitude ansatz? Can distinct flywheels have the same total norm? We investigate these questions without changing the inherited Stage VII energy.

![Eightfold geometry](../studies/collective-flywheel-and-recruitment/figures/12-eightfold-collective-flywheel.svg)

### 1. Source reconstruction

The upstream [Stage VII core model](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/core_model.py), blob `41ab7304e6ae46f1e621d8867b001e096e0a6719`, was reopened. The inherited local `stage_vii.py` retains its 33 coordinates, 104 bonds, cross-chamber matrix V, static H0, and constitutive gain. Stage IX H36 is a different Hamiltonian; no stability result is transferred to it. See the original [sustained flywheel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md) and [collective engine](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/collective-engine).

For $\chi=\psi^\dagger V\psi/2$, $\chi_*=59/308$, the model is

$$i\dot\psi=(H_0+g(\chi)V)\psi,\qquad g(\chi)=\frac{2\chi}{\chi_*+|\chi|}.$$

Its energy $E=\psi^\dagger H_0\psi+4[|\chi|-\chi_*\log(1+|\chi|/\chi_*)]$ has complex gradient $(H_0+gV)\psi$. Total norm and this energy are conserved. These are dimensionless mathematical quantities, not rest mass or physical charge.

### 2. Full real linearization [exact]

At a stationary state $p$ with frequency $\omega$, use the rotating frame $\psi=e^{-i\omega t}(p+\delta p)$. Set $L=H_0+gV-\omega I$, $w=Vp$, $d=(\operatorname{Re}w,\operatorname{Im}w)^T$. Since $\delta\chi=\operatorname{Re}(w^\dagger\delta p)$, the **full** real perturbation equation is

$$\frac{d}{dt}\begin{pmatrix}\operatorname{Re}\delta p\\\operatorname{Im}\delta p\end{pmatrix}=J\left[\operatorname{diag}(L,L)+g'(\chi)dd^T\right]\begin{pmatrix}\operatorname{Re}\delta p\\\operatorname{Im}\delta p\end{pmatrix},\qquad J=\begin{pmatrix}0&I_{33}\\-I_{33}&0\end{pmatrix}.$$

The correction has rank one, including for a complex circular flywheel. The bracket is real symmetric. The 66-real-coordinate matrix is Hamiltonian ($A^TJ+JA=0$); finite differences of the **original nonlinear RHS** verify every directional derivative tested. Freezing the gain would discard precisely the perturbation responsible for the instability below.

### 3. Why the three-amplitude calculation can be complete here [exact, within model]

The inherited collective phase geometry embeds three amplitude coordinates for each of the three Cartesian orientation components. Whiten the metric $G$ by $R^TR=G$. The resulting real isometry $B$ has nine columns. Both operators separately obey

$$H_0B=B(I_3\otimes \widehat A),\quad VB=B(I_3\otimes\widehat C),\quad \widehat A=R(M-C)R^{-1},\quad\widehat C=RCR^{-1}.$$

The tests verify both intertwining equations. Hence the nine-dimensional complex space and its orthogonal complement are invariant even before fixing g. The collective operators are identity on the orientation factor. A unitary change of orientation basis maps any normalized complex z to a real coordinate direction without changing H0 or V. The linearization at the collective stationary state therefore splits into:

- one active six-real-coordinate block (three complex amplitudes);
- twelve real orientation-transverse collective coordinates;
- forty-eight real complementary coordinates.

The last sixty directions have skew-adjoint free evolution in the rotating frame, because the rank-one feedback vector lies entirely in the active block. They contribute imaginary or zero eigenvalues. Thus the active block controls exponential linear growth **for this specific isolated collective branch**, not for arbitrary states or local nonlinearities. Neither this U(3) degeneracy nor phase invariance establishes physical spatial isotropy or a preferred TIME face. The independent full-matrix spectra for real, elliptical and circular orientations agree.

### 4. Exact turning-point criterion

Let $y(g)$ be the normalized top eigenvector of $\widehat A+g\widehat C$ with simple top eigenvalue $\omega(g)$. Define $h(g)=y^T\widehat C y/2>0$. The physical branch norm in this model is

$$N(g)=\frac{\chi_*g}{(2-g)h(g)},\quad 0<g<2.$$

Differentiation of the normalized eigenvalue equation gives the Hellmann–Feynman and second-order identities

$$\omega'=2h,\qquad h'=\sum_{j\ne0}\frac{|y_j^T\widehat C y|^2}{\omega-\omega_j}.$$

Let $Q$ span the orthogonal complement of y in amplitude space, $L_\perp=Q^T(\widehat A+g\widehat C-\omega I)Q<0$ and $b=Q^T\widehat C y$. Then $h'=b^T(-L_\perp)^{-1}b$. The norm-preserving linearization has real stiffness $L_\perp+Ng'(\chi)bb^T$, imaginary stiffness $L_\perp$. Its nonzero squared growth rates are eigenvalues of $-L_\perp(L_\perp+Ng'bb^T)$, similar to a symmetric matrix. The rank-one update changes inertia when

$$\boxed{\mathcal R=Ng'(\chi)h'=1.}$$

Since $\chi(g)=\chi_*g/(2-g)$ and $g'=1/\chi'(g)$,

$$\boxed{N'=\frac{\chi'}{h}(1-\mathcal R).}$$

For this simple top branch with h positive, a negative slope is exactly equivalent to a positive squared growth rate; a positive slope means no exponential linear growth. At equality there is an additional zero mode; no conclusion about higher-order stability follows. Phase and orientation neutral modes remain, and the full Hessian need not be definite. This is a derived criterion, not an assumed stability rule.

### 5. Numerical continuation and direct nonlinear witness

![Norm fold and growth spectrum](../studies/collective-flywheel-and-recruitment/figures/full-stage-vii-stability.svg)

The scan in [full-stage-vii-stability.csv](../studies/collective-flywheel-and-recruitment/results/full-stage-vii-stability.csv) samples 136 gains from 0.6 to 1.95. A bracketed zero yields $g_f=0.826827387521$, $N_f=0.958434794300$, $\omega_f=1.042455582312$. The criterion agrees with the full 66-dimensional eigenvalue calculation at the sampled points. No claim is made about uniqueness of turning points outside this range.

At norm one there are at least two distinct stationary configurations:

| Gain | Frequency | Max exponential growth rate |
|---:|---:|---:|
| 0.681551822416 | 1.007624164085 | 6.057417871 |
| 1 (original witness) | 1.100000000000 | no detected positive rate (neutral numerical scale) |

Both satisfy the full original nonlinear stationary equation. At g=0.8 a perturbation along the growing full Jacobian eigenvector was integrated using the original nonlinear equation in its rotating frame. Refining the perturbation from 1e-5 to 1e-7 converges to the predicted exponential amplitude. An initial numerical assertion at 1e-6 missed its threshold (relative error 2.19e-5 versus 2e-5); the additional refinement, not a relaxed threshold, resolved it.

The previous recruitment-isotropy crossing at g=1.346462889394 has $N\approx1.340901454$ and $\mathcal R\approx0.444$. It lies on the no-exponential-growth side of this isolated branch. Thus core loading can change the launch anisotropy without crossing this isolated-cell spectral instability. That observation does not prove a stable coupled lattice or a physical charge state.

### 6. GFD intersection and next investigations

- The same four-face metric that determines the orientation read gives the invariant subspace and removes sixty perturbation coordinates from the exponential-growth problem.
- The turning point gives a concrete possible selection mechanism among mathematical stationary solutions with equal norm; it does not supply dissipation, capture, a physical clock, or a universal occupancy threshold.
- The branch susceptibility h' measures change in the existing cross-chamber interaction, rather than a new independent core oscillator. The next task uses this branch as the starting point for a conservative spatial continuation, not as a fixed source.
- A next stability task should investigate nonlinear orbital stability modulo phase/orientation, then stability of the entire spatial configuration (including symmetry-breaking perturbations), rather than infer it from imaginary linear eigenvalues.

### 7. Reproduction

See `continuation.py`, `test_continuation.py` (first eight tests plus the shared port dictionary), `generate_continuation.py`, [recorded summary](../studies/collective-flywheel-and-recruitment/results/continuation-summary.json) and [continuation audit](../studies/collective-flywheel-and-recruitment/CONTINUATION_VERIFICATION.md). The tests separately verify the operator embedding, exact Jacobian by finite differences, derivative formulas, growth criterion, orientation independence, equal-norm states, and nonlinear time-domain growth. All earlier 30 tests were rerun as part of the combined verification.


---

## Part D — Orientation invariants, energy landscape and turning-point scaling

*Source study: [14-eightfold-flywheel-energy-and-orientation-invariants.md](../studies/collective-flywheel-and-recruitment/14-eightfold-flywheel-energy-and-orientation-invariants.md). Original verification and numerical data are retained in that study directory. Earlier research agendas are historical; see the final synthesis for unresolved questions.*

*Task A · continuation of [Chapter 12](../studies/collective-flywheel-and-recruitment/12-eightfold-flywheel-stability-and-branch-selection.md).* All quantities are dimensionless. The inherited Stage VII energy, metric, bond dictionary and gain are unchanged. Results concern a specified finite Hamiltonian, not physical matter selection.

### 1. Exact collective equation without a rank-one restriction

Use the whitened amplitude matrices $\widehat A=R(M-C)R^{-1}$ and $\widehat C=RCR^{-1}$ from Chapter 12. Stack the three collective embeddings for Cartesian orientation vectors into the real isometry $B\in\mathbb R^{33\times9}$. For a general matrix $X\in\mathbb C^{3\times3}$, use $p=B\operatorname{vec}_F(X)$ (column-major order). The two inherited intertwining equations give

$$i\dot X=(\widehat A+g(\chi)\widehat C)X,\qquad \chi=\tfrac12\operatorname{tr}(X^\dagger\widehat C X).$$

The coefficient is Hermitian at every instant. Thus $\dot X^\dagger X+X^\dagger\dot X=0$, independently of the functional form of the real gain. The full orientation Gram matrix $X^\dagger X$ is conserved, as are rank, singular values, and norm. The isolated rank-one preparation $X=az^T$ retains its orientation ray; an initially rank-three preparation cannot become rank one under this law. This is an exact invariant of the collective subspace, not of arbitrary states of the entire network. The common left unitary evolution can reorganize amplitude loading, but cannot select an orientation from an arbitrary initial collective ray. The actual native embedding, a generic complex rank-three trajectory, Gram and energy conservation were tested independently.

#### GFD intersection

The geometry of the three contrasts and four coupled faces is sufficient to organize the collective orientation algebra; it does not yet fix physical orientation or time. The conserved orientation record could be carried separately from a changing internal winding/core record. An intercell coupling may break this enlarged U(3) symmetry. It is not a physical spatial rotation group. No extra internal reservoir is required by this calculation.

### 2. A one-dimensional energy landscape derived from the native action

Let $y(g)$ be the normalized simple top eigenvector of $\widehat A+g\widehat C$, with $\omega'=2h$, $h=y^\dagger\widehat C y/2>0$. At any fixed norm N insert $\sqrt N y(g)$ into the inherited energy, whether or not this trial point is self-consistent. Write $G(x)=2x/(\chi_*+|x|)$ to distinguish the gain function from the gain parameter g. Then

$$E_N(g)=N(\omega-2gh)+4[Nh-\chi_*\log(1+Nh/\chi_*)],$$
$$E_N'=2Nh'[G(Nh)-g].$$

This follows by cancellation of $N\omega'$ with $2Nh$ and differentiation of the nonlinear term. For the simple upper eigenbranch with $h'>0$, stationarity along this curve is equivalent to gain self-consistency. At a root,

$$E_N''=2Nh'(NG'(Nh)h'-1).$$

At N=1 the lower and upper configurations have energy 0.949454878428 and 0.952004108402, respectively. Their difference 0.002549229974 is an energy separation along the eigenvector family; it is not a proven global activation barrier in the 33-coordinate space. Because the evolution is Hamiltonian, it is not a dissipative attraction mechanism.

![Energy landscape and scaling](../studies/collective-flywheel-and-recruitment/figures/flywheel-energy-landscape.svg)

### 3. Constrained stability: a positive result and a counterexample

On the rank-one collective branch, choose an orthonormal basis perpendicular to y. The two tangent stiffnesses are $L_\perp<0$ and $K=L_\perp+NG'(\chi)bb^T$. For $\mathcal R<1$ the rank-one criterion proves K negative definite. Hence the stationary ray is a strict local maximum of energy on its fixed-norm amplitude sphere modulo global phase. Conservation of norm and energy proves orbital stability within that rank-one collective sector. On the general nine-complex-coordinate collective space, the orientation-transverse amplitudes have negative stiffness except along the top eigenspace. Those neutral directions are tangent to the fixed-norm U(3) orbit; the same constrained Hessian argument gives a strict local maximum transverse to that orbit. This establishes local orbital stability modulo that orbit in the invariant collective sector, not asymptotic attraction.

The full native state has other eigenvectors above the chosen collective frequency. At g=1 there are complementary eigenvalues 1.5 > 1.1. Mixing a normalized complementary eigenvector into the original state at fixed norm raises the energy, whereas a collective tangent lowers it. The full state is a saddle of the constrained energy. This explicit counterexample is checked against the original nonlinear energy, so the local maximum argument cannot prove full-cell orbital stability. Chapter 12's absence of detected exponential growth on the upper branch is not contradicted by this saddle.

### 4. Fold asymptotics: three independent exponents

Write $g_f$ for the observed simple fold, $N_f=N(g_f)$, $\delta=N-N_f>0$, $a=\sqrt{2/N''(g_f)}$. Taylor expansion gives

$$g_\pm=g_f\pm a\sqrt\delta+O(\delta).$$

With $F=2N_f h'_f G'(N_fh_f)h_f$, the energy derivative expands locally as

$$E_N'(g)=F[\delta-\tfrac12N_f''(g-g_f)^2]+O(\delta|g-g_f|+|g-g_f|^3+\delta^2).$$

Integrate between the two stationary roots to obtain

$$E_N(g_+)-E_N(g_-)=\tfrac43 Fa\delta^{3/2}+o(\delta^{3/2}).$$

The nonzero squared growth rates are eigenvalues of the symmetric matrix $D K D$, $D=(-L_\perp)^{1/2}$. If the soft eigenvalue crosses simply with derivative $-s<0$ at the fold, the unstable lower branch has

$$\sigma_-\sim\sqrt{sa}\,\delta^{1/4}.$$

This quarter-power follows because the gain splits as a square root and the eigenvalue is itself a squared growth rate. The upper branch has a correspondingly vanishing small oscillation frequency in the same active block. No physical clock calibration is implied.

| Quantity | Calculated value |
|---|---:|
| g_f | 0.826827387522 |
| N_f | 0.958434794300 |
| N''(g_f) | 3.16082329335 |
| a | 0.795453668817 |
| energy difference coefficient | 0.298796346395 |
| s | 158.433947452 |
| rate coefficient | 11.2261687483 |

The second derivative and soft slope are numerical central differences of the inherited small matrix, not closed-form constants. The three predictions are checked against direct branch roots, native energy and symmetric growth eigenvalues under refinement. At δ=1e-6 the relative errors in the limiting coefficients are below 0.6%. The 17 recorded points in [fold-scaling.csv](../studies/collective-flywheel-and-recruitment/results/fold-scaling.csv) include larger deviations from the asymptotic regime. The fold is verified in the prior bracket; global uniqueness is not established.

### 5. What this adds to GFD

There is now a mathematical distinction between orientation conservation, inventory conservation, self-consistent gain and branch stability. Near the fold, tiny changes in inventory can cause comparatively large changes in the gain and the slow internal perturbation frequency. The result motivates studying how exterior coupling changes the fold and breaks orientation symmetry, rather than identifying the fold with a particle threshold. The next spatial task examines the distinction between fixed gain and fixed inventory explicitly.

### Reproduction

`next_algebra.py` implements the new identities; `test_next_algebra.py` checks the native embedding, derivatives, constrained saddle counterexample and fold asymptotics. `generate_next.py` generates the plot and data. See [verification](../studies/collective-flywheel-and-recruitment/NEXT_VERIFICATION.md).


---

## Consolidation note

All quoted mathematical results remain conditional on the specified model or action. A shared geometric operator is not an identification of physical fields. No direct observation of TetB, physical charge normalization, physical clock, or new derivation of $G$ is claimed. See the [model dictionary](../MODEL_DICTIONARY.md) and [verification register](../CONSOLIDATED_VERIFICATION.md).
