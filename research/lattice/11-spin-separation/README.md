# Lattice 11 · The missing spin information

**A scalar limitation, a four-corner experiment and a failed repair** · 13 December 2026

[Three-page note and proof](separation.pdf) · [83 atoms](elements.csv) · [284 occupation pairs](pairs.csv) · [Radial decomposition](radial_parts.csv) · [Checks](checks.txt)

## Question

The [continuum study](../10-lindhard-kl/README.md) improved several first ionization energies but produced a persistent offset in La–Yb. Could one change to the scalar kernel fix both the spin response and the mean correlation energy?

**There is a precise obstruction.** Let $E_J$ be the three-dimensional Coulomb ring integral in Lattice 10 using a universal scalar function $J$ of the summed Lindhard response alone. At fixed total density the Fermi wave vector of a fully polarized gas is $2^{1/3}$ times the unpolarized value. Rescaling momentum and imaginary frequency gives

$$
E_J(r_s,1)=\frac{1}{2} E_J(r_s/2^{4/3},0).
$$

This holds for the difference of any two such kernels. If a change to RPA supplies a finite high-density constant $d$ in the unpolarized case, it supplies $d/2$ at full polarization. Second-order exchange contributes the same nonzero constant $C$ at either endpoint. Therefore the worst endpoint error is at least $C/3=0.00805972$ Hartree per electron, even for the best choice of $d$. This applies to the gas constant and imposes no lower bound on atomic ionization errors. The note gives the proof and assumptions.

## A two-bit Hadamard experiment

For each model define $B(n)=\epsilon(n,0)$ and $S(n,\zeta)=\epsilon(n,\zeta)-B(n)$. Pick the baseline and spin increment independently. F denotes forward KL, P denotes PZ81. The first letter in each label specifies the baseline. Reoptimize all active neutral and cation orbitals at the two new corners FP and PF, holding the occupations offered to each model fixed. We reuse the stored PP and FF corner energies. The matrix $H_2 I H_2^T/2$ separates the mean, baseline, spin and interaction contrasts of this two-by-two experiment. Its off-diagonal entries give the two main effects up to sign.

| Model | H–Xe MAE | Cs–Bi MAE | All 83 MAE | Median absolute error | Adjacent difference MAE |
|---|---:|---:|---:|---:|---:|
| PP | 0.2783 | 0.4027 | 0.3218 | 0.2191 | 0.2745 |
| FP | **0.1986** | 0.5079 | **0.3067** | 0.2328 | 0.2742 |
| PF | 0.3419 | 0.4650 | 0.3847 | 0.3049 | 0.3501 |
| FF | 0.2798 | 0.5558 | 0.3762 | 0.3131 | 0.3519 |

All entries are in eV. The last column scores the changes from one element to the next and cancels a common shift. FP lowers mean absolute error versus PZ81 by 4.7%, but raises median absolute error and changes the adjacent score by less than 0.0004 eV. It uses published spin information and was selected after examining the data. There is no independent test set. All four models give 66 correct neutral occupancies out of 83, including 42 with only one candidate.

![Spin contribution for fixed removal pairs and errors against NIST](spin.png)

## Observations

- **Pairing.** For orbital occupancy $k$ with capacity $g$, count $\min(k,g-k)$ unpaired electrons under the spherical maximum-spin convention. Enumerate every offered neutral and cation differing by a single removal, including excited configurations. In all 284 cases the change of spin increment from P to F moves the calculated ionization energy in the opposite direction from the change in unpaired count. Both baselines and both grids give the same sign. These are correlated model contrasts, not independent measurements or a universal theorem.
- **Experiment.** Among the 80 atoms with common minimizing choices the 37 removals reducing unpaired count show a mean spin contribution of +0.1764 eV. The 43 increasing that count give −0.1553 eV. Fe, Tc and Re have a change of minimizing cation across models and are retained in the overall scores.
- **Localization.** La through Yb all lose one electron from a paired 6s orbital. The forward minus PZ81 shift is −0.28047 eV on average with a population standard deviation of 0.00337 eV. Baseline and spin contributions are −0.13360 and −0.14687 eV. These elements account for 86.9% of the net excess absolute error of FF over PP. Re-evaluating both correlation energies on fixed PZ81 densities places about 78% of the signed shift between 3 and 6 bohr. Repeating on forward densities gives a similar result. These bins concern the difference between the two local functionals.
- **Ru.** The FP combination gives 7.37047 eV against the NIST reference of 7.36050 eV. In the full FF calculation the +0.17415 eV spin contribution largely cancels the −0.15009 eV baseline contribution. A single close match does not validate the mechanism.
- **Failure test.** Applying separate same-spin copies of the forward-minus-RPA correction and matching the known high-density constant solves the endpoint mismatch. The same proposal yields positive correlation energy for the fully polarized gas at $r_s=1000$. We rejected this version before applying it to atoms. See page 3 for the explicit formula.

## Reproduce

Keep the Lattice 09, 10 and 11 directories together. The [NIST reference data and solver description](../09-orbitals-radial-scf/RUN.md) and the [continuum conventions and references](../10-lindhard-kl/README.md) are unchanged. To verify the supplied results offline, run the following from this folder.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python analyze.py
python patterns.py
python check.py
~~~

For a full regeneration run these commands, with the preceding environment variables set.

~~~sh
python separate.py
python separate.py --fine
python analyze.py > summary.txt
python patterns.py > pattern_checks.txt
python locate.py > radial.txt
python check.py > checks.txt
python figure.py
pdflatex -halt-on-error separation.tex
pdflatex -halt-on-error separation.tex
~~~

The two grids each add 734 self-consistent calculations. The stored [primary](states.csv) and [refined](fine.csv) results give identical minimum-energy choices. [Summary](summary.txt) reports the signed components, [pairing tests](pattern_checks.txt) compare signs and experimental errors, and [radial averages](radial.txt) record the fixed-density check. The deliberately rejected same-spin proposal is evaluated at the end of [check.py](check.py).
