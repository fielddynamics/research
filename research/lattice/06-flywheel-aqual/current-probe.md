# The Stage VII current and the AQUAL circulation drive

**Supplement to [Study 06](README.md) · Original Stage VII graph at gain 1**

This calculation uses the original paper's coefficient convention. In the Python embedding the same state has coefficients multiplied by $\sqrt{3/8}$. The later nonlinear stationary branches in Study 06 change the eigenvector as the gain changes. The all-time individual bond bound below belongs to the original linear witness only.

For a circular body-diagonal preparation, the original 33-site flywheel produces the same skew matrix as the lattice's inter-chamber generator, up to sign and core occupation. This is an identity of bond currents. It does not equate the Hamiltonian with a current or determine a field boundary condition.

## The exact matrix match

Use the [sustained Stage VII model](https://github.com/fielddynamics/research/blob/82cbad6/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md) and the [normalized collective coordinates](https://github.com/fielddynamics/research/blob/82cbad6/research/vortex-induced-triforce-refinement/collective-engine/closed-algebra/README.md). Write $S$ for the four Hadamard signs starting with $(1,1,1)$ and ending with the three rows with two minus signs. Its rows are $s_i$, and $S^TS=4I$. In the inversion-even collective sector let $C=-i\bar z\times z$ be the circulation vector and $N_c$ the total squared amplitude on the eight central faces. The positive-to-negative chamber currents are

$$
J_{ij}=\frac{N_c}{8}(s_i\times s_j)\cdot C,
\qquad J=-\frac{N_c}{8}S[C]_\times S^T,
\qquad S^TJS=-2N_c[C]_\times.
$$

The current convention is positive from $i$ to $j$. Both the row and column sums vanish. In the order $(S,-S)$ the full skew current matrix is $J_8=\left(\begin{smallmatrix}0&J\\-J^T&0\end{smallmatrix}\right)$.

Set $n=(1,1,1)/\sqrt3$, $N=\sqrt3[n]_\times$, $B=SNS^T/8$. In the same order the original lattice determinant $K$ has all four blocks equal to $B$, because antipodal vertices have identical rows. Parity $D$ reverses the signs of the off-diagonal blocks under conjugation. Therefore, for $C=n$,

$$\boxed{J_8=-N_c T_1,\qquad T_1=(K-DKD)/(2\sqrt3)}.$$

Reversing the circulation reverses the current. At zero core occupation the current vanishes. In this aligned state six of the twelve central bonds carry nonzero current once the core is active. The scalar center remains dark. The other two shell generators do not follow from this identification.

### Compatibility with all eight outer vortices

The general sufficient bound in §4 of the Stage VII paper is too coarse for a body diagonal. For a unit circular state about $n$, $q=Sz$ has $q_0=0$, $|q_i|=2/\sqrt3$ for $i>0$, and $|q_j-q_k|\le2$. In the published ring-current estimate the row-shift correction vanishes for row zero. On each other row the ratio of its magnitude to the unshifted current is bounded by

$$6\,|u-v/3|/|v|\le 28\sqrt{22}/219<0.600.$$

This uses the witness's all-time bounds $|v|\ge73/77$ and $|u-v/3|\le2\sqrt{22}/99$. Thus all 24 outer bonds retain their directed senses for this choice too. Core circulation is internal and divergence-free.

## A candidate scalar read and its limits

For a real probe direction $p$ and $N_c>0$, encode four contrasts $Sp$. Then $-2JSp/N_c=S(C\times p)$. The tetrahedral cubic moment gives

$$\boxed{\frac1{24}\sum_i\left[-2(JSp)_i/N_c\right]^3
=Y(C\times p),\qquad Y(w)=w_xw_yw_z}.$$

For $C=n$ this is precisely the circulation drive used in Study 05. The ordinary moment of $Sp$ gives $Y(p)$ instead. The previously published [cubic orientation read](https://github.com/fielddynamics/research/blob/82cbad6/research/vortex-induced-triforce-refinement/core-flywheel/README.md) gives a scalar proportional to $Y(C)$. It has no free angular argument. These three contractions answer different questions.

One operational meaning of $JSp$ is the instantaneous change in the **central-bond** current sums if the four negative-chamber central amplitudes are multiplied by $1+\eta(Sp)_j$. The derivative at zero is exactly $JSp$ by bilinearity. This test changes the input, retains the Hamiltonian and excludes currents on other bonds. It does not prove that the system applies that probe, divides by $N_c$, takes the cubic moment, or supplies a Dirichlet trace to AQUAL. Without normalization the sum of cubes equals $-3N_c^3Y(C\times p)$, and the witness's initially empty core makes it order $t^6$ at startup.

### Why the orientation matters

The angular polynomial is harmonic precisely when

$$ (C_yC_z,C_zC_x,C_xC_y)\times C=0.$$

This follows by taking its Cartesian Laplacian with respect to $p$. If all three components are nonzero, division gives $C_x^2=C_y^2=C_z^2$. With one zero and two nonzero components the condition fails. With two zeros the entire polynomial vanishes. **A nonzero pure degree-three harmonic of this unprojected form requires a body diagonal.** Generic axes produce a degree-one admixture on the sphere.

The [orientation-invariants study, §1](https://github.com/fielddynamics/research/blob/82cbad6/research/gfd-geometric-algebra/studies/collective-flywheel-and-recruitment/14-eightfold-flywheel-energy-and-orientation-invariants.md) proves that the isolated collective evolution preserves the spatial Gram even under its real scalar feedback. A rank-one input retains its initial orientation ray. A prepared body diagonal is compatible with the model. Selection from a generic input would require additional dynamics. An important next test is whether an existing intercell or boundary coupling selects such a ray and implements the cubic probe. The [optical read](https://github.com/fielddynamics/research/blob/82cbad6/research/hadamard-null-cone-vortex-flywheel/OPTICAL_FOUR_PORT_RESONATOR.md) is a coherent linear amplitude measurement, distinct from the proposed current moment.

### Verification

[verify_currents.py](verify_currents.py) runs the original graph at 18 snapshots and compares 1,500 signed cubic measurements. See [the time samples](check.csv) and the [test log](tests.txt). The coordinate axis gives a zero cubic control. The generic axis $(1,2,3)$ has a degree-one harmonic admixture and vanishing mean current on one opposite ring pair.
