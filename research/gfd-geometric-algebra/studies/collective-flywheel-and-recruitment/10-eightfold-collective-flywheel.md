# 10 — Eightfold collective flywheel: complete orientation read and delayed core activation

*Gravity Field Dynamics · Collective algebraic investigation I · November 2026*

**Scope.** Exact identities [T], deductions from the specified dimensionless Hamiltonians [D], numerical continuation [N], physical interpretation [O]. This chapter extends the atlas, rather than replacing its earlier results. It asks what information and dynamics are already present in the eight-ring collective state.

![Eightfold collective flywheel](figures/12-eightfold-collective-flywheel.svg)

The eight same-handed blades and shared annulus suggest a collective phase architecture. The drawing is an idealized eight-register diagram, not a calibrated spatial projection. In particular, the cube has no eightfold rotational symmetry. The ring normals remain the eight cube sign vectors; the core is the twelve shared-edge currents of the octahedron, not a ninth independently assigned oscillator. The Stage VII and Stage IX models have different weights and must remain distinct.

## 1. Begin with the existing engine, not a new one

Let $s_i$ be the rows of $S=((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))$. Then $S^TS=4I$, $SS^T=4I-J$. The eight-ring normals are $\mathscr S=[S;-S]$. The inherited inversion-even collective ansatz is

$$q=Sz,\quad X^\pm_{ij}=\rho(uq_i+vq_j),\quad y_i^\pm=\rho wq_i,\quad \rho=\sqrt3/8,\quad z^\dagger z=1.$$

The scalar Origin is zero on this sector. With $m=u-v/3$, the norm is

$$N=\tfrac98|m|^2+|v|^2+\tfrac38|w|^2.$$

The mean ring current is $j_s=|v|^2s\cdot C/16$, where $C=-i\bar z\times z$. The opposite ring reverses its outward signed current. The collective core current on the ordered central bond $(i,j)$ for Stage VII at the original gain is $3|w|^2(s_i\times s_j)\cdot C/64$. Thus one orientation determines both current records. It does not follow that the scalar Origin carries this angular momentum or that a drain exists.

