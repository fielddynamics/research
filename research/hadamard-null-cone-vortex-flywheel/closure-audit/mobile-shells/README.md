# Can an outward response select hydrogen shells?

**Lab question.** Let a compensating excitation move through the four-neighbour diamond geometry. Can it form a 1s ground state, a 2s node and a 2p triplet without supplying those wavefunctions? Can the previous three-active, one-silent winding select which polar combination responds?

**Result.** The graph with an assumed positive source, one negative excitation, quadratic field energy and a kinetic operator reproduces hydrogen-like spatial modes. A radial drive alone has exactly zero 1s to 2p matrix element. Under a proposed coupling to the four neighbours, the intensities of the three active legs select a real p mode along the silent axis. Their relative phases select a circular p combination about that axis. The matrix element shrinks as the physical extent of the source shrinks.

[Illustrated summary](shells.pdf) · [Measurements](measurements.csv) · [Radial profiles](profiles.csv) · [Independent checks](checks.txt)

![Computed graph amplitudes, circular phase, radial probabilities and spacing test](shells.png)

## 1. From reversal to a mobile counterpart

[Compression reversal](../compression-reversal/) certified that a chosen pulse can leave the local radial response positive while conserving zero total dressed charge. That calculation placed its compensating charge on an imposed outer layer. The reduced chamber equations have no spatial electron coordinate and cannot determine a radial node. Here we test a **separate conditional model** of the exterior after release. We represent the positive core and its mobile counterpart by opposite unit sources. The earlier chamber imbalance does not establish that normalization, or that the outward register is a proton. We use a static core instead of the time-dependent reversal trajectory.

The earlier [hydrogen recruitment study](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-hydrogen-recruitment/README.md) supplied a one-band kinetic law and solved the ground state with Coulomb input or Coulomb boundary data. We retain its diamond geometry and kinetic convention. This study grounds both solves at the outside of the ball, calculates the interaction through the same graph, solves excited states, tests charge accounting, and evaluates a directional drive. It does not evolve 36 internal amplitudes at every site. See also [gauge and Gauss normalization](../../../electron-configurations/resonant-face-pairs/GAUGE_GAUSS_MATCHING.md) and [electric binding and winding](../../../electron-configurations/resonant-face-pairs/ELECTRIC_WINDING.md).

### Which field acts on one mobile excitation?

In reduced atomic units, take a diamond ball of radius $R$, coordinate step $h$, adjacency $A$ and $M=4I-A$. Each bond is $h$ times one of the four tetrahedral sign vectors on one sublattice and its negative on the other. Missing neighbours have value zero. The acoustic Laplacian is $L=M/(2h^2)$ and the per-site volume is $8h^3$. An assumed Gauss source at the origin gives

$$
L\phi=\frac{4\pi}{8h^3}e_0,\qquad
G=\frac{\pi}{h}M^{-1},\qquad \phi=Ge_0 .
$$

The matrix inverse is notation. The code solves linear systems. No analytical inverse-radius function, Bohr profile or continuum boundary value enters these graph solves. The charge convention, Gauss coupling and kinetic scale are physical inputs. They set a reduced Bohr length $a_\mu=\hbar^2/(\mu\kappa)$ and energy $E_\mu=\mu\kappa^2/\hbar^2$, with $\kappa=e^2/(4\pi\epsilon_0)$ and electron–proton reduced mass $\mu$.

For one mobile particle at site $i$, use the conditional source $q_i=e_0-e_i$. It sums to zero in every configuration. If $p_i=|\psi_i|^2$ and $\sum p_i=1$, its mean field energy is

$$
\sum_i p_i\,q_i^\top Gq_i/2
=G_{00}/2+\sum_i p_i G_{ii}/2-\sum_i p_i G_{0i}.
$$

Subtract each point's own energy. This defines the pair interaction, including the self-energy convention at the finite wall where $G_{ii}$ varies. The remaining energy is linear in the probability. With the kinetic assumption, constrained variation yields

$$
H\psi=\left(\frac{M}{4h^2}-\operatorname{diag}(\phi)\right)\psi=E\psi .
$$

The neutral **average** field is still $G(e_0-p)$ for a probe of the atom. Using that same field as the electron's own binding potential is a different operation. Squaring the average source before variation gives $-p^\top Ge_0+p^\top Gp/2$ after subtracting the fixed core term. This feeds the particle its own repulsion. The difference between the two field energies before self subtraction is the nonnegative variance $\sum_i p_i(e_i-p)^\top G(e_i-p)/2$. The identity is checked using rational matrices on a 17-site graph.

