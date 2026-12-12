# Four rotating cells and six direct interactions

[Python](verify_tetrahedral_drive.py) · [Results](tetrahedral-drive.json) · [Figure PDF](tetrahedral-drive.pdf) · [Earlier central response](VORTEX_IMPEDANCE.md)

**Finding.** In the direct coupling model below, four identical rotations can maximize work on all six links while their directional signals cancel at the center. The geometry makes that cancellation exact. The binding magnitudes and the two-alpha breakup remain unexplained.

![Two pairs moved out of phase and extra binding for three systems](tetrahedral-drive.png)

## The small differences are two different tests

Let $Q_n$ measure extra binding relative to $n$ helium-4 atoms. The [AME2020](https://doi.org/10.1088/1674-1137/abddaf) neutral-atom excesses used here are in the verifier. The reference $B_\alpha=28.295662378$ MeV is the helium binding used in the earlier studies.

For the proposed single-input contribution use the exact bound-law difference $\epsilon=(\sqrt5-2)/2$, giving $w=\epsilon B_\alpha=3.339849895$ MeV. The bound law fixes the number at unit drive. Converting it to an additive energy per input is a hypothesis.

| System | Measured $Q_n$ | $nw$ | $Q_n-nw$ |
|---|---:|---:|---:|
| Be-8 | −0.091840 | 6.679700 | −6.771540 |
| C-12 | 7.274748 | 10.019550 | −2.744802 |
| O-16 | 14.436666 | 13.359400 | +1.077266 |

All entries are in MeV. The proposed correction is close for oxygen alone. A second comparison removes the assumed impedance correction entirely. The observed tetrahedron falls short of twice the triangle by

$$2Q_3-Q_4=0.11282957\ \mathrm{MeV},$$

or 0.77549% of $2Q_3$. The atomic mass combination is $M(^{16}\mathrm O)+2M(^{4}\mathrm{He})-2M(^{12}\mathrm C)$ in energy units. Both nucleon and electron counts balance. This comparison uses measured carbon as input. A mass difference alone does not select a geometry.

## Face-counting constraint

Consider a compact configuration with an assumed per-input work $w$ and arbitrary pair work $f_{ij}$ that may depend on phases and orientations. Suppose the same terms and local constraints apply to every subset, so a configuration restricted to a face or edge is an admissible trial there. Write $Q_n^{\max}$ for the largest model release. The four faces of a tetrahedron contain each vertex three times and each edge twice. Evaluating all four faces at the quartet optimum gives

$$4Q_3^{\max}\ge 12w+2\sum_{i<j} f_{ij}=2Q_4^{\max}+4w.$$

The analogous three edges of a triangle give $3Q_2^{\max}\ge Q_3^{\max}+3w$. Therefore a model identifying these maxima with the measured releases would need

$$w\le(2Q_3-Q_4)/2=0.056414785\ \mathrm{MeV},\qquad
w\le Q_2-Q_3/3=-2.51675613\ \mathrm{MeV}.$$

The second numerical comparison treats the Be-8 resonance as the compact pair benchmark. More conservatively, a genuinely unbound pair has no positive release, so $Q_2^{\max}\le0$ already rules out a positive carbon release for any $w\ge0$ in this class. With $w=0$ the carbon increment exceeds three times the Be-8 resonance benchmark by **7.55026839 MeV**.

Thus six independently transferable bonds cannot repair an additive golden-ratio work term. Collective loading that changes an edge when a third input is present would violate the subset assumption. Conventional nuclear kinetic, exchange and continuum effects also go beyond this reduced work model. This argument does not exclude microscopic pair potentials in quantum mechanics.

## Direct calculation with the repository matrices

Use the [Stage IX](../hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py) 36-coordinate isolated cell and the two [Flower port matrices](../hadamard-null-cone-vortex-flywheel/closure-audit/flower-pair/solve_flower_pair.py). The lowest polar triplet has dimensionless eigenvalue $\lambda_p=-5.2518443493$. With $P$ its orthogonal projector and $V$ the injection of the three polar Origin coordinates, use the normalized embedding $Y=PV/\sqrt{(V^TPV)_{11}}$. The verifier checks $Y^\dagger Y=I$ and odd inversion parity.

Each cell carries a unit circular state $Yh_i z_i$ with $|z_i|=1$ and $h_i=(u_i+i\sigma_i v_i)/\sqrt2$ as in the [previous calculation](VORTEX_IMPEDANCE.md). Each spin axis follows its tetrahedral direction $n_i$. The tangent frame is $u_i=(s_{ix},-s_{iy},0)/\sqrt2$ for $s_i=\sqrt3\,n_i$, and $v_i=n_i\times u_i$.

**New assumptions.** Connect every pair directly. At cell $i$ the link to $j$ uses port $j$. At the other cell it uses port $i$. Match the three outer labels by transposing $i,j$ and holding the two unused labels fixed. Test both A-to-A matching and A-to-B matching. These are candidate connections between records. The repository's star does not imply that six such interfaces can be physically packed. Freeze the isolated polar profiles and vary phases and handedness. The full matrix is evaluated on those trial states, without optimizing over other internal modes.

For the block insertion $F$ of the four local profiles and off-diagonal link matrix $K$, the energy operator is $I\otimes H-K$. The release on the frozen profiles is

$$Q_{\rm link}=z^\dagger Bz,\qquad B=\frac{B_\alpha}{|\lambda_p|} F^\dagger K F.$$

The scale assigns an entire helium binding to one isolated polar mode. This is a trial convention. The table below tests the links separately. Adding them to $nw$ would require a common derivation of the energy reference and an accounting of which terms are already included.

| Port matrix and pairing | Be-8 | C-12 | O-16 |
|---|---:|---:|---:|
| Full, A to A | 1.11263 | 3.33789 | 6.67579 |
| Full, A to B | 1.11263 | 3.08325 | 5.98115 |
| Filtered, A to A | 0.84298 | 2.52894 | 5.05788 |
| Filtered, A to B | 0.84298 | 2.37643 | 4.60613 |

Values are the largest compact releases in MeV over the tested handedness choices and continuous phases. All four give positive pair binding, contrary to breakup. The full A-to-A branch gives exactly twice the triangle release for the tetrahedron, with only 46% of the measured oxygen increment.

## Why the phase matters

For equal handedness in the chosen frames each directed bond has the same real projected weight $J$. To see this, the three diagonal half-turns in the tetrahedral group take the tangent frames into each other. A cyclic coordinate permutation acts by the same tangent phase at all four sites, which cancels between the ends of a bond. These rotations act transitively on directed edges and include an edge reversal. Reciprocity then forces $J$ real. Switching to the opposite chamber negates $J$ by odd parity.

Direct expansion gives $h_i^\dagger h_j=-1/3$ for distinct sites with the same handedness. With $S=|\sum_i z_i|^2$,

$$Q_{\rm link}=J(S-4),\qquad
\left\|\sum_i z_i h_i\right\|^2=(16-S)/3.$$

Consequently the directional **fraction** for the earlier squared-drive convention is $\epsilon(16-S)/12$. Aligned phases give $S=16$. They maximize direct work for $J>0$ and make the central directional amplitude exactly zero. Two opposite pairs give $S=0$ and maximize the directional response. With a phase offset $\theta$ between pairs, $S=16\cos^2(\theta/2)$. The two readouts cannot be maximized independently. Only the directional amplitude is constrained here. A scalar response and a dynamically settled joint energy remain open.

## Numerical verification

Run **python verify_tetrahedral_drive.py --plot** in this directory with NumPy, SciPy, SymPy and Matplotlib. The script constructs all 112 combinations of input counts, handedness and interface choices and compares 672 phase configurations with the full quadratic form. The largest discrepancy was below $2\times10^{-13}$ MeV.

For each phase trial $z$, let $d_i=\operatorname{Re}[\bar z_i(Bz)_i]$ and choose $t$ large enough that $\operatorname{diag}(d)+tI-B$ is positive semidefinite. Every unit-modulus phase vector has work bounded by $\sum_i d_i+nt$. Combine this with the spectral and entrywise bounds. For each input count and interface the best feasible work and the largest bound across handedness patterns agree within $10^{-9}$ MeV in double precision. This provides a numerical optimality check for the projection.

**Next test.** Let the local profile change under simultaneous drive from two neighbors. Compare the same edge with the third source on and off while retaining the same normalization. The first measurable target for the extension is a bound triangle with an unbound pair. A quartet fit alone cannot test that mechanism.
