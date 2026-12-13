# Reproducing Lattice 09

All commands run from this directory. The included CSV files support offline verification. The tested versions were Python 3.12.14 on Linux with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and Matplotlib 3.10.8. Use normal Python assertion mode. The derivative tests use extended precision via NumPy longdouble.

## Quick check

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python angular.py
python score.py
python checks.py
```

The first command constructs the graph and polynomial rotations independently. The second scores saved energies against [nist.csv](nist.csv) and writes the tables. The third checks functional derivatives, analytic Coulomb controls, occupancy counts, convergence and refinement. Compare stdout with [angular.txt](angular.txt), [results.txt](results.txt) and [checks.txt](checks.txt).

## Full calculation

This replaces the generated data and plots in the current directory. The sweeps use three workers by default. Only scoring and reporting need the NIST references.

```sh
set -e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python angular.py > angular.txt
python sweep.py main
python sweep.py fine
python sweep.py box
python ions.py
python ions.py --fine
python anions.py
python response.py
python score.py > results.txt
python checks.py > checks.txt
python plots.py
pdflatex -halt-on-error orbitals.tex
pdflatex -halt-on-error orbitals.tex
```

Some ordinary SCF attempts print convergence failures for negative ions. Those rows have charge −1 and a missing energy marked nan. The independent direct minimizer in anions.py supplies all anion diagnostics for the two boxes. The scoring script stops on a nonfinite neutral or positive-ion total energy. PDF compilation needs a TeX installation with the packages listed in [orbitals.tex](orbitals.tex).

## Candidate rules and numerical conventions

- Use the all-electron, nonrelativistic point nucleus in Hartree atomic units. The constants for eV and pm come from scipy.constants. Use a nonuniform sinh mesh, vanishing radial wavefunction at both endpoints, spherical spin densities and one-electron subshell filling with aligned majority spins. Self-consistent potentials converge to a maximum residual below 2e−8 hartree. There is no empirical screening table, spin–orbit energy, nuclear recoil or multiplet correction.
- Start every neutral at Madelung filling. At Z = 21–30, 39–48, 71–80 also transfer one or two outer s electrons to the preceding d shell when allowed. At Z = 57–70 also transfer up to two 4f electrons to 5d. There are 41 actual competitions and 42 single choices.
- Through Ar use Madelung filling for Z−1 and Z+1 electrons. For positive ions from K to Bi, try one hole in each occupied active subshell of each candidate neutral. Use ns and (n−1)d in the three d rows, 6s, 4f and 5d in the lanthanide range, and the subshell of highest (n, l) in lexicographic order elsewhere. Deduplicate, solve separately and rank by total energy.
- Treat NIST state labels as the occupancy targets. Report unweighted mean absolute errors over elements and mean absolute percentage errors over the five listed closed-shell responses. There was no optimization of coefficients against these targets. This is a comparison to known values, with no blinded holdout.

## Outputs

| File | Contents |
|---|---|
| [elements.csv](elements.csv) | 83 records with all three models. Signed error is calculated minus NIST. A hit is 1 for matching occupancy. Penalty is the model energy of the reference configuration above the allowed minimum. Blank response cells are unevaluated. |
| [results.csv](results.csv), [exceptions.csv](exceptions.csv) | All 249 comparisons and the 39 model rows for the 13 Madelung exceptions. The fine ion hit flags agreement of the two meshes only. |
| [main.csv](main.csv), [fine.csv](fine.csv), [box.csv](box.csv) | Individual energies in hartree. The larger box uses 1,100 interior points and 90 bohr for H–Ar. |
| [ions.csv](ions.csv), [ions_fine.csv](ions_fine.csv) | Positive-ion candidates for K–Bi. |
| [response.csv](response.csv), [polarizabilities.csv](polarizabilities.csv) | Bare and screened responses, hydrogen control, and comparisons in cubic ångströms. |
| [anions.csv](anions.csv), [affinities.csv](affinities.csv) | Direct minimization including occupied eigenvalues, integrated tail and finite-volume energy differences. |

## Reference data and provenance

The included table was extracted on 13 December 2026. The numerical solver does not read the reference table. NIST supplies evaluated values, some with annotations. The marker and uncertainty columns preserve those qualifiers.

- [NIST Atomic Spectra Database ionization energies](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html) · [H–Bi CSV query](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=H-Bi&units=1&format=2&order=0&at_num_out=on&sp_name_out=on&ion_charge_out=on&shells_out=on&conf_out=on&level_out=on&ion_conf_out=on&e_out=0&unc_out=on). Keep charge zero, the ground shells, level, energy in eV, markers and quoted uncertainty.
- [NIST CCCBDB experimental polarizabilities](https://cccbdb.nist.gov/pollistx.asp) and [electron affinity index](https://cccbdb.nist.gov/elecaff1x.asp). For each element H–Ar read its atom page using the CAS number, for example [H](https://cccbdb.nist.gov/elecaff2x.asp?casno=12385136). Twelve pages yield positive experimental affinity values. Blank entries are excluded from the affinity diagnostics.
- [Perdew and Zunger, Physical Review B 23, 5048 (1981)](https://doi.org/10.1103/PhysRevB.23.5048). We use the local correlation parameterization and its spin interpolation. We use no orbital self-interaction correction.

To regenerate the reference table from locally saved pages, put the ASD CSV in conf.csv, the polarizability HTML in polar, the affinity index in ea and individual affinity pages in eaH through eaAr, using the chemical symbol as suffix. Run `python extract_reference.py /path/to/pages`. The archive includes the processed data and parser. Future revisions of the source databases may change the numbers.