**Independent continuum control.** Using a conventional spherical radial solver with step 0.01 and radius 90, the ordinary single-electron ground state gives mean radius 1.500025. Feeding the whole neutral mean potential back into the same electron gives 2.504034, about 67% too large. This is a specific failure of that self-interaction prescription. It does not rule out other nonlinear theories. The continuum control uses an inverse-radius input and is separate from the lattice solve.

## 2. What came out of the lattice?

The scalar sector consists of amplitudes invariant under all 24 tetrahedral permutations. For a polar component, project onto the character of $x$ under the eight signed permutations preserving the x axis as a line. In particular the x-polar amplitude changes sign when the x coordinate flips with one other coordinate. The other two partners follow by rotating the labels. These projections impose symmetry classes, leaving the radial shape and all eigenvalues free. They do not impose continuous rotational symmetry or a prescribed angular polynomial. A fixed random starting vector is used in each sparse diagonalization.

The basis on each orbit has unit norm. Hopping to another orbit therefore carries a factor $\sqrt{m_i/m_j}$ times the character sign, where $m_i$ is the size of orbit $i$. On a separate 3,061-site ball the full, unprojected Hamiltonian matches the first five reduced energies within $4.2\times10^{-15}$. The checks also verify the complete Laplacian intertwining relation and both basis normalizations. On the largest ball the calculation targets the two lowest scalar modes and the lowest mode in one polar sector. We have not enumerated every competing symmetry class on that ball.

| Observable at $h=0.10$, $R=24$ | Graph | Hydrogen benchmark | Relative difference |
|---|---:|---:|---:|
| 1s mean radius | 1.468285 | 1.5 | −2.11% |
| 2s mean radius | 5.931743 | 6 | −1.14% |
| 2p mean radius | 4.993044 | 5 | −0.14% |
| 2s radial node | 1.962590 | 2 | −1.87% |
| 1s to 2s gap | 0.383503 | 0.375 | +2.27% |
| 1s to 2p gap | 0.384772 | 0.375 | +2.61% |
| 2p angular mean of $x^2/r^2$ | 0.600004 | 0.6 | +0.00074% |

These differences quantify a numerical comparison to the nonrelativistic hydrogen problem. They are not errors against measured line positions. The wall shifts the absolute potential, so we compare gaps. The 2s shell-averaged amplitude has one sign change, between radii 1.95959 and 1.96723. Linear interpolation gives the tabulated estimate. The radial density plot uses Gaussian smoothing with width 0.13 for display only. The raw amplitudes give the node, means and energy gaps.

Continuum reference vectors sampled and normalized on the same sites give squared overlaps 0.999628, 0.999597 and 0.999997 for 1s, 2s and 2p respectively. These are shape comparisons after solving. A high overlap need not imply an equally accurate energy.

| $h$ at $R=24$ | Sites represented | 2p minus 2s | 2s node | Three-leg matrix element |
|---:|---:|---:|---:|---:|
| 0.30 | 268,057 | 0.012055 | 1.6929 | 0.017717 |
| 0.20 | 904,741 | 0.005281 | 1.8535 | 0.012112 |
| 0.15 | 2,144,457 | 0.002913 | 1.9168 | 0.009103 |
| 0.12 | 4,188,637 | 0.001841 | 1.9457 | 0.007279 |
| 0.10 | 7,237,689 | 0.001269 | 1.9626 | 0.006062 |

At fixed $h=0.10$, increasing $R$ from 20 to 24 changes the 1s to 2p gap by about $4.9\times10^{-6}$. The 2p minus 2s difference falls by nearly a factor of ten when the spacing is divided by three at fixed radius 24. This is consistent with a grid effect. The calculation provides no evidence for a physical fine-structure or Lamb shift.

## 3. Does the three-leg winding select a polar orbital?

**Selection rule.** Any tetrahedrally invariant scalar potential has exactly zero matrix element between the invariant ground state and the polar triplet. This includes the field of a central point or four equal neighbours. A time-dependent scalar modulation alone preserves the invariant subspace at every instant. Its 1s to 2s matrix element for a unit central source is nonzero, about 0.21996 at the finest spacing. A nonzero element permits excitation by an appropriate drive. It does not establish actual occupation.

