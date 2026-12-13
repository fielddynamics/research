# From shell counts to energies

*Field Dynamics Research · Nuclear Shell Closure Lab · Tests 87–91*

[PDF summary](reports/shell-energies.pdf) · [Rebuild the summary](reports/shell_energies.py)

The strongest mathematical result is that averaging four orientations of a rank-21 projector preserves trace 21 while activating 53 independent directions. The most useful empirical constraint comes from nickel and platinum. Any correction to the tested radial energies must distinguish those rows. A single occupancy bonus cannot do it.

![Ionization errors, four orientation spectrum and the effect of measured neighbors](reports/shell-energies.png)

## Five decisions

1. [Half filling](test-87-shell-occupancy/). Keep the distance to the nearer shell boundary as a comparison. On Ge, As, Se and Br, a half-shell formula anchored by Ga and Kr scores 0.186 eV against 0.188 eV for copying the normalized mean of the previous periods. Both overstate the observed As–Se drop. The analogous nuclear load improves a refitted Test 86 baseline by only 0.00179 MeV on average.
2. [Transition density](test-88-transition-exchange/). A fixed orientation sees one polar combination. Averaging over four poles gives an isotropic one-third response on the root triplet. This is a candidate operator. There is no derivation here that the physical clock performs this average. Using ordinary Coulomb energy and optimized radial exponents separately gives 0.225888 eV for the helium singlet–triplet gap versus 0.253918 eV. The same calculation misses helium-like oxygen by 0.65%.
3. [Radial energy](test-89-radial-promotion/). The conventional spherical PBE calculation with scalar relativistic corrections gives 0.107 eV mean error on the same four interior atoms without measured endpoints. It improves the choice of ground configuration for Pt, but W and Ni are still wrong.
4. [Configuration minima](test-90-configuration-energy/). The best existing occupancy rule remains ahead at 76/83. The radial calculation gets 72, and the period-held-out hybrid gets 73. Among 47 real choices these scores are 40, 36 and 37. For the computed energies, Ni needs an extra s→d promotion cost at least 0.28756 eV higher than Pt's. Test term-resolved exchange, correlation and spin–orbit effects against that difference.
5. [Boundary transfer](test-91-boundary-transfer/). On the same 46 nuclei with suitable 2016 neighbors and newly available unmarked 2020 values, distance sharing gives mean absolute errors of 4.039, 1.423 and 0.416 MeV for zero, one and three local inputs, respectively. Global and local objectives differ. For all 74 new targets the plain global liquid drop beats the proposed shell variants on absolute binding.

## What can be unified?

For a shell with capacity $C$ and occupation $k$, use $f=13+8k/C$. The distance $m=\min(k,C-k)$ and the smooth load $m(1-m/C)$ are both even about $f=17$. The first finite difference of $m$ changes sign across half filling. The mixed differences of load-only surfaces remain subject to [Proof 32](../../../proofs/shell-reflection-obstruction/). For a maximum-spin electron determinant, counting like-spin pairs gives $(k^2-2k+m^2)/4$. These are exact bookkeeping identities under the stated assumptions. They give no absolute energy scale.

An interaction on transition densities can distinguish two states with the same one-electron density. It is worth deriving a physical two-particle vertex whose angular part can be checked against Test 88. The next calculation should compute the radial kernel and its normalization independently, then predict the helium-like sequence and row-dependent promotion splittings without retuning. The GFD operator, conventional Coulomb benchmark and spherical DFT control are separate calculations.

## Reproduction

From the repository root, with Python 3.12, NumPy and SciPy, run the following. The Test 89 short audit checks saved energy tables. Its README gives the full PySCF reconstruction. The report uses Matplotlib.

~~~sh
cd research/nuclear/shell-closure-lab
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B test-87-shell-occupancy/verify.py
python3 -B test-88-transition-exchange/exchange.py
python3 -B test-89-radial-promotion/verify.py
python3 -B test-90-configuration-energy/verify.py
python3 -B test-91-boundary-transfer/verify.py
python3 -B reports/shell_energies.py
~~~

These comparisons use the archive's configuration labels, rounded lower-period ionization tables, a [NIST ASD](https://physics.nist.gov/asd) extract and [AME2016](https://www-nds.iaea.org/amdc/ame2016/mass16.txt) and [AME2020](https://doi.org/10.1088/1674-1137/abddaf) evaluations. Test 87 freezes the 4p profiles from the preceding pilot. The research series is exploratory. The 2016 fit tests table-to-table transfer, with prior knowledge of 2020 results during model design.
