# 10 — Eightfold collective flywheel: phase, current and the shared core

*Geometric Algebra Atlas · Gravity Field Dynamics · Electromagnetic research · November 2026*

**Status.** [T] exact identities in specified algebra; [D] consequences of the inherited finite Hamiltonian; [E] proposed physical interpretation. No new physical clock, force normalization or independently imposed core oscillator is introduced.

![Eightfold collective flywheel](../figures/12-eightfold-collective-flywheel.svg)

## 1. Reading the geometry

The supplied visual reference has eight repeated curved blades, a central disk, an inner annulus, eight inward spokes and a large exterior boundary. The consistent blade orientation is a useful prompt for investigating relative phase and collective circulation. The plate regularizes the geometry; it is not a calibrated measurement. An eightfold planar cyclic rotation is **not** a symmetry of the cube. We use the wheel as a diagram of eight registers, not as a literal orthographic image of a stellated octahedron. In particular, a single consistent planar handedness does not prove eight identical outward current signs in space.

The mathematical starting point is the actual [Stage VII sustained flywheel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md), its [octahedral core extension](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/core-flywheel) and the [collective engine](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/collective-engine). The eight constituent vortices occupy stellations, each with three outer tiles. The core is the shared twelve-bond circulation on the eight octahedral faces. It is not an independent ninth oscillator, nor is it the single coordinate O. Stage VII and Stage IX have different weights; the original stationary witness is not silently promoted to the latter model.

## 2. Four paired directions, eight current records [T]

