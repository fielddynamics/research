# Lattice 09 · From the Hadamard cube to atomic orbitals

**Orbital algebra and a controlled atomic benchmark** · 13 December 2026

[Six-page note](orbitals.pdf) · [One row per element](elements.csv) · [Full results](results.csv) · [Exact checks](angular.txt) · [Numerical checks](checks.txt) · [Scores](results.txt)

## 1. Hypothesis and experiment

Does the octahedral incidence in [Lattice 07](../07-hodge-chirality/README.md) determine atomic rotations? Does a local correlation model using its Gaussian cost improve actual atomic energies?

We first construct the incidence matrices from oriented edges. We compare them with derivatives of real spherical harmonics and solve the rotation commutators for every missing skew entry. We then hold the Coulomb problem, occupations, spin prescription and radial discretization fixed while changing the correlation term. Only the scoring step reads the NIST table. This tests a specific electronic hypothesis with no element-by-element fitting. It uses nuclear charge and electron count as independent inputs. Isotope shifts, finite nuclear size, nuclear binding and the origin of the electronic energy scale are outside the calculation.

![First ionization energies and signed residuals through Bi](ionization.png)

## 2. What follows from the graph

In the basis of the note, the odd block of the Lattice 07 map gives the cross product matrix. The even block sends diagonal to off-diagonal quadrupoles through $b_a=-\operatorname{diag}(a)[\mathbf 1]_\times E$, where the columns of $E$ are the two normalized trace-free diagonal coefficients. If this block has a common nonzero gain and the real skew generators satisfy the angular momentum commutators, their completion is unique up to a basis sign.

$$
L_p(a)=i[a]_\times,\qquad
L_d(a)=i\begin{pmatrix}0&-\sqrt2\,b_a^\top\\
\sqrt2\,b_a&-[a]_\times\end{pmatrix}.
$$

The rotation condition supplies physical information beyond the graph. The singular values of the off-diagonal block alone do not give the full magnetic quantum numbers. The full matrices obey the angular momentum algebra for every axis. The two real $E_g$ states have zero first-order orbital matrix within that doublet. Their squared couplings to $T_{2g}$ along the three Cartesian axes are $(1,1,4)$ and $(3,3,0)$. Converting these to magnetic shifts requires occupations and energy denominators.

![Zeros and nonzero samples of a cubic harmonic on three direction sets](directions.png)

The scalar samples at 14 directions resolve **13 of 16** spatial functions through $f$. The invisible triplet consists of the cyclic permutations of $x(y^2-z^2)$. The 26-point rule of [Lattice 03](../03-aqual-mev/README.md) recovers every overlap and electric dipole matrix through $f$. For the quartic perturbation $C(\sum_i x_i^4-3/5)$ the integrand for the $d$ shell reaches degree eight. The 26-point rule gives a gap of $3C/7$, or **9/4 of the exact gap**. The 38-point Lebedev rule gives the continuum value $4C/21$. The coefficient $C$ still depends on the environment.

### What the eight minima mean

Let $r=|a|$, $s_\pm^2=r^2\pm\sqrt{r^4-3\sum_{i<j}a_i^2a_j^2}$ and $L(t)=t-\log(1+t)$. With extra midpoint gain $\eta$, the dimensionless energy from the two additional singular values is

$$
E_\eta=\frac{r^2}{2}-L(r)-\frac{L(\eta s_+)+L(\eta s_-)}2.
$$

For $\eta>0$, $y\mapsto L(\eta\sqrt y)$ is strictly concave. At fixed positive $r$ the energy therefore reaches its minimum when the two singular values coincide. This requires equal absolute coordinates, giving eight body diagonals. The minimizing radius is the positive root of $\eta r^2+(1-\eta^2)r-\eta^2=0$. The radial and tangential curvatures there are

$$
\kappa_\parallel=\frac{r}{(1+r)^2}+\frac{\eta^3r}{(1+\eta r)^2},
\qquad
\kappa_\perp=\frac{\eta^3r}{2(1+\eta r)^2}.
$$