Write the tetrahedral directions as the rows of $S$, in order $(+++),(+--),(-+-),(--+)$. Let $B_{ki}$ denote the 1s to $2p_k$ matrix element of the graph potential of a unit source at neighbour $i$. Tetrahedral covariance forces each column parallel to its own direction. The stabilizer fixes only that line, and transitivity fixes a common coefficient,

$$
B=b S^\top .
$$

On the unrestricted 3,061-site test graph direct independent potential solves give this entire matrix with $b=0.05039323$ for its own coarse spacing. On larger graphs we use reciprocity, solving $G(\psi_{1s}\psi_{2p_x})$ in the polar sector and reading its value at neighbour 0.

**Connection to the earlier winding.** In [sector conversion](../sector-conversion/) take $a=(0,1,\omega,\bar\omega)$ with $\omega=e^{2\pi i/3}$. For the unnormalized outer array $Y_{ij}=a_i+3a_j$ off the diagonal, column sums are $8a_j$ while row sums vanish. Using the column read to weight nearby sources is a proposed coupling. It yields two distinguishable cases.

- **Intensity read.** For $w=(0,1,1,1)/3$, $Bw=-b(1,1,1)^\top/3$. Up to sign this selects a real p mode along the silent leg. Subtracting the four-equal baseline leaves the same transition and preserves net source. The matrix element norm is $|b|/\sqrt3$.
- **Coherent read.** For the oscillatory phasor $w=a/3$, the sum is zero and $Bw=(2b/3)(1,\omega,\bar\omega)^\top$. The normalized vector $d=(1,\omega,\bar\omega)^\top/\sqrt3$ obeys $d^\top d=0$, $d^\dagger d=1$ and $-i\bar d\times d=(1,1,1)^\top/\sqrt3$. Its real and imaginary parts are perpendicular and equally long. Conjugating the drive reverses handedness. A real time-dependent potential would use the real part of the phasor times an oscillating carrier.

The two phasors use the same sum of absolute weights. In this convention the coherent transition norm is twice the intensity case. The intensity read loses the sense of winding. These are linear response amplitudes, without a transition rate, drive frequency or population prediction. The circular panel in the figure combines the three rotated numerical p partners with the calculated phases.

**Size test.** At $h=0.1$ the three-leg intensity element divided by $h$ is 0.060619. The continuum dipole estimate is $4/(27\sqrt6)=0.060481$ in the same convention. To obtain it, expand a point source displaced by $hS_i$ to first order. Between conventional 1s and $2p_x$ functions, the $x/r^3$ matrix element is $\int_0^\infty r e^{-3r/2}dr/(3\sqrt2)=4/(27\sqrt2)$. The three-leg average adds a $1/\sqrt3$ factor. This is an independent benchmark. The shrinking matrix element is consistent with an ordinary dipole whose size vanishes with the grid. A finite physical response requires an independently derived source extent or coupling.

## 4. What is established and what to test next

- The graph gives a conditional mechanism for hydrogen-like eigenfunctions without inserting a radial wavefunction. The inverse Laplacian and kinetic term deliberately reproduce familiar continuum physics. Matching hydrogen in this limit is a consistency test of that model.
- The three-phase input carries information absent from a purely radial reversal. Its proposed electric coupling would select a handed p combination. We have not derived the coupling from the microscopic Hamiltonian. The incoming field used in the local reversal study has no specified spatial phasor drive.
- This one-particle calculation does not derive multi-electron filling, Pauli exclusion, atomic valence, elementary charge, or the energy scale from geometry alone. To distinguish the proposal from an ordinary dipole drive, the next calculation should derive the spatial support and phase of a **conserved exterior current** from the full vortex dynamics and check whether its dipole survives refinement at fixed physical radius.

## 5. Reproduction

Run from this directory. The scripts use Python 3, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and Matplotlib 3.10.8 in the tested environment. The intermediate eigenpairs use about 171 MiB and are regenerated in the chosen scratch folder.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    export MPLBACKEND=Agg
    python controls.py
    python selection.py
    python solve.py /tmp/hyd-shell
    python analyze.py /tmp/hyd-shell
    python plot.py /tmp/hyd-shell

[Graph](diamond.py) · [Eigensolver](solve.py) · [Scoring](analyze.py) · [Controls](controls.py) · [Phase selection](selection.py) · [Figure](plot.py)

The first two tests run independently of the large grids. The maximum eigenpair residual over the seven grid runs was below $3\times10^{-11}$. That number measures solver consistency only. The finite grid and domain dominate the reported benchmark differences.
