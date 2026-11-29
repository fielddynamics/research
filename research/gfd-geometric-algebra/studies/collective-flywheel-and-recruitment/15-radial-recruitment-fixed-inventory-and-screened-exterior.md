# 15 — Radial recruitment: fixed inventory, screened exterior and coherent source

*Task B · continuation of [Chapter 13](13-radial-recruitment-self-consistent-lattice.md).* Same candidate conservative Stage VII network, same apex-indexed ports and inherited interfaces. The intercell action is a research premise. All quantities are dimensionless. The following algebra concerns coherent amplitudes and norm; neither is identified with electric charge.

## 1. Fixed root gain is not fixed inventory

At isolated gain g let u be the normalized root eigenvector, ω₀(g) its frequency and $R_0=(\omega_0I-H_0)^{-1}$. With outgoing interface sources $a_i=-P_{i+4}WP_i^Tu$, define

$$\kappa(g)=\sum_i a_i^\dagger R_0 a_i,\qquad \ell(g)=\sum_i\|R_0a_i\|^2.$$

At fixed root gain the previous second-order calculation gives $\omega=\omega_0+\eta^2\kappa+O(\eta^4)$ and exterior fraction $\eta^2\ell+O(\eta^4)$. Use the normalized network eigenvector and differentiate its eigenfrequency with respect to root gain, holding other gains fixed. Hellmann–Feynman gives twice the normalized root expectation. Exterior gains are O(η²), exterior norm is O(η²), and their eigenvalue effect is O(η⁴); on a smooth continued branch the same leading derivative holds. Thus $h_{root}=h+\eta^2\kappa'/2+O(\eta^4)$. Fixing χ at the root gives

$$N(g,\eta)=N_0(g)-\eta^2\frac{N_0\kappa'}{2h}+O(\eta^4).$$

At fixed total norm $N_0(g_0)$, provided $N'_0(g_0)\ne0$, implicit differentiation gives

$$g(\eta)=g_0+\frac{N_0\kappa'}{2hN'_0}\eta^2+O(\eta^4),$$
$$\omega(\eta)=\omega_0+\left(\kappa+\frac{N_0\kappa'}{N'_0}\right)\eta^2+O(\eta^4).$$

The derivative is independently evaluated using the normalized eigenvector derivative $y'=\sum_{j\ne0} y_j(y_j^\dagger\widehat C y)/(\omega_0-\omega_j)$ and $R'_0=-\omega'_0R_0^2$:

$$\kappa'=2\operatorname{Re}\sum_i (a'_i)^\dagger R_0a_i-2h\ell.$$

| Coefficient at g₀=1.346462889394 | Filtered | Full |
|---|---:|---:|
| κ (fixed-gain shift) | 0.001408501 | 0.089124360 |
| κ′ | 0.000267012 | -0.198373834 |
| N shift at fixed g | -0.000608231 | 0.451879547 |
| g shift at fixed N | 0.000358942 | -0.266672807 |
| ω shift at fixed N | 0.001619793 | -0.067853100 |

Both interface models raise the frequency at fixed gain. The full interface *lowers* the frequency at fixed inventory, already at leading order. This is not an inference from the full-coupling endpoint. Separate η=0.01 fixed-norm solves confirm the derived coefficients. Close to the isolated fold the formula becomes singular because N′ vanishes; a uniform fold continuation is needed there.

### Full coupling at equal total norm [numerical]

At η=1 solve each branch on a 41-cell patch with the same target N=1.340901454 (rounded isolated norm at the earlier anisotropy crossing). The existing solver tracks a C3 character. An initial large jump in gain lost the branch overlap; continuation in steps no larger than 0.015 resolved it. The two states are checked by recalculating every gain and the full unprojected eigen-equation.

| Quantity | Filtered | Full |
|---|---:|---:|
| Root gain | 1.3468136150 | 1.2064558864 |
| Frequency | 1.2699127640 | 1.2602888615 |
| Exterior fraction | 0.0031577007 | 0.1540273341 |
| Relative finite residual | 1.15e-15 | 1.65e-13 |
| Padded exterior residual | 1.01e-5 | 8.74e-5 |

The full interface recruits about 15.4% of norm; the filtered interface about 0.316%. Both remain above the unloaded spectral edge. These are finite, equal-norm mathematical states, not equal physical mass or charge. The larger padded residual for full overlap is retained; equal-norm results were not enlarged to 147 cells.

## 2. A twelve-direction screened spatial operator

The exact bulk unloaded Origin equation is $dO_v-b\sum_{w\sim v}O_w=f_v$. Let $T$ be the four-link adjacency block mapping the B sublattice to A; eliminating B (d≠0) gives

$$(d^2I-b^2TT^\dagger)O_A=df_A+bTf_B.$$

Two steps either return along one of four links or reach one of twelve distinct second neighbours $s_i-s_j$. Consequently $TT^\dagger=4I+\mathcal A_{12}$ and

$$\boxed{[(d^2-16b^2)I+b^2(12I-\mathcal A_{12})]O_A=df_A+bTf_B.}$$

This is an exact screened discrete Laplacian on the same-sublattice FCC graph, off internal poles. It is not an assumed electrostatic law. Its symbol is $d^2-4b^2-b^2\sum_{i\ne j}e^{ik\cdot(s_i-s_j)}=d^2-16b^2\tau(k)$. The independent complete H66 Schur determinant agrees. Since the second-neighbour moment tensor is 32I, the low-momentum expansion is $m_s^2+16b^2|k|^2+O(|k|^4)$, where $m_s^2=d^2-16b^2$. Thus the formal continuum screening length is $4|b|/\sqrt{m_s^2}$ in the units of the tetrahedral coordinates. For the saved 147-cell fixed-root-gain branches it is 0.11446 (filtered) and 0.19799 (full); both are shorter than a bond length, so a quantitative continuum Yukawa profile is not justified. A massless scalar limit would require a spectral condition $d^2=16b^2$ with nonzero b; the chosen branch has a nonzero gap. This is not a physical photon mass.

