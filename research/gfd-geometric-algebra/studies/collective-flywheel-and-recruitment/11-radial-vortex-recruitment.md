# 11 — Radial vortex recruitment: native transit algebra, coherent shell propagation and nonlinear reversal

*Gravity Field Dynamics · Collective algebraic investigation II · November 2026*

**Scope.** Exact geometry and Hamiltonian identities [T], specified model deductions [D], numerical branch continuation [N], physical interpretation [O]. The goal is to investigate how a collective vortex can excite an extended lattice using the inherited interactions, not to assign a new radial force law to the design.

![Radial vortex recruitment](figures/13-radial-vortex-recruitment.svg)

The visual geometry suggests six long chains alternating with six shorter ones around a central region. This is an angular analogy to the twelve second-neighbour displacements. In the actual axial projection the directions lie on two hexagons of radii ratio $\sqrt3$. No radial scale is extracted from the drawing. The physical electric-field interpretation requires a conserved signed source; the calculations below instead describe native wave amplitudes and source norms.

## 1. Four initial directions generate twelve second-neighbour routes [T]

Use the same canonical tetrahedron S and diamond bipartite convention as [Chapter 10](10-eightfold-collective-flywheel.md). A root on sublattice A has four B neighbours at $-s_i$. A nonreturning second hop goes to $-s_i+s_j$, $j\ne i$. The twelve vectors are all distinct. There are six unoriented pairs. In particular $K(K-1)=12$ for K=4, but these are routes involving two cells, not twelve new active ports.

Their structure factor is already encoded in the previous filtered Bloch dispersion:

$$\tau(k)=\left|\tfrac14\sum_i e^{ik\cdot s_i}\right|^2=\tfrac14(1+3\phi(k)),\quad \phi=\tfrac1{12}\sum_{i\ne j}\cos[k\cdot(s_i-s_j)].$$

This is the same difference frame that yields the incidence Gram $4I-J$ in the GFD coupling algebra. Unlike merely counting routes, we now derive the operator and time order at which they actually communicate.

## 2. The native intermediate field has a transit bottleneck [T/D]

Let $F_i$ be the four-column embedding of port i on one side of H36. The tile records of distinct ports are disjoint. The opposite-side embeddings are $F_{i+4}$. In the native integer H36, for distinct ports on the same side,

$$F_j^TF_i=0,\quad F_j^THF_i=0,\qquad K_{ji}=F_j^TH^2F_i\ne0.$$

This holds for all twelve ordered pairs on either side. A new exact formula is obtained by assigning the three lateral coordinates their original labels, leaving c as the central coordinate:

$$\boxed{K_{ji}=\sum_{\ell\notin\{i,j\}}(e_\ell^{(j)}+e_c)(e_\ell^{(i)}+e_c)^T.}$$

There are precisely two complementary labels. For i=0,j=1 (zero-based; lateral labels in increasing order) the block is

$$K_{10}=\begin{pmatrix}0&0&0&0\\0&1&0&1\\0&0&1&1\\0&1&1&2\end{pmatrix}.$$

It has rank two. The two terms represent internal two-bond paths on the existing geometry. This is a substantive algebraic role for the four coupled face labels: changing direction at an intermediate field object uses the two remaining labels. It is not a literal two-step external clock. All 24 native blocks have been independently compared entry by entry to this formula.

## 3. The two interfaces select different transit channels [T]

The original Flower overlap is

$$W=\tfrac19\begin{pmatrix}0&2&2&1\\2&0&2&1\\2&2&0&1\\1&1&1&6\end{pmatrix},\qquad W_f=hh^T/54,\quad h=(1,1,1,6)^T.$$

