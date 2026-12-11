# Stage VII polar response and static closure matching

The [flywheel follow-up](vortex-followup/REPORT.md) checks the later Stage IX directional Origin and its phase-neutral gravity read. The calculation here uses the earlier Stage VII cell and the specified coherent boundary input.

The Stage VII vortex has a rank-three response to an explicit polar boundary drive. For both inherited port matrices, the response stiffens the specified stationary energy. Proof 27 requires a softening correction. The sign holds for every chamber-odd incident profile that is uniform on each ring's three outer sites. The continued native response is analytic at zero drive and has a fold at finite drive. Together these give two independent obstacles to recovering Proof 27 on this branch.

The static continuum calculation is constructive. A spherical drained interior with a Newtonian parent and a prescribed interface passes its conserved baryonic monopole when the action contains no interface source. Its boundary registration also contains a nontrivial response to each external harmonic. The calculation below gives that response in closed form for a fixed central point mass, including the quadrupole.

## 1. Boundary drive and inherited dynamics

I used the 33-coordinate Stage VII model at norm one and the balanced stationary solution with gain \(g=1\) and frequency \(\omega=11/10\). All microscopic units and the drive normalization are dimensionless. Each of the four faces in both chambers receives the same real coherent incident profile \(r=(1,1,1,6)^\mathsf T\) through one of the inherited full or filtered port matrices. The drive amplitude at face \(i\) of chamber \(s\in\{0,1\}\) is \((-1)^s S_i\cdot\mathbf x/\sqrt8\), with \(S_i\) the tetrahedral sign vector. This gives a real, chamber-odd polar source. The coherent profile and its identification as a *candidate* drive are modeling choices. The calculation does not establish a map from a physical lapse gradient to this incoming coherent amplitude.

The source at site coordinates is \(f(\mathbf x)=B_-(\mathbf x)b\), where \(B_\pm(q)\) is the repository's even or odd embedding of the three amplitudes at orientation \(q\). The source enters the energy as \(-2\operatorname{Re}\langle\psi,f\rangle\). The native matrices give

\[
b_{\rm filtered}=\tfrac{13}{18}(1,0,6)^\mathsf T,
\qquad b_{\rm full}=(10/9,0,13/3)^\mathsf T.
\]

The Python reconstruction verifies the embeddings against both original 33-coordinate operators, using their Gram matrix

\[
\Gamma=\begin{pmatrix}3&-1&0\\-1&3&0\\0&0&1\end{pmatrix}.
\]

The source stays in the odd embedded sector. Both even and odd embedded sectors are invariant for the original onsite matrices. On them the stationary operators are \(A+gC\) and \(A-gC\), respectively, where \(A\) and \(C\) are the upstream three-amplitude matrices. The even orientation is held on the original circular ray. The input profile is held fixed while differentiating the energy.

[Stage VII source at the analyzed commit](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/research/distributed-vortex-recruitment/research/gfd-recursive-causal-closure/core_model.py) · [Port matrices at the analyzed commit](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/research/gfd-geometric-algebra/studies/collective-flywheel-and-recruitment/continuation.py)

## 2. Exact forced stationary solution

Let \(y(g)\) be the balanced even eigenvector continued from \(g=1\), normalized by \(y^\mathsf T\Gamma y=1\). Write

\[
(A+gC)y=\omega y,\qquad h(g)=\tfrac12 y^\mathsf T\Gamma Cy,
\qquad v(g)=(A-gC-\omega I)^{-1}b,\qquad Z=|\mathbf x|^2.
\]

The forced odd amplitudes are \(v\) times the respective components of \(\mathbf x\). Total norm one fixes the even amplitude multiplier to \(\sqrt{1-Zv^\mathsf T\Gamma v}\). The even and odd contributions to the native overlap have opposite signs. Substituting their values into the inherited gain law \(\chi(g)=\chi_*g/(2-g)\) on \(\chi>0\) gives one algebraic equation for \(g\).

\[
h(g)-\frac{\chi_* g}{2-g}
= Z v^\mathsf T\Gamma\left(h(g)I+\tfrac12 C\right)v,
\qquad \chi_*=59/308.
\]

