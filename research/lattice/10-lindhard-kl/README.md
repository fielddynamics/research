# Lattice 10 · From one pole to the Lindhard continuum

**Uniform electron gas and 83-element benchmark** · 13 December 2026

[Four-page note](continuum.pdf) · [Standalone Python](lindhard.py) · [Gas energies](gas.csv) · [83 elements](elements.csv) · [Ruthenium](ruthenium.csv) · [Checks](verification.txt)

## Question

Does replacing the [Lattice 09](../09-orbitals-radial-scf/README.md) single-pole approximation with the spin-resolved Lindhard spectrum fix its high-density behavior, its Ru configuration reversal and its atomic ionization errors? The trial uses a forward Gaussian relative entropy at every momentum and imaginary frequency. A second calculation switches to the reverse entropy at the same response. A control keeps the single pole but removes its opposite-spin weight.

## Main findings

- **High density.** Both continuum kernels give the correct leading logarithm. In an unpolarized gas, forward KL adds 0.03109069 Ha to the RPA constant, or 128.6% of the exact second-order exchange contribution. The residual error in that constant is 3.50 times smaller than in RPA. This comparison is specific to that asymptotic coefficient.
- **Low density.** Forward KL approaches one quarter of RPA. Both decay as $r_s^{-3/4}$ instead of the physical $r_s^{-1}$. Neither supplies the complete dilute limit.
- **Ruthenium.** Forward KL favors the NIST occupancy by 0.595 eV. Removing the old spin weight alone also fixes the ordering, by 0.799 eV. While forward KL gets the occupancy right, its absolute first-ionization error in Ru increases from 0.109 to 0.184 eV.
- **Across the atoms.** Forward KL lowers the original ionization error on 59 of 83 elements and beats the PZ81 control on 29. The two models have similar mean absolute errors through Xe. Cs through Bi accounts for 98.2% of the net excess absolute error of forward KL over PZ81. This split emerged after scoring.
- **Other targets.** The new model gets Fe and Ru right but loses Ti, Zr and Hf. It misses Ce and Pt. No anion calculations are claimed here. All three new calculations use atomic Coulomb physics, Dirac exchange, fixed candidate sets and spherical spin densities from Lattice 09. NIST data are used for scoring. The local gas approximation does not imply that a full orbital-dependent atomic RPA calculation has these errors.

![First-ionization residuals and cumulative paired excess absolute error](comparison.png)

| Correlation model | MAE H–Bi, eV | Correct of 41 contested | Correct of 13 exceptions | Polarizability MAPE, 5 atoms |
|---|---:|---:|---:|---:|
| Exchange alone | 0.978 | 24 | 8 | 19.94% |
| Lattice 09 single pole | 0.468 | 25 | 7 | 12.28% |
| Single pole with h fixed at one | 0.499 | 24 | 8 | 12.28% |
| Local RPA gas | 0.573 | 24 | 8 | 11.38% |
| Local forward KL gas | 0.376 | 24 | 8 | 12.50% |
| PZ81 | 0.322 | 24 | 8 | 12.03% |

The remaining 42 neutral atoms have one candidate each. Their automatic configuration matches count toward the 83-element totals. Polarizabilities use He, Be, Ne, Mg and Ar. See the [full scores](scores.csv), [closed-shell response](dipole.csv) and [summary](summary.txt). The first, second and last rows use the previously saved Lattice 09 results.

## Exact identity

In Hartree atomic units define $k=(9\pi/4)^{1/3}/r_s$, $x=q/(2k)$, $y=\omega/(qk)$, and $u=-4\pi\chi_0(q,i\omega)/q^2$. The scalar kernels and energy per electron are

$$
L=u-\log(1+u),\qquad W=\log(1+u)-\frac{u}{1+u},\qquad
\epsilon_J=-\frac{12k^2}{\pi}\int_0^\infty\int_0^\infty x^3 J(u)\,dx\,dy.
$$

Here $W=2K(m)$ for $m=u/(1+u)$. The difference $L-W$ equals the closure potential $V_0(m)$. At fixed $x,y,\zeta$ the response scales linearly with $r_s$. Since $W=uL'(u)-L(u)$, differentiation gives

$$
\boxed{\epsilon_{\rm FKL}=\partial_{r_s}(r_s\epsilon_{\rm RPA})}.
$$