Sources: [Stage VII sustained flywheel](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md), [collective engine](https://github.com/fielddynamics/research/tree/main/research/vortex-induced-triforce-refinement/collective-engine), [Stage IX](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/COUPLED_FIELD_ORIGINS.md), [`gfd_algebra.py`](https://github.com/fielddynamics/research/blob/main/research/gfd_algebra.py).

## 2. Generalize the winding complement to elliptic orientation [T]

The previous circular formula $|q_i|^2=[3-(s_i\cdot C)^2]/2$ assumed unit helicity. For arbitrary $z=x+iy$ define the real orientation tensor

$$Q=xx^T+yy^T,\qquad C=2x\times y.$$

Then $Q\succeq0$, $\operatorname{tr}Q=1$, $QC=0$. Taking the cross products of columns of Q gives

$$\boxed{\operatorname{adj}Q=CC^T/4.}$$

The nonzero eigenvalues therefore solve $\lambda^2-\lambda+|C|^2/4=0$:

$$\lambda_\pm=(1\pm\sqrt{1-|C|^2})/2.$$

The magnitude of circulation fixes the ellipticity but not the axes of the ellipse. At $|C|=1$, $Q=(I-CC^T)/2$; at $C=0$, Q is rank one. The intensity read is $I_i=s_i^T Qs_i$. This generalization explains why the circular complement is not a universal scalar law: a generic elliptic orientation also has an independent in-plane anisotropy. The adjugate identity was tested on complex triplets, not only the circular cases. It is an algebraic phase capacity, not a physical energy bound.

## 3. A new joint Walsh reconstruction [T]

The four intensity samples alone are invariant under conjugation. The eight signed circulation samples reverse under it. Combine the two rather than treating them as separate engines.

Since the product of the three coordinates of every row of S is +1, the intensity is

$$I=\mathbf1+2S(Q_{yz},Q_{zx},Q_{xy})^T.$$

Hence $S^TI/8$ gives the three real off-diagonal entries. The signed ring means determine $C=\mathscr S^Tj/(8A_0)$ for $A_0=|v|^2/16\ne0$. Define $R=zz^\dagger$. Its three cyclic off-diagonal entries are

$$\boxed{(R_{yz},R_{zx},R_{xy})^T=\tfrac18 S^TI-\tfrac i2 C.}$$

Call these entries a,b,c. The rank-one relations imply

$$R_{xx}=|bc/a|,\qquad R_{yy}=|ca/b|,\qquad R_{zz}=|ab/c|.$$

The Hermitian matrix R is therefore exactly reconstructed for all three nonzero triplet components. Its normalized eigenvector of eigenvalue one recovers z up to global phase. This is an explicit nonlinear inverse for the combined read. It is not a 36-state inverse: it assumes the collective ansatz, known normalization and nonzero winding calibration. Nor is it a phase-independent determination of m,v,w; those are separate coordinates studied below.

### Exceptional records

With two nonzero components, the trace and off-diagonal product determine an unordered pair of populations. For example $(\sqrt{0.8},i\sqrt{0.2},0)$ and $(\sqrt{0.2},i\sqrt{0.8},0)$ have identical I and C but different R. With one component, all four intensity samples are one and C is zero, independent of the selected Cartesian axis. Thus generic injectivity has a real singular set. A complete measurement strategy cannot silently assume away these cases. Measuring a diagonal contrast would resolve the example; no native read selecting that contrast is proved here.

### Angular variance and handedness

For circular z, $I_i-1=-s_i\cdot(C_yC_z,C_zC_x,C_xC_y)$, giving

$$\boxed{\sum_i(I_i-1)^2=4(C_x^2C_y^2+C_y^2C_z^2+C_z^2C_x^2).}$$

The minimum zero occurs for a coordinate-axis C; the maximum 4/3 occurs for body-diagonal C. The latter makes one port dark and the other three have intensity 4/3. The existing cubic handedness read is $6A_0^3 C_xC_yC_z$. Together these show that anisotropy and handedness are distinct invariants: equal intensities along a coordinate-axis orientation need not mean no rotation, and chirality cannot be extracted from I alone. Reflection acts axially on C. A drawing of uniform blades does not determine the actual chirality.

## 4. The coherent port read obeys its own exact third-order equation [T/D]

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

## 5. New preparation: suppress the first two launch moments [T/D]

Solving $ha=hMa=0$ gives the unique line

$$\boxed{a_*\propto(-2,57/28,1)^T.}$$

The next moment is $hM^2a_*=-422/7$ before normalization, while the norm of the unscaled state is $7071/784$. The initial state has nonzero winding and nonzero core occupation; their coherent filtered record cancels. The first derivative also cancels. Its coherent read starts at order $t^2$, as opposed to order $t$ for the original row-closed, empty-core preparation. There is no permanent darkness within this restricted model because the read matrix is invertible. The full interface remains bright for this preparation.

The corresponding neighbouring-cell amplitude starts at order $t^3$ because one further intercell hop is required. The direct squared norm starts at order $t^6$. Chapter 11 shows that the delay is inherited by all radial shells, not just the first neighbours.

![Coherent read histories computed from the native reduced matrix](figures/collective-read-histories.svg)

This is an example of internal phase organization controlling the availability of external excitation without changing the field's geometry. It is not an imposed controller; the preparation was obtained by taking the kernel of the native temporal read. It is not a proof that the field selects the delayed state spontaneously.

## 6. Sharp capacity bound for the filtered read [T]

By Cauchy–Schwarz in the norm metric,

$$|ha|^2\le(hG_m^{-1}h^T)(a^\dagger G_ma)=104N.$$

Equality requires $a\propto G_m^{-1}h^T=(8/3,0,16)^T$. This brightest preparation has no winding. For normalized z and a, sum the four actual filtered source norms:

$$\sum_i L_i^{(f)}=4\rho^2\frac{39}{54^2}|b|^2\le\boxed{169/648}.$$

Here 39 is the squared norm of the inherited port vector $(1,1,1,6)$; the divisor 54 is retained. This is a maximum squared source amplitude per unit state norm for this sector, not a maximum physical electromagnetic power. Brightness and circulation can be varied separately. The equality state and original H36 source blocks are tested, rather than merely checking an inequality.

## 7. Intersection with GFD closure and electromagnetic algebra

The results expose three different kinds of information that a collective field object contains:

| Read | Exact information in this sector | Information lost |
|---|---|---|
| Signed ring means | C, given winding scale | Elliptic axes and overall phase |
| Intensity Walsh record | Real off-diagonal coherences | Handedness, diagonal ambiguities |
| Coherent filtered time history | m,v,w given q and phase convention | Other H36 sectors |
| Joint intensity and current | Generic rank-one orientation R | Exceptional supports, global phase |

The six real off-diagonal coherences are the real/polar and imaginary/axial data of the triplet density. This relates to the earlier six-edge polar/axial atlas basis, but is not an identification of the density tensor with the Maxwell field strength. Their transformation laws and physical units must be mapped explicitly. The reconstruction shows why a snapshot of circulation alone cannot be a complete boundary record; temporal phase and the independent energy ledger matter. Proof 26's 21 invariant contrasts remain a distinct space. Neither the cubic characteristic polynomial nor the determinant 3376 is a new fundamental physical constant.

## 8. Further research questions generated by the algebra

Explore the exceptional supports with independent local phase probes; extend the history inverse to the inversion-odd collective branch and then to coupled cells; calculate how the coherent state changes under the existing nonlinear gain; compare the two interface channels' boundary energy responses; investigate whether the joint read can supply sufficient data for closure registration without losing the antisymmetric temporal information. The Stage VII nonlinear branch investigation and native spatial propagation are developed in [Chapter 11](11-radial-vortex-recruitment.md).

## 9. Reproducibility

`collective_algebra.py` implements the orientation inverse, exact matrices and delayed preparation. `test_collective_algebra.py` checks arbitrary ellipticity, exceptional supports, capacity, temporal derivatives and the native block release. `generate_findings.py` produces the temporal histories. All model units are dimensionless. The copied `flywheel_recruitment.py` and `native_h36.py` preserve the previous atlas implementation. See [verification](VERIFICATION.md) for scope and results.