Use the canonical sign frame of [`gfd_algebra.py`](https://github.com/fielddynamics/research/blob/main/research/gfd_algebra.py):

$$S=\begin{pmatrix}1&1&1\\1&-1&-1\\-1&1&-1\\-1&-1&1\end{pmatrix},\quad S^TS=4I,\quad SS^T=4I-J.$$

The eight stellation normals are the rows of $\mathscr S=[S;-S]$. For a unit complex orientation $z\in\mathbb C^3$, let $q=Sz$, $C=-i\bar z\times z$. In the inherited inversion-even sector, the outer and core amplitudes are

$$X^\pm_{ij}=\rho(uq_i+vq_j),\quad y^\pm_i=\rho wq_i,\quad \rho=\sqrt3/8,\quad i\ne j.$$

The eight outward ring-mean currents obey the established law $j=A_0\mathscr S C$, $A_0=|v|^2/16$. Opposite records reverse sign. Their total signed sum is zero, but their squared sum need not vanish. Inverting the Walsh read gives

$$\boxed{C=\frac{\mathscr S^Tj}{8A_0}},\qquad \boxed{\|j\|^2=8A_0^2\|C\|^2}$$

when $A_0\ne0$. The eight currents lie in the three-dimensional grade-one character space. The other five Walsh coefficients vanish in this collective ansatz. This is the sense in which eight ring currents can be driven by one collective orientation. It does not assert that the complete H36 state has only three degrees of freedom.

The eightfold wheel layout can place opposite normals diametrically opposite. Such a numbering is an artificial cyclic coordinate: any sequence with $j_{k+4}=-j_k$ has zero even Fourier harmonics, because each pair contributes $1-(-1)^m$. Its odd harmonics are four real dimensions in general; the additional tetrahedral sum-zero constraint on the four appropriately signed representatives leaves three. An ordinary eight-site circulant hopping model therefore has different symmetry and generally a different spectrum. The Walsh read, not the circular Fourier index, is canonical here.

## 3. A handedness diagnostic and a limitation [T]

The grade-three **linear** read $\sum_s(s_xs_ys_z)j_s$ vanishes. The cubic read does not generally vanish:

$$Q_3=\frac18\sum_s(s_xs_ys_z)j_s^3=6A_0^3 C_xC_yC_z.$$

This inherited core-flywheel identity follows because only the mixed cubic monomial survives the sign sum. It transforms as a sign scalar under the tetrahedral symmetry, since C is axial. It changes sign under $z\mapsto\bar z$. The intensity records $|q_i|^2$ do not change under conjugation. Thus a static intensity-only drawing cannot determine circulation handedness. Nor does a vanishing $Q_3$ establish absence of circulation: an axis-aligned C gives zero while $\|C\|=1$. The existing core-Hodge analysis strengthens this observation to a symmetry obstruction for any phase-invariant sign scalar on that special ray.

## 4. The core is an exact differential read of the rings [T/D]

For distinct i,j, the inherited core current on $y_i^+\leftrightarrow y_j^-$ is

$$I_{ij}=B_0(s_i\times s_j)\cdot C,\qquad B_0=3|w|^2/64.$$

In the tetrahedral frame $s_i\times s_j=\epsilon_{ij}(s_k-s_l)$, where k,l are the complementary indices. The collective-engine oriented difference map D acts on the four means of one chamber:

$$(Dj)_{ij}=\epsilon_{ij}(j_k-j_l),\qquad D^TD=8I-2J.$$

Therefore

$$\boxed{I=\gamma Dj_A},\qquad \gamma=\frac34|w/v|^2.$$

The twelve directed core bonds have zero divergence at each octahedral face in this collective sector. Their squared norm is $4\gamma^2\|j_{\rm all8}\|^2$. The core angular moment is $L_{\rm core}=-|w|^2 C/6$. This recovers the existing current laws, not a new independent core field. The polar–axial edge basis of [Chapter 07](07-twelve-direction-junction.md) is another oriented incidence read: the tetrahedral cross products span the axial circulation space. These two maps have different domains (six unoriented edges versus twelve core bonds), and are linked by the common axial C, not by identifying their matrices entry for entry.

## 5. Which variable actually activates the core? [D]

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

## 6. New intersection: winding and recruitment share a capacity identity [T]

Write $z=x+iy$, with real x,y. Then $C=2x\times y$. For a circular preparation $z=(e_1+ie_2)/\sqrt2$, where $e_1,e_2,C$ form an orthonormal triad,

$$|s_i\cdot z|^2=\tfrac12[(s_i\cdot e_1)^2+(s_i\cdot e_2)^2]=\frac{3-(s_i\cdot C)^2}{2}.$$

Combining this with the physical bond-current formula in the stated graph gives the new identity

$$\boxed{|q_i|^2+\frac{j_i^2}{2A_0^2}=\frac32.}$$

Thus a face with maximal outward winding has the smallest scalar amplitude available in that face's coherent record. If C lies along $s_1/\sqrt3$, the first port has $|q_1|^2=0$ and maximum $|j_1|=\sqrt3 A_0$; each other face has $|q_i|^2=4/3$ and $|j_i|=A_0/\sqrt3$. This is the opposite of interpreting a larger rotation automatically as a larger external scalar read. For an elliptic preparation the more general identity is $|q_i|^2=s_i^T(xx^T+yy^T)s_i$; the circular simplification is not universal.

![Signed winding and recruitment](../figures/14-winding-recruitment-duality.svg)

## 7. From internal circulation to four active ports [D]

The actual Flower overlap is $W=\frac19\begin{pmatrix}0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6\end{pmatrix}$. The filtered alternative is $W_f=hh^T/54$ with $h=(1,1,1,6)^T$. Notice $h^Th=39$, not 54: the inherited Wf is a scaled rank-one operator, **not an orthogonal projector**. This matters for absolute transfer coefficients. We retain the inherited normalization exactly.

In the apex/base port-side indexing used by the native model, the four channel records are

$$p_i=\rho\begin{pmatrix}m q_i+v(q_j+q_i/3)\;(j\ne i)\\wq_i\end{pmatrix}.$$

The three lateral contrasts sum to zero. Wf therefore ignores them directly. Its source norm is proportional to $|3m+6w|^2|q_i|^2$. The full W acts as $-2/9$ on these lateral contrasts, so an empty core does not imply an optically silent port. This is the microscopic origin of the interface-dependent reversal and timing laws developed in [Chapter 11](11-radial-vortex-recruitment.md).

The eight constituent rings, four paired directions and shared core are consequently linked by a small algebra: one complex orientation z, three collective amplitudes m,v,w, exact internal current maps and two inherited external channel operators. The geometry suggests the distinction between internal winding and exterior recruitment; the equations make it explicit.

## 8. Research continuation

1. Extend the current/port complement identity to arbitrary ellipticity by diagonalizing the real symmetric orientation tensor $xx^T+yy^T$ and keeping C as its null axis when rank two. Investigate how the extra eigenvalue ratio is visible in full optical histories.
2. Derive the self-consistent trajectory of m,v,w under four non-identical neighbouring fields. The isolated-cell invariant subspace need not remain invariant when loaded asymmetrically. Use the inherited H36 network rather than freezing the collective ansatz.
3. Compare opposite chirality with equal intensity and equal total model energy under the full and filtered interfaces. Which exterior phase-sensitive observables distinguish them?
4. Explore whether the native Stage VII nonlinear feedback preserves the current–port complement or generates additional Walsh grades. Do not assume a universal current–charge normalization or infer a physical drain from a circulating stationary state.

## Further algebra and relation to GFD

**The flywheel as four vortex tubes through the Field Origin.** The outward ring currents satisfy $j_{-s}=-j_s$ [T]. Measured about the common axis through $s$ and $-s$, a stellation and its antipode therefore circulate the same way: they are the two ends of one vortex tube that passes through the Field Origin, with the same circulation at both ends. There are four tubes, one along each tetrad axis, with strengths $A_0\,s_i\cdot C$. Since $S^TS=4I$, the four tubes rebuild the collective rotation exactly,

$$C=\frac{S^Tj_A}{4A_0},$$

so TetA's four records already carry everything and TetB's four are their continuations. The total $\sum_sj_s$ vanishes.

![The flywheel as four vortex tubes](../figures/17-flywheel-as-four-vortex-tubes.svg)

**Vortex reading.** Helmholtz's theorem says a vortex tube keeps its circulation along its length and cannot end inside the fluid. Here each tube enters at one stellation and leaves at the antipodal one, through the throat. That is GFD's vortex picture, spiral, throat, spiral; the antisymmetry $j_{-s}=-j_s$ is exactly what it requires. Reading the pairs as tubes is the interpretation; the identities are exact.

**One tetrahedral tensor [T].** The third moment $\sum_i s_{ia}s_{ib}s_{ic}=4|\epsilon_{abc}|$ is the only cubic invariant of the frame. It gives this chapter's handedness read $Q_3=6A_0^3C_xC_yC_z$, and it gives the second-order term of the source in [Plate 11](11-radial-vortex-recruitment.md).

**Tests:** `test_10_four_tubes_through_the_origin`, `test_10_11_one_tetrahedral_tensor`.

## 9. Reproduction and provenance

Run `python -m pytest -q test_flywheel_recruitment.py` from the atlas root. The twelve tests jointly cover both chapters. The collective embedding, current dictionary, Walsh reconstruction, cubic read and capacity law are checked independently; the interface calculations are compared to the actual H36 hopping blocks. The earlier core Hodge and geometry proofs are cited, not rerun. See [Chapter 11](11-radial-vortex-recruitment.md) for the spatial continuation, [source register](../SOURCES.md), and [verification](../VERIFICATION.md).