Full gain gives $r=1$ and curvatures $1/2$ and $1/8$. At zero gain the minimum is at the origin. These are local field orientations. To distinguish diamond from close packing would require comparative energies of interacting sites at relaxed positions. The orthogonal tetrahedral and octahedral hybrid bases alone cannot assign a molecule or crystal structure.

## 3. A falsifiable correlation model

The spherical Hamiltonian commutes with rotations. Switching to cubic harmonics preserves its spectrum. The radial solver uses that equivalence through the centrifugal term and spin capacities. The dipole response uses the explicit angular matrix elements. No extra energy advantage can be ascribed to a basis change.

The three models share spin Dirac exchange. X stops there, PZ81 adds published Perdew–Zunger correlation, and KL uses a proposed frequency integral of a single Gaussian relative-entropy cost. In atomic units let $n=n_\uparrow+n_\downarrow$, $h=4n_\uparrow n_\downarrow/n^2$, $f=(3\pi^2n)^{2/3}/2$, $p=4\pi n h$ and $\Omega=\sqrt{f^2+p}$. For $m=p/(\omega^2+\Omega^2)$,

$$
\epsilon_c=-\int_0^\infty\frac{-m-\log(1-m)}{2\pi}\,d\omega
           =-\frac{(\Omega-f)^2}{4\Omega}.
$$

The density mapping, pole, negative sign, spin factor and frequency measure are explicit hypotheses. Neither the graph nor AQUAL fixes them. The proposal gives zero correlation for full spin polarization. At fixed $h>0$ it tends to $-8h^2/(9\pi^2)$ at high density and behaves as $-\sqrt{\pi h n}/2$ at low density. The high-density limit misses the known logarithmic dependence of the uniform electron gas. This rules out fixing the asymptotic behavior by multiplying this term by a constant.

## 4. Observations and interpretation

| Model | First ionization MAE, 83 atoms | Configurations, 41 contested | Exceptions recovered, 13 | Polarizability MAPE, 5 atoms |
|---|---:|---:|---:|---:|
| Madelung | — | 28 | 0 | — |
| X | 0.978 eV | 24 | 8 | 19.94% |
| PZ81 | 0.322 eV | 24 | 8 | 12.03% |
| KL | 0.468 eV | 25 | 7 | 12.28% |

**Finding.** KL improves ionization and polarizability against exchange alone. PZ81 has the lowest average errors. The KL model fixes seven Madelung exceptions while introducing ten new errors. All models receive 42 automatic configuration matches because only one neutral candidate was generated for those elements. This differs from the [earlier configuration rules](../../electron-configurations/README.md). Scoring compares subshell occupancies only, without resolving term symbols.

![The 13 Madelung exceptions by model](exceptions.png)

- **Ionization.** Minimize independently over the allowed neutral and cation configurations. Calculate $I_1=E(Z,Z-1)-E(Z,Z)$. All 249 neutral/cation selections agree on meshes of 800 and 1,400 interior points at a box radius of 55 bohr. The largest change in $I_1$ is 0.00328 eV. This is a discretization check within the model.
- **Radii.** The output in pm is the mean radius of the highest occupied spin orbital. Covalent radii require a bonding model.
- **Polarizability.** Solve the static self-consistent dipole response for He, Be, Ne, Mg and Ar. The separate Coulomb hydrogen control gives 4.49999 cubic bohr against 4.5 exactly.
- **Electron affinity.** The first iteration failed in 35 of 54 negative ions on the primary grid. A separate constrained orbital minimization converged for 18 atoms in each model at two box sizes. All 108 highest occupied eigenvalues are positive. The [finite-box energy differences](affinities.csv) are diagnostics. No affinity, hardness or electronegativity prediction passes this binding check.
- **Next test.** Resolve the $4d^7 5s$ and $4d^8$ terms of Ru and compare the energy ordering with the same controls. KL places the observed occupancy 0.309 eV above its minimum. Both controls choose the observed occupancy. Ce and Pt have larger penalties, 3.042 and 2.133 eV, with additional spin and relativistic complications.

### Reproduction and data

See [RUN.md](RUN.md) for assumptions, source links, file descriptions and commands. The [paper](orbitals.pdf) includes the proof of uniqueness, the angular integration test and the correlation derivation.