## 3. Exact source extraction, not a prescribed charge

Use the converged 147-cell nonlinear state p from Chapter 13, zero extend by one complete shell. Form the unloaded operator $K=\omega I-H_{background}$. The equation is $Kp=S$, with $S_v=g_vVp_v$ plus the actual finite-state residual; the residual is explicitly included so the identity is exact for the padded state. Write O for scalar Origin coordinates and I for the others. Block elimination gives the effective scalar source

$$f=S_O-K_{OI}K_{II}^{-1}S_I.$$

The code compares the independently reduced source to the bulk scalar equation on all non-boundary cells. Boundary diagonals on the padded open patch differ from bulk; the bulk equation is not imposed there. The full padded residuals remain 2.69e-8 and 1.98e-7 relative to norm. The scalar reduction residual is below 6e-17 absolute.

The state is a nontrivial character of the 120-degree tetrahedral rotation about (1,1,1). The source transforms by that same character because the scalar reduction commutes with rotation. Hence the sum of its entries vanishes exactly in the symmetry sector. The extracted source has a nonzero complex dipole $p_s=\sum_v r_v f_v$. Its Fourier expansion is

$$\tilde f(k)=-i k\cdot p_s+O(|k|^2).$$

The rotation implies $p_s\cdot(1,1,1)=0$ and $p_s\cdot p_s=0$ (no conjugation), i.e. a circular complex dipole. Both identities and the Fourier derivative were independently checked. Its absolute phase is arbitrary. Dipole norms are 0.02208929 and 0.02446541. Monopole residuals are 2.37e-17 and 3.50e-17. These are coherent source moments, not the unsigned norm or a conserved signed electrical source. They do not establish that every GFD vortex has zero charge.

![Measured tail and scalar source](figures/exterior-screening-and-source.svg)

## 4. A rigorous frozen-exterior estimate for a converged state

Freeze the converged local gains on the exterior of the root. The compressed exterior operator D has upper bound $\Lambda+\max_{v\ne0}|g_v|\|V\|$, with Λ the exact unloaded upper edge from Chapter 13. Therefore $\Delta=\omega-\Lambda-\max_{v\ne0}|g_v|\|V\|>0$ implies $\|(\omega-D)^{-1}\|\le1/\Delta$.

Let W denote the port overlap matrix and β=η||W||. The native active port coordinates are disjoint and each is connected to just one other port. The intercell part is a direct sum of edge blocks, even when compressed to the exterior. Conjugate by the diagonal weight $e^{\alpha(d_v-1)}$ on exterior cells, where d_v is graph distance. Onsite terms commute, and each edge block changes by at most $\beta(e^\alpha-1)$ in norm. This bound is independent of patch size. Taking $\alpha=\log(1+\Delta/(2\beta))$ makes the perturbation at most Δ/2. The inverse of the conjugated operator has norm at most 2/Δ by the Neumann argument. If $s=Cp_0$ is the root-to-exterior source, supported at distance one, we obtain

$$\|p_{d\ge L}\|\le\frac{2\|s\|}{\Delta}e^{-\alpha(L-1)}.$$

The actual frozen exterior weighted matrix norm was independently checked with sparse singular values. For the 147-cell solutions, Δ=0.1336212 and 0.1035724, α=0.0884751 and 0.0644594. These bounds are deliberately conservative and much looser than the observed tail. The same argument on an infinite graph applies to a square-summable stationary state satisfying the uniform gap condition (use truncated weights); it does not prove that such a nonlinear state exists. For two separated sources in a common frozen exterior the weighted inverse also bounds their off-diagonal Schur interaction exponentially in separation, with prefactor at most $2\|C_A\|\|C_B\|/\Delta$ and distance between source supports. No nonlinear two-centre solution has been constructed here.

## 5. Full finite-lattice stability extension [numerical]

The entire real Jacobian of each saved 41-cell fixed-root-gain branch was formed and diagonalized without imposing C3 symmetry on perturbations: 2706 eigenvalues per interface. Largest real parts 6.53e-8 and 1.95e-8; zero eigenvalues with real part exceeding 1e-6. These are numerical observations at the stated tolerance, not a certification of stability or the spectrum of the 147-cell solution. Eigenvalue files are retained. No conclusion on nonlinear orbital stability follows, particularly given the isolated-cell energy saddle in Chapter 14.

## 6. GFD intersection and research direction

The same cross-chamber susceptibility controlling the isolated fold determines how exterior recruitment changes the stationary frequency when inventory is fixed. The second-neighbour twelve-direction graph arises from exact scalar elimination rather than a six- or twelve-port assumption. A gapped coherent response and a hypothetical conserved long-range charge are distinct. The next algebraic problem is to continue the coupled branch through its norm fold and toward the band edge, and to derive a conserved signed source from an inherited charge model, rather than fit one to the dipolar field. The boundary response can register norm through the frozen resolvent derivative as in Chapter 13, but the derivative along a self-consistent nonlinear branch also includes gain derivatives.

## Reproduction

`next_algebra.py`, `test_next_algebra.py`, `generate_next.py`; [results](results/next-algebra-summary.json), [audit](NEXT_VERIFICATION.md). The two inherited chapters and their original data are unchanged.