Together with \(\det(\omega I-A-gC)=0\) and \(h=\omega'/2\), this is a parametric algebraic solution. \(v\) is rational in \((g,\omega)\), and \(h\) is rational in them when the eigenvalue root is simple. Use the root connected to the balanced state with \(1-Zv^\mathsf T\Gamma v>0\). At \(g=1\), the determinant of the odd amplitude operator is \(167/25\), and the determinant of the complete 16-coordinate odd block is \(-44767534356/244140625\). The mismatch derivative on the left is \(-51347/581042\). These nonzero values give a locally unique analytic \(g(Z)\) on the selected branch.

Write \(\mathcal H_*(\mathbf x)\) for the stationary energy including the work term. The envelope derivative gives the corrective readback \(Q=-\nabla_{\mathbf x}\mathcal H_*\).

\[
Q(\mathbf x)=m(Z)\mathbf x,\qquad m(Z)=2b^\mathsf T\Gamma v(g(Z)),
\qquad DQ=mI+2m_Z\mathbf x\mathbf x^\mathsf T.
\]

For a general odd drive equivariant under simultaneous permutations of the four face labels, use weights \(b=(a,d,c)^\mathsf T\). An outer site carries ordered labels \((i,j)\) and can read \(a S_i\cdot\mathbf x+d S_j\cdot\mathbf x\). Its stabilizer exchanges the two other labels, so the sum over those other labels adds no independent linear read on the zero-sum subspace. The stabilizer of an inner site leaves only its own face read. Symbolic inversion gives

\[
m(0)=-\frac2{167}(260a^2-90ac-40ad+11c^2-250cd-1540d^2).
\]

Uniformity on each ring's outer sites sets \(d=0\). The remaining two-variable quadratic is positive definite, since its leading entry is \(260\) and its determinant is \(835\). Thus \(m(0)<0\) for every nonzero profile of this kind. The second-face weight changes the outcome. A pure \(d\) drive gives \(m(0)=3080/167>0\). It requires an outer profile that distinguishes the other face index of each site.

| Port | Signed correction slope \(m(0)\) | \(m_Z(0)\) | Numerical fold in \(|\mathbf x|\) |
|---|---:|---:|---:|
| Filtered | \(-9802/13527\) | \(-24.6619811\) | 0.092358870 |
| Full | \(-15262/13527\) | \(-21.7711303\) | 0.095170524 |

The reduced native energy has curvature \(-m(0)I>0\) for the two inherited ports. Proof 27's internal correction has \(DQ(0)=I\) in its own normalization and lowers the energy by \(|\mathbf x|^2/2\) at leading order. Positive rescaling cannot repair this sign. Even a profile with the required sign would have \(Q=m(0)\mathbf x+O(|\mathbf x|^3)\) on this regular branch. Proof 27 instead requires \(Q=\mathbf x-|\mathbf x|\mathbf x+O(|\mathbf x|^3)\). Its correction Hessian has transverse and longitudinal eigenvalues \((1+|\mathbf x|)^{-1}\) and \((1+|\mathbf x|)^{-2}\). The native eigenvalues are \(m\) and \(m+2Zm_Z\). The native dependence on \(Z\) means both change quadratically near zero. Even if one tunes the quadratic contribution to the total energy to zero by a choice of normalization, the next analytic isotropic term is quartic. AQUAL instead starts at cubic order in the drive magnitude. The folds in the table occur away from zero drive and are local to the continued stationary branch.

These results concern a specific coupling and reference branch. A physical next model must justify how the time leg supplies boundary work, then obtain a nonanalytic static limit at zero drive. A critical branch or a singular continuum limit is a possible place to look. Neither the continued stationary solution nor its folds establish asymptotic settlement in the conservative model.

[Proof 27](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/proofs/collective-tetrad-settlement/PROOF.md) · [Atlas model comparison](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/research/gfd-geometric-algebra/chapters/11-radial-vortex-recruitment.md#part-h--exact-intersection-and-unresolved-native-to-settlement-bridge)

## 3. Static boundary registration with a drained child

Prescribe a spherical interface at radius \(R\). The interior has the AQUAL constitutive current \(J=\mu(|\nabla\Phi|/a_0)\nabla\Phi\) and the exterior has Newtonian current \(J=\nabla\Phi\). The shared potential has a continuous trace. Varying that trace in the sum of the interior and exterior static energies with no surface source gives continuity of \(n\cdot J\). The monopole in a drained vacuum interior satisfies

\[
\mu(g_-/a_0)g_-=GM/R^2,
\qquad g_+=GM/R^2.
\]

Hence the parent reads mass \(M\). The ordinary gradient jump \(g_+-g_-<0\) appears as an effective Newtonian sheet \((g_+-g_-)/(4\pi G)\) when the piecewise solution is rewritten as a Poisson equation. If the constitutive current instead has a physical interface source \(\sigma_\Sigma\), the mass in this model is \(M_+=M+4\pi R^2\sigma_\Sigma\). The Poisson-equivalent sheet in the first case and the physical constitutive source in the second case are different quantities.

The full radial potential with zero at infinity can be written as

\[
U(x)=-a_0 r_M\left[s+\log\frac{s-1}{s+1}\right],\quad s=\sqrt{1+x},
\quad \Phi_-(r)=-\frac{GM}{R}+U(x(r))-U(x(R)),\quad \Phi_+(r)=-\frac{GM}{r},
\]

where \(x(r)=g(r)/a_0\) is given by the radial relation below. The choice of additive constant enforces a continuous trace at \(R\).

### Harmonic response of the same fixed interface

Fix the central point source and perturb the potential by a harmonic \(u_\ell(r)Y_{\ell m}\). The regular interior branch excludes a perturbed source multipole at the origin. Equivalently, use the finite variation about the point-source background with fixed central mass. The interior radial equation is

\[
\frac{d}{dr}(r^2\lambda u_\ell')=\ell(\ell+1)\mu u_\ell,
\qquad \lambda=\frac{x(x+2)}{(1+x)^2},\quad \mu=\frac{x}{1+x},
\quad x=\frac{g}{a_0},\quad \frac r{r_M}=\frac{\sqrt{1+x}}x,
\quad r_M=\sqrt{GM/a_0}.
\]

Setting \(t=-1/x\) and factoring out \(x^{-\ell/2}\) converts this equation to Gauss's hypergeometric equation. The solution regular at the origin is

\[
u_\ell(x)=x^{-\ell/2}\,{}_2F_1\left(\tfrac\ell2+p,\tfrac\ell2-p;\ell+\tfrac32;-\tfrac1x\right),
\qquad p=\sqrt{\ell(\ell+1)/2}.
\]

The linearized boundary record for each mode is its admittance \(Y_\ell=\lambda(R)u_\ell'(R)/u_\ell(R)\). This gives the parent the change in the child's flux per change in its trace. In a Newtonian parent the external potential for that mode is \((E r^\ell+C r^{-\ell-1})Y_{\ell m}\). Matching the trace and constitutive flux gives

\[
\boxed{\frac{C}{E R^{2\ell+1}}=\frac{\ell-RY_\ell}{\ell+1+RY_\ell}}.
\]

| \(R/r_M\) | Quadrupole coefficient \(C/(ER^5)\) |
|---:|---:|
| 0.1 | 0.001701196 |
| 1 | 0.103902874 |
| 10 | 0.509337964 |

For \(\ell>0\), \(Z_\ell=r\lambda u_\ell'/u_\ell\) obeys \(dZ_\ell/d\log r=\ell(\ell+1)\mu-Z_\ell-Z_\ell^2/\lambda\). Its derivative is positive at \(Z_\ell=0\) and negative at \(Z_\ell=\ell\) for finite \(r>0\). The regular small-radius solution is \(Z_\ell=\ell-\ell(\ell+1)(r/r_M)^2/(2\ell+3)+O((r/r_M)^4)\), so the scattering coefficient tends quadratically to zero. In the deep field \(u_\ell\) grows as \(r^p\) and \(Z_\ell\sim 2p r_M/r\), so the scattering coefficient tends to \(\ell/(\ell+1)\). The \(\ell=0\) regular potential perturbation is constant and has zero change in flux at fixed central mass.

This is a linear response about a spherical drained interior with a chosen interface. A moving or nonspherical interface, a finite extended source, overlapping ownership and the physical choice of matching action require further calculations. The computed quadrupole coefficient is a dimensionless response to an imposed harmonic in this boundary problem.

[Recursive registration and its radial test](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/FIELD_CLOSURE_AND_RECURSIVE_REGISTRATION.md#64-a-staged-drained-system-test)

## Reproduce

From this directory, with NumPy, SciPy and SymPy installed, run `python solve_closure.py`. The script writes `results.json`. It symbolically checks the determinants, exact zero-drive coefficients and hypergeometric equation. It checks the 33-coordinate stationary residual, directional response, finite-difference energy gradient and response Hessian over three orientations and six drive magnitudes for each port. It also checks the analytic boundary result against independent Riccati integration for 35 combinations of harmonic degree and interface radius.

The maximum stationary residual was \(2.61\times10^{-15}\). The maximum finite-difference error in the energy Hessian was \(2.27\times10^{-8}\). The maximum difference between the analytic and integrated dimensionless boundary admittances was \(2.12\times10^{-12}\).
