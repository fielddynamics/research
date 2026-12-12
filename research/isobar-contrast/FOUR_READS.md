# Four incoming cells and one receiving field

[Python](verify_four_reads.py) · [Results](four-reads.json) · [Diagram](four-reads.pdf) · [Oxygen configuration](OXYGEN_CONFIGURATION.md)

**Question.** Can four incoming cells retain local information while the receiver makes a single collective read? Does the energy depend on which one arrived last?

## 1. What survives in the field equations?

The [Stage X capture specification](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/BOUND_FIELD_CAPTURE.md) calls for retaining the two chambers and directional Field Origin of each cell. It distinguishes a complete captured field from the propagation of a disturbance. The [matter inventory note](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md) also distinguishes a retained-object count from optical occupation. Assigning one cell to a helium-4 nucleus is an exploratory identification.

Use five copies of the [Stage IX cell](../hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py), keeping all 180 complex coordinates. Join one neighbor to each of the four ports on a single chamber of an initially empty receiver using the existing [Flower matrices](../hadamard-null-cone-vortex-flywheel/closure-audit/flower-pair/solve_flower_pair.py). This finite star is a new test geometry. Other boundary ports are free. Each neighbor has its own coordinates. Its local occupation can change because its projector does not commute with the coupled Hamiltonian. Total occupation is conserved between pulses.

Inject one scalar Origin amplitude $a_i$ per neighbor. For the transfer matrix $R(t)$ from those four input coordinates to the receiving Origin, the first two derivatives vanish. With $W$ the order-four sign matrix whose first row is all ones and remaining rows are the tetrahedral signs,

$$
W^\top W=4I,\qquad R(t)=-\frac{i t^3}{9}W+O(t^4).
$$

The path through the two matched central tiles gives $(H^3)_{\rm out,in}=-(2/3)W$ for both port matrices. The verifier checks the first four moments using integer arithmetic. The leading read has rank four. The scalar measures the sum. The directional components have combined squared weight proportional to

$$4\sum_i |a_i|^2-\left|\sum_i a_i\right|^2=\sum_{i<j}|a_i-a_j|^2.$$

Four equal inputs cancel all directional signals. A phase or amplitude mismatch can appear in those channels even with identical total input power. This result recovers four specified complex inputs from a phase-resolved response, not 144 microscopic coordinates or four permanent identities.

## 2. Does order matter?

Apply one equal external pulse at each neighbor's scalar Origin. The pulses are separated by a common delay, with a final free evolution of one model time unit. For each delay and both kernels, all 24 permutations agree on total energy and central occupation to within $10^{-12}$ in the symmetric network. Changing the delay changes the result.

For an explicit symmetry-breaking control, halve one intercell coupling in both directions. At unit delay the measured receiver fractions for the full kernel are as follows.

| When the weaker link receives its pulse | Receiver share |
|---|---:|
| First | 2.427% |
| Second | 2.479% |
| Third | 2.913% |
| Fourth | 3.273% |

The 24 orders reduce to four classes of six. First and last give equal total energy within numerical precision, yet different spatial distributions. The middle cases have different total energy from the endpoints because the source does different work. The halved link and delay are illustrative choices. This is transient transport in model units. There is no retention mechanism, whole-cell injection or MeV calibration here.

## 3. A separate nuclear calculation

![Four overlapping helium clusters](four-reads.png)

Use the [earlier oxygen model](OXYGEN_CONFIGURATION.md) with four displaced, equal-width Gaussian orbitals and four spin-isospin species. For each subset of centers, define $X_{ij}=|R_i-R_j|^2/(4b^2)$ and $S_{ij}=\exp(-X_{ij})$. A local question has a precise answer. How much squared norm of orbital $i$ remains after projecting out the span of the other three? The Schur complement gives

$$c_i=\frac{\det S}{\det S_{-i}}=\frac{1}{(S^{-1})_{ii}}.$$

For a regular tetrahedron at center radius $R$, let $q=\exp[-2R^2/(3b^2)]$. Then $c_i=(1-q)(1+3q)/(1+2q)$. Each $c_i$ approaches one at wide separation and zero under compression. The normalized antisymmetrized shell can still exist in the compact limit. The localized orbitals become redundant. These fractions depend on the chosen localized basis and are not observable survival probabilities.

For a uniform dilation let $\lambda$ multiply all squared distances. The exchange contribution to kinetic energy relative to distinguishable Gaussian clusters is

$$\Delta K=4K_N\,\partial_{\ln\lambda}\ln\det S
=-4K_N\,\mathrm{tr}[S^{-1}(X\circ S)],\qquad K_N=\hbar^2/(2m_N b^2).$$

Here the derivative is evaluated at $\lambda=1$ and $\circ$ means elementwise multiplication. It follows from the kinetic matrix $K_N(3/2-X_{ij})S_{ij}$ and the four internal species. The same-width center-of-mass term cancels in this exchange difference. Consequently the increment when adding $i$ last is $4K_N\partial_{\ln\lambda}\ln c_i$. The verifier independently checks these derivatives by finite differences. Multiplying the successive determinant ratios along any ordering telescopes to the same determinant. The energy increments therefore sum to the same total.

### Equal count and equal RMS distance, different arrangements

Use $b=1.393$ fm from the earlier helium-width estimate, $\hbar^2/(2m_N)=20.735$ MeV fm² and a trial RMS distance of the four centers of 2 fm. Start from the tetrahedral signs. Either shorten the third axis by a factor 0.7 or move the first point out by a factor 1.5. Recenter and rescale each configuration to the same RMS distance. This does not fix the nuclear charge radius.

| Trial configuration | Independent fractions | Kinetic exchange (MeV) |
|---|---|---:|
| Regular | 0.8725 for each | 34.345 |
| Flattened | 0.8548 for each | 36.738 |
| One apex displaced | 0.9395 at apex, 0.8131 at each base site | 37.602 |

In the displaced case, adding the apex last contributes 8.098 MeV to this term. Adding a base site last contributes 18.150 MeV. The same final configuration has the same 37.602 MeV total across all 24 orders. These are subset comparisons at fixed final coordinates. They omit nuclear interactions, Coulomb contributions, shape relaxation and projection onto angular momentum. The 3.257 MeV difference from the regular shape is a **kinetic component**, not a prediction of an oxygen level or its binding.

The [AME2020](https://doi.org/10.1088/1674-1137/abddaf) binding difference $B(^{16}\mathrm O)-4B(^{4}\mathrm{He})=14.436666$ MeV is a separate constraint. A model that only adds four independent helium bindings misses it. Alpha correlations and closed-shell structure can coexist. Neither establishes four conserved helium labels inside oxygen. See also [Epelbaum et al.](https://doi.org/10.1103/PhysRevLett.112.102501).

Run `python verify_four_reads.py --plot` in this directory with NumPy, SciPy, SymPy and Matplotlib. The joint research question is whether a specified coupling from the nuclear state to the four ports predicts a shape-dependent energy without fitting oxygen. The two calculations here do not assume that coupling.
