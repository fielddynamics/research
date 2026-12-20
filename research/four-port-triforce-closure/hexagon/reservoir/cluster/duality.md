# Can the other chamber supply the missing fluctuations?

Run `python dilation.py` alongside `model.py` with NumPy and SymPy. See `dilation.txt` and `memory.csv`. This test starts with the [six-sector overlap model](https://github.com/fielddynamics/research/tree/ced25c5a6abaaab6fc0a54751cb1b08398b74df2/research/four-port-triforce-closure/hexagon/hex-boundary) and the same central-zero station coordinates as the cluster study.

## A geometric construction before tile averaging

In each ordered sector $i\ne j$ the overlap area table for central and lateral labels is $\left(\begin{smallmatrix}2&1\\1&4\end{smallmatrix}\right)/18$ in tile units. Represent each unit of $1/18$ by one row with the corresponding pair of tile labels. This gives 48 rows. **Assume** that the remaining tip of each lateral tile is identified with the same label across the two descriptions, adding eight rows per lateral tile. These are bookkeeping cells for reflected area, not additional points in the physical overlap. Let $A,B$ be the resulting $72\times4$ label indicators divided by $\sqrt{18}$. Then

$$
A^TA=B^TB=I,\qquad B^TA=F=W_{\rm closed}.
$$

For $R=(I-AA^T)B$ we have the exact geometric identity

$$
A^TR=0,\qquad R^TR=I-F^2.
$$

The two tile spaces share the constant and span seven dimensions. The other three directions have singular couplings $\sqrt{56}/9,\sqrt{77}/9,\sqrt{77}/9$. Their squares are the fractions of squared norm missing after projection. The choice of area grid is immaterial to this identity. The six vertices by themselves lack the central tile data.

For three levels use $A_*=A^{\otimes3}N,\ B_*=B^{\otimes3}N$, $N=U/\sqrt{192}$ with the orbit matrix of model.py. Tensoring is the v4 model assumption. Here $B_*^TA_*=M$ and $D=\sqrt{I-M^2}$ is positive definite. Define
$Z=(B_*-A_* M)D^{-1}$. Then $[A_*,Z]$ has orthonormal columns and

$$
[B_*,\,A_*D-ZM]=[A_*,Z]
\begin{pmatrix}M&D\\D&-M\end{pmatrix}.
$$

This constructs the complementary chamber coordinates from the unresolved part of the refined field. The second block of the new frame is a convenient orthonormal choice. Geometry has not identified these directions with independent material degrees of freedom. The defect ranks on one tile alphabet, all addresses and invariant contrasts are 3, 63 and 21 respectively. Fourteen circulating station directions alone cannot supply a rank-21 linear innovation.

For $Y=CS$, $T=YM$, the complementary covariance for unit isotropic input is
$YD^2Y^T=I-TT^T$. One completion transports the visible output by $Y$ only. Rotating its hidden input by $Y^T$ gives the canonical completion. Both are tested. Distinct choices become physically distinct when the same hidden coordinates are fed back.

## Equilibrium is possible, fresh noise is a different condition

An isotropic standard Gaussian refined field gives independent coordinates in orthogonal subspaces. This proves the one-step covariance and exponential dipole marginal under that prior. A useful converse holds in the singular-mode frames. Suppose the input chamber vectors are independent, possess moment generating functions near zero, and the output chamber vectors are also independent. For input log moment generating functions $f,h$, output independence implies a zero mixed Hessian,

$$
M f''(Ms+Dt)D-D h''(Ds-Mt)M=0 .
$$

The two arguments vary independently near zero since the block map is orthogonal. Invertibility of both $M,D$ makes each Hessian constant. Thus both inputs must be Gaussian, allowing degeneracy. This characterizes the Gaussian condition given independence in both frames. It does not derive independence. Unit variance remains a choice.

As a counterexample, take independent unit signs on the equal-area product rows. The two frames have zero cross covariance between visible and complementary coordinates. Their distribution remains discrete. Each coarse address averages $18^3$ signs with unit variance normalization. For a rank-two dipole projector $G$ in address coordinates, its diagonal has 36 entries of $1/18$ and 28 zeros. The fourth cumulant of the averaged signs is $-2/18^3$, so the energy variance is $1-\sum_iG_{ii}^2/(2\cdot18^3)=1-18^{-4}$. Further arbitrary subdivision could improve this approximation by adding independent variables. The correlation length cannot be inferred from area fractions.

## A universal two-step obstruction for minimal completions

Write any real orthogonal 42-dimensional completion as $O=\left(\begin{smallmatrix}T&B_1\\ C_1&D_1\end{smallmatrix}\right)$. Then
$B_1B_1^T=I-TT^T,\ C_1^TC_1=I-T^TT$. Both square blocks have smallest singular value $\sqrt{56}/9$. Consequently

$$
(O^2)_{AA}-T^2=B_1C_1,\qquad
\sigma_{\min}(B_1 C_1)\ge 56/81.
$$

This bound holds for every orthogonal choice of the hidden basis with the minimal 21 hidden modes. In comparison $\|T^2\|_2\le25/81$. For a standard joint Gaussian the visible lag-two covariance is $(O^2)_{AA}$, whereas independent fresh hidden inputs give $T^2$. The visible and hidden vectors remain independent at each equal time in the closed Gaussian equilibrium, even though the hidden vector remembers previous visible states. No convergence from arbitrary initial conditions follows from orthogonality.

For the two-column orthonormal dipole frame $H$ on stations 0, 7, 14, Gaussian fourth moments give the normalized energy autocorrelation $\|H^T(O^j)_{AA}H\|_F^2/2$. Compare with $T^j$ for fresh inputs in memory.csv. The full-vector singular bound need not hold for a compressed dipole read. A larger stream of fresh fields could remove this memory, but requires additional dynamics.

## Implication for Chapter 7

A closed two-chamber Gaussian equilibrium is compatible with the one-pair static entropy cost $W(b)=-b-\ln(1-b)$ under the specified mean-vacancy constraint. Temporal independence is unnecessary for that static statement. A uniform fixed-norm state on the same 42 coordinates instead gives a zero-load susceptibility $40/44=10/11$. Neither the equilibrium measure nor the energy conversion per constrained pair is fixed by the complementary area calculation. A direct discriminating measurement is the two-step cross covariance of the full station amplitudes after a known excitation, followed by a port-energy correlation measurement.

## Numerical discriminator

In the canonical completion the lag-two dipole-energy correlation is 0.87143903, compared with numerical zero for fresh inputs and for the output-only transport completion. At lag 21 the same three values are 0.00556608, approximately zero and 0.02037221 respectively. These are Gaussian ensemble correlations. A null result at lag two alone can miss substantial memory in the other stations.