(The four-port vector h here is not the three-amplitude read row of Chapter 10.) The effective two-hop channel block is $WK_{ji}W$. Let the two columns be $v_1=W(e_\ell+e_c)$, $v_2=W(e_{\ell'}+e_c)$. Their Gram is

$$V^TV=\tfrac1{81}\begin{pmatrix}68&64\\64&68\end{pmatrix}.$$

Input and output blocks differ by port-label permutations, so the singular values of the full transit are exactly

$$\boxed{\sigma_+=44/27,\qquad \sigma_-=4/81.}$$

The common combination of complementary paths is 33 times stronger in amplitude than their difference in this leading block. The filtered interface removes the latter channel, since $h^T K_{ji}h=98$ and

$$\boxed{W_f K_{ji}W_f=(98/54) W_f.}$$

The normalization matters: these are Taylor/resolvent coefficients, not transmission probabilities or a standalone lossless scattering matrix. A coefficient greater than one is not a violation of conservation of the full Hermitian evolution. Both interface choices are inherited model alternatives, not physical branch selection.

## 4. Independent confirmation from the existing spectral response [T]

The prior spatial algebra gave the same-side filtered port resolvent $\mathcal A(z)=r(z)I+[s(z)-r(z)]J/4$ (z here is frequency). A large-z expansion for distinct ports gives

$$\boxed{\frac{s(z)-r(z)}4=\frac{49}{27z^3}-\frac{385}{27z^4}+O(z^{-5}).}$$

This follows independently by expanding the rational functions in `spatial_algebra.py`. In the original matrix resolvent, the first coefficients are $P_j^TP_i$, $P_j^THP_i$, $P_j^TH^2P_i$, with $P_i=F_i h/\sqrt{54}$. The first two vanish and the third is 98/54=49/27. The next coefficient is -770/54=-385/27. The rational boundary response and direct native path counting therefore encode the same internal transit delay. This is the intersection with recursive Schur elimination in Proof 26: a boundary operator retains dynamic information lost by replacing it with a static scalar coupling.

## 5. From local delay to a radial shell expansion [T/D]

Write $\mathbb H$ for the full diamond network of H36 cells with reciprocal intercell hopping $-F_iWF_{i+4}^T$. For a root-supported initial state x,

$$\Psi(t)=\sum_{p\ge0}\frac{(-it)^p}{p!}\mathbb H^p\Psi(0).$$

To reach a cell at graph distance d, a shortest nonbacktracking path requires d intercell hops and two internal steps at each of the d-1 intermediate cells. A backtracking hop returns through the same port and cannot shorten the required distinct-port transitions along the reduced path. Therefore the first possible arrival exponent is $p_d=3d-2$. This is a lower bound; cancellation can raise it. If the root launch moments vanish through order $\ell-1$, the first possible exponent increases to $p_d+\ell$. The three collective preparations of Chapter 10 have $\ell=0,1,2$ in the filtered interface. In the full interface all three are initially bright.

The actual first-arrival vector can be calculated by multiplying the intercell blocks along every shortest path, inserting $H^2$ at each intermediate cell and $H^\ell$ at the source, and summing coherently. The tests compare that independent recursion with the powers of the full sparse matrix on an 83-cell ball (shell populations 1,4,12,24,42). The lower-bound orders are attained in each *aggregate shell* for these preparations:

| Shell | Bright power of t in norm² | Filtered row-closed | Filtered double-dark |
|---:|---:|---:|---:|
| 1 | 2 | 4 | 6 |
| 2 | 8 | 10 | 12 |
| 3 | 14 | 16 | 18 |
| 4 | 20 | 22 | 24 |

![Native shell onset orders](figures/multishell-onset.svg)

This is a new dynamical distinction from graph distance alone. The twelve second-neighbour shell has a leading norm-squared exponent of eight for a bright launch, not four as in a scalar nearest-neighbour adjacency model. It results from the geometry *and* the internal H36 hopping. Sparse time evolution independently converges to the three second-shell coefficients. This is an early-time Taylor law, not a strict finite-speed light cone, propagation velocity, or three physical clock ticks per hop. At later times all higher paths contribute.

## 6. Geometric interference can be factored out exactly for filtered paths [T/D]

Define the four source factors $a_i=h^TF_i^TH^\ell x$. For a target cell v and its arrival port j, let the integer $n_{vji}$ count shortest paths launched through i and ending through j. Then the first possible shell vector is

$$\boxed{Y_{v}^{(d)}=(-1)^d\frac{(49/27)^{d-1}}{54}\sum_j F_{j+4\sigma(v)}h\sum_i n_{vji}a_i.}$$

Here $\sigma(v)$ is the sublattice (0 for A and 1 for B). This is the unscaled coefficient of $\mathbb H^{p_d+\ell}$, before the Taylor factorial. The proof is induction: each new change of port contributes exactly 49/27 by Section 3, leaving the geometric path count. Output port embeddings have disjoint support. If T_d has rows $n_{vj:}$, the leading shell squared norm is therefore

$$\boxed{N_d(t)=\frac{39(49/27)^{2d-2}}{54^2[(3d-2+\ell)!]^2}\ a^\dagger T_d^TT_d a\ t^{2(3d-2+\ell)}+O(t^{2(3d-2+\ell)+1}).}$$

This is a factored radial recruitment law, derived from the native graph rather than fitting an assumed envelope. It cleanly separates the microscopic transfer coefficient, temporal order, route geometry and preparation. It remains valid for zero leading coefficient, in which case the actual arrival order is higher.

### The path Gram is another four-port common/contrast operator

By tetrahedral permutation symmetry $T_d^TT_d=A_d I+B_dJ$. A 147-cell ball gives the following exact integer values through five shells:

| d | Cells | A_d (contrast) | B_d | A_d+4B_d (common) |
|---:|---:|---:|---:|---:|
| 1 | 4 | 1 | 0 | 1 |
| 2 | 12 | 3 | 0 | 3 |
| 3 | 24 | 9 | 0 | 9 |
| 4 | 42 | 17 | 4 | 33 |
| 5 | 64 | 61 | 14 | 117 |

![Coherent path interference](figures/path-interference.svg)

The first three shells do not mix different launch directions at the same arrival port in this shortest-path read. At the fourth and fifth shells the off-diagonal count is nonzero. A common launch and a contrast launch with the same four-vector norm then recruit different total leading shell norm, because distinct routes interfere. The collective flywheel contrast has $\sum_i a_i=0$ and sees only A_d. For instance, the loaded bright filtered preparation has shell-1 coefficient 0.0062530063 and shell-2 coefficient 0.0001072636; the latter equals the former times $3(49/27)^2/(4!)^2$. The integer Gram was computed from all shortest paths; its lift was checked for every target through five shells for three preparations, not only one visually appealing route. Shell counts are not the same as the recursive Triforce address counts or inventory records. In particular the fourth graph shell has 42 cells and the fifth 64; this does not identify them with Proof 26's ledger.

## 7. Nonlinear branch: does the recruitment reversal survive the existing self-consistency? [N/D]

The previous atlas derived for a trial collective state the full-interface angular coefficient

$$\Xi=3|4m+w|^2+|3m+6w|^2-\tfrac{16}{3}|v|^2.$$

The per-port squared launch is $\rho^2[16|v|^2+\Xi |q_i|^2]/81$. At m=0, the zero is $|w/v|=4/\sqrt{117}$. But holding m=0 while varying w does not follow the actual nonlinear branch. We therefore continue the inherited Stage VII nonlinear model, separately from H36.

The original reduced family is $M_7(g)=M_7-C_7+g C_7$ with

$$M_7=\begin{pmatrix}-2&1/2&-2\\-1/2&1&-1\\-5&-1&-89/10\end{pmatrix},\qquad C_7=\begin{pmatrix}0&-1/2&0\\-1/2&0&-1\\1&-3&1\end{pmatrix}.$$

The metric is $G=[[3,-1,0],[-1,3,0],[0,0,1]]$. For normalized eigenvector x in that metric, $\chi_x=x^TGC_7x/2$; the nonlinear gain at inherited scale t=1 is $g=2\chi/(\chi_*+|\chi|)$ with $\chi_*=59/308$. On the positive-gain branch, the required norm is $n=\chi_*g/[(2-g)\chi_x]$. Continue the largest-eigenvalue branch and discard no data: a negative required norm marks absence of a physical state in that branch prescription. Evaluate $\Xi$ on its eigenvector (global normalization does not affect its sign). A scan of 191 gains and a bracketed root give:

| Quantity | At angular reversal |
|---|---:|
| Gain g | 1.346462889394 |
| Required branch norm | 1.340901454019 |
| Frequency | 1.268295291002 |
| u | 0.19121700 |
| v | 0.59802050 |
| w | -0.21476966 |
| Reduced maximum growth-rate squared | -4.472984490887 |

![Nonlinear branch crossing](figures/nonlinear-recruitment-crossing.svg)

This crossing is not the earlier artificial row-closed loading threshold. Here m is nonzero, all three coefficients co-vary and the original nonlinear gain is self-consistent in the isolated Stage VII model. The signs of the actual full-interface launch powers on either side of the crossing were verified using the inherited port blocks. The original 33-coordinate RHS was checked against $-i\omega\psi$ on the three branch states around the crossing. The negative reduced growth-rate square is a property of the inherited restricted linearization, not full spectral or nonlinear stability. The same-state interface evaluation uses the geometric embedding in H36, not a fully coupled Stage VII/IX stationary solution. No intercell nonlinear energy has been derived. This is a new exploratory connection between internal self-consistency and the external source anisotropy, not a new physical constant.

## 8. What this says about the proposed radial electric vortex

The previous band-edge calculation established a coherent contrast source with zero monopole, $F_z(k)=4ik\cdot z+O(k^2)$, and a dipole-like forced response near the scalar band edge. The new shell expansion instead describes transient free evolution; it must not be identified with the static band-edge response or physical electric field. The difference between them is important: internal circulation may recruit other fields without a net signed electric source, and geometric spreading of norm need not equal Coulomb's law. The separate excess-register model in [matter, vortex and charge](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md) has a conserved charge under its own symmetry premises; H36's optical chamber difference is not generally conserved. A nonzero conserved physical monopole, source normalization and self-consistent exterior solution still need to be found.

There is also a distinction between four-port response, 12 directed second-neighbour paths and the 64-address recursive read: the former are spatial graph operators, the latter is an address algebra. Proof 26 provides the closure and boundary accounting language, not a proof of their identification. The common/contrast path Gram is an additional candidate mathematical object for connecting these sectors. Its coefficients are derived from integer paths; the 49/27 transit gain and the 33 amplitude ratio are not identified with the coupling polynomial or fine-structure constant.

## 9. Next research arising from these equations

Derive a recurrence or generating function for the integer path Gram beyond five shells, and study its asymptotic common/contrast ratio. Extend the full rank-two route algebra to arbitrary path products rather than projecting to a scalar. Continue the entire self-consistent nonlinear state on an increasing lattice domain, using an explicit conservative intercell action and frequency-dependent boundary elimination; compute residuals and stability without introducing an external source. Investigate whether a conserved signed charge can coexist with the compact cycle states and extended recruitment. Compare the joint intensity/current orientation read with the native six-edge polar/axial Maxwell comparator. These are research questions, not preselected outcomes.

## 10. Reproduction

The two tasks share `collective_algebra.py`, `test_collective_algebra.py`, `generate_findings.py` and the unchanged earlier atlas implementation. The Stage VII nonlinear helper is copied from the earlier exploratory library; it is separately transcribed from the inherited core model. Four result CSVs contain every shell coefficient, integer path Gram and the branch scan. Execute the commands in [README](README.md). No upstream numbered proofs are modified or rerun.