The identity holds at every density in this uniform-gas model. It yields the two limiting relations directly. Applying it to the exact uniform gas would produce the negative correlation kinetic energy by the virial relation. Using the corresponding RPA quantity as the total local correlation energy is a hypothesis. The four-page note gives the derivation and a second check by integrating the dilute kernel.

## Reproduce the gas calculation

The ASCII script requires Python 3, NumPy and SciPy. Running it alone evaluates both integrals and PZ81. The CSV covers 67 radii in the interval 0.01 to 50 at 11 polarizations from 0 to 1. PZ81 provides a published comparison, without entering the construction of the interpolation tables.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python lindhard.py --rs 0.01 0.1 1 2 5 10 50 --zeta 0.5
python lindhard.py --grid gas.csv --table gas.npz
python lindhard.py --order 28 --nr 136 --ns 58 --table refined.npz
python verify.py
~~~

The standalone file is sufficient for the first three commands. The test and atomic scripts use the sibling Lattice 09 directory. The tested environment is recorded in [Lattice 09 RUN.md](../09-orbitals-radial-scf/RUN.md).

The quadrature splits at both spin Fermi surfaces and covers infinite frequency and momentum by changes of variables. A complex series avoids cancellation in the large-argument Lindhard response. A small-response series stabilizes the log kernels. For extreme densities outside the benchmark interval, increase order and check convergence, as in [verify.py](verify.py).

### Using the tables

~~~python
from lindhard import Table
import numpy as np

fkl = Table("gas.npz", "FKL")
energy, rs_derivative, spin_derivative = fkl.evaluate(2.0, 0.5)
energy, spin_potentials = fkl(np.array([[0.03], [0.01]]))
~~~

The second output of evaluate is $r_s\partial_{r_s}\epsilon$, the third is $\partial_\zeta\epsilon$. Passing the Table instance directly as the model argument of Lattice 09's solve adds correlation to its unchanged Dirac exchange. The adapter supplies $v_{\uparrow,\downarrow}=\epsilon-r_s\partial_{r_s}\epsilon/3+(\pm1-\zeta)\partial_\zeta\epsilon$.

The primary table uses 112 by 48 Chebyshev nodes. Its broad radius domain from 0.001 to $10^{11}$ covers the densities at both the core and outer radial tail. For $d=(1-\zeta^2)^{1/3}$ we interpolate the fully polarized endpoint separately from $(\epsilon-\epsilon_{\rm end})/d^3$ in $\log r_s$ and $d$, scaling both by $(1+r_s)^{3/4}$. The coefficients approximate calculated integrals with zero parameters fitted to atomic measurements. Independent direct quadrature at 261 off-grid or endpoint pairs in the requested range found maximum energy errors below $6\times10^{-9}$ Ha on each table. This is a sampled check.

## Reproduce the atomic comparison

~~~sh
python atoms.py
python atoms.py --table refined.npz --points 1400 --output fine.csv
python compare.py
python dipole.py
python figure.py
pdflatex -halt-on-error continuum.tex
pdflatex -halt-on-error continuum.tex
~~~

Each of [states.csv](states.csv) and [fine.csv](fine.csv) records 1,101 converged calculations, including every neutral and cation candidate for the three new variants. The primary settings are 800 interior radial points and quadrature order 20. The second pass changes both mesh and table, checking their combined effect. All minimum-energy selections are stable. The largest FKL first-ionization shift is 0.00269 eV. Use [verification.txt](verification.txt) for gas checks and [dipole.txt](dipole.txt) for the three new response errors.

## Sources and scope

- [Lattice 09 reference extract and methodology](../09-orbitals-radial-scf/RUN.md) including [NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html) and [CCCBDB](https://cccbdb.nist.gov/pollistx.asp).
- [Gell-Mann and Brueckner, 1957](https://doi.org/10.1103/PhysRev.106.364), high-density expansion of the electron gas.
- [Loos and Gill, 2011](https://doi.org/10.1103/PhysRevB.84.033103), spin-dependent high-density expansion. We use the known second-order exchange constant and compute the ring constant numerically.
- [Perdew and Zunger, 1981](https://doi.org/10.1103/PhysRevB.23.5048), local correlation parameterization. Treat its values as an approximation to the electron gas. The benchmark does not compare against a raw quantum Monte Carlo dataset.

The next test should apply the same scalar-relativistic correction to both PZ81 and forward KL, keeping every occupation list fixed. This would test whether the heavy-element gap narrows under a common physical correction.
