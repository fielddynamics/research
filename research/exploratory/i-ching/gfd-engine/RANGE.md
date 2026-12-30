# Does a closed field attract?

**The original signed launch produces a scalar amplitude at 24 sites five bonds away, without an imposed line change. Those amplitudes cancel in the spatial mean.** The local response sensed by a probe has a different symmetry. It is positive, depends on the probe, and cannot sustain a nonzero inverse-distance tail at finite power. We found no universal gravitational acceleration or absolute value of $G$ in this experiment.

Open **GFD-Range.html**. At 147 cells and time 2, press **Show scalar** to see the two phases at squared radius 35. Use **Rotate** to reveal sites that overlap in projection. In the moving-probe panel compare matched tiles and then probe phases. The two experiments have separate controls. **Hadamard-Field-Lab.html → Experiments → Spatial response** has eight calculations with data export.

## What the simulation contains

Each cell uses two chambers of 16 subchannels × 4 faces and four Field Origin amplitudes. Extend the same resolved interfaces to open diamond graphs, including edges that complete loops. At depth seven there are 363 cells, 588 bonds and 47,916 complex amplitudes. The ordinary scene editor retains its 17-cell limit. The separate spatial solver shares the engine's matrix builder, nonlinear contact force and time integrator. Its depth-two matrix and contact list agree exactly with the scene editor.

The source is the original 24 signed Yang Hui addresses of the six-line register on central B, with amplitude $\chi/2$ and power 6. The default uses contact strength 1 and unit port coupling. There is no depth penalty, external potential, imposed drive or gravitational force. The intercell geometry, assignment of the contact law to pairs and interpretation of the six lines follow the [existing model](MODEL.md). These are mathematical model choices. The experiment cannot establish the historical purpose of the I Ching.

| Observable | Measurement | Result |
|---|---|---|
| Scalar origin | Complex field amplitude at one site | First appears five bonds away |
| Local phase rate | Shift of a fresh, infinitesimal probe | Phase and distance dependent |
| Excess acceleration | Second derivative of a moving packet's centroid relative to its own vacuum run | Either sign for matched initial motion |
| Collective volume | Squared determinant of a map measured with 21 launches | Scales as the 21st power of weak interface intensity |

## What the 24 sites mean

The [line-change calculation](CHANGE_TEST.md) starts with 24 active masks and finds only six distinct shifted states for this input. All six have equal globally summed overlap power. The first spatial orbit on which a scalar is allowed has four distinct integer coordinates, given by the permutations of $c=(-2,0,1,2)$. The 24 sites are distinct from the 24 masks. Both counts follow from the action of the same permutation group.

At $x=(-5,-3,-1)$ the native linear scalar starts at order 16 in time. With the nonlinear contact enabled, the scalar magnitude at time 2 is $5.33052450\times10^{-9}$ for 147 cells, $5.33052546\times10^{-9}$ for 239 and $5.33052547\times10^{-9}$ for 363. The earlier 17-cell experiment could not reveal this orbit. The new effect is small and spatially alternating.

### The first surviving spatial moment has degree six

Write $a$ for the scalar at the representative site. A relabeling $p$ carries it to $\operatorname{sgn}(p)a$ at $\sum_i c_i S_{p(i)}$. For wave vector $k$ put $d_j=k\cdot S_j$. Summing those 24 complex amplitudes in Fourier space gives an exact determinant,

$$
F(k)=a\det[\exp(-i c_i d_j)]_{i,j=0}^3 .
$$

In its series expansion the four powers must be distinct or the determinant vanishes. The smallest possible sum is $0+1+2+3=6$. Writing $\Delta(d)=\prod_{i<j}(d_j-d_i)$ and using $\Delta(c)=48$ gives

$$
F(k)=-4a\,\Delta(d)+O(|k|^7).
$$

Thus the monopole, dipole and all moments through degree five vanish. The first term is harmonic because the Laplacian would give a degree-four alternating polynomial, and none exists. The same lower bound on degree applies to every complete alternating orbit. **scalar_moments.py** verifies all moments through degree six in integers, checks the degree-six polynomial on a full interpolation grid and compares all 24 phases with three live engine runs.

Even if one were to use just this orbit as a source for a conventional three-dimensional Poisson problem, its leading exterior multipole would decay as $1/r^7$. This is a conditional comparison. The simulation never solves a Poisson equation. Squaring the amplitudes gives a positive sum $24|a|^2$ and loses the alternating signs. A physical theory using that sum must still supply a mechanism that couples it to a propagating field.

## The contact response has a finite spatial budget

The [local measurement](POTENTIAL.md) uses a normalized restriction of the lowest periodic mode on each sublattice. The instantaneous contact phase rate starts at order two in time on the first shell and order five on the second. On the latter the limiting ratio of the rates for phases 90° and 0° is 3/2. The [lattice calculation](LATTICE_SCALE.md) proves a general square-sum bound. For the signed launch a much smaller explicit bound follows from the same structural count.

A contact pair has ordered labels $(c,u)$ with $c\ne u$ and two complementary faces. The tetrahedral permutations act transitively on the 12 possible ordered labels. Each orbit of pairs in the spatial graph therefore contains at least 12 members of equal radius. Since the contacts are disjoint and each contributes $2r_p^2$ to power, $24r_p^2\le6$ and $r_p\le1/2$ for all time. The largest eigenvalue of the real contact derivative is then at most $6r_p$ at $g=1$.

For a unit probe on site $x$, let $w_p$ be the fraction of its norm squared on pair $p$. The local phase rate satisfies $0\le U_x\le6\sum_{p\in x}w_p r_p$. Cauchy–Schwarz gives

$$
\sum_x U_x^2\le108\max_x\sum_{p\in x}w_p^2.
$$

This is at most 108 for any such probes and approximately **0.87537** for the normalized lowest-mode template used here. Averaging in time or probe phase preserves the bound. In three dimensions an isotropic $A/r$ tail with any fixed nonzero $A$ has a divergent square sum. The viewer illustrates its cost with $A=0.2$ on nested graphs. The size-independent bound is the reason to exclude this particular potential, independently of the short observation time. A $1/r^2$ acceleration by itself would have a finite far-field square sum. This argument alone does not exclude it.

## Moving probes and the boundary check

In the [moving packet experiment](PACKET.md) positive means outward. At time 1 the inward lowest-mode probe lies farther out than in vacuum, even though the instantaneous excess acceleration at that moment points inward. The two statements concern displacement and acceleration respectively.

| Cells | Excess displacement at 1 | Excess acceleration at 0.5 | Excess acceleration at 1 |
|---:|---:|---:|---:|
| 17 | 0.001321703 | +0.01195564 | −0.00517842 |
| 41 | 0.001323670 | +0.01199549 | −0.00480344 |
| 83 | 0.001323657 | +0.01199558 | −0.00479897 |
| 147 | 0.001323657 | +0.01199558 | −0.00479897 |
| 239 | 0.001323657 | +0.01199558 | −0.00479897 |

For the sharper [matched-probe test](EQUIVALENCE.md), switch between two different occupied tile pairs while holding launch position, velocity, phase, contact power and linear energy fixed. At time 0.5 on 83 cells the two excess accelerations are **+0.01509751** and **−0.00016764**. The sign difference persists on smaller graphs. The Python tangent solver and JavaScript opposite-probe calculation provide independent checks. The test concerns extended packets that can reshape. It leaves open whether broad packets in a shared low-energy band approach a common law.

## What the coupling polynomial can tell us

The [collective transmission test](COLLECTIVE_READ.md) certifies full rank on a proposed 21-dimensional contrast space. At weak interface amplitude $\kappa$, the single signed launch transmits power proportional to $\kappa^2$. The squared determinant of the 21-output map scales as $(\kappa^2)^{21}$. The exponent belongs to that joint measurement. There is no derivation here of its selection by the engine, of $\kappa^2=\alpha$, of the normalization $17/13$, or of a dimensional Newton constant.

## The decisive next test

**Does a conserved source excite a gapless collective mode with the same coupling to different broad probes?** The [existing band calculation](GRAVITY_POLE.md) identifies a conditional pole near an imposed frequency. A physical static response would need the corresponding low-frequency susceptibility in an independently justified frame, a nonzero source overlap and a mechanism for reading the result. Test the response to a slowly varied localized energy distribution and measure the small-wave-number dependence. A candidate three-dimensional potential needs a nonzero, direction-independent limit of $|k|^2\widehat U(k)$ as $k\to0$ after the appropriate static and volume limits. Check the coupling to different wide packets at equal group velocity and compare with their own vacuum dispersion. A fitted inverse Laplacian would assume the main result.

## Reproduction

Use **node range_test.js** for the graph, rate and matched-probe tests, **node range_test.js --depth** for the moving-probe boundary sweep and **node packet_test.js** for the derivative checks. Run the six chapter scripts and **python -B scalar_moments.py** with single-threaded BLAS. The release includes numerical logs, eight CSVs, a standalone viewer, the integrated lab and all source files.
