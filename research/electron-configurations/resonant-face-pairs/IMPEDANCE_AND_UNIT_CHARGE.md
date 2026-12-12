# Flat impedance, dressed charge, and the helium test

The bare Stage VII dynamics admit no nonzero conserved quadratic read that is both a tetrahedral scalar and odd under chamber exchange. The repository's separate compact-rotor completion does have conserved unit-charge sectors. Its inertia remains free. Taking the repository's geometric fine-structure estimate as an input gives a neutral-helium singlet–triplet gap of \(0.254490128\,\mathrm{eV}\), compared with the NIST centroid gap \(0.253918001\,\mathrm{eV}\). No helium observable was used to set the input. [Native gauge and Gauss calculation](GAUGE_GAUSS_MATCHING.md) · [Neutral helium spectroscopy](TWO_ELECTRON_RADIATION.md)

## Bare Stage VII quadratic charge test

The full registered-overlap energy is \(H(z)=z^\dagger H_0 z+F(z^\dagger Vz/2)\), with \(F\) starting at quartic order in \(z\). A quadratic charge \(z^\dagger Qz\) generates the linear phase transformation \(z\mapsto e^{-itQ}z\). If this preserves \(H\) at all amplitudes, scaling \(z\) toward zero first forces \([H_0,Q]=0\). For \(z^\dagger Vz\ne0\), \(F'\) is nonzero, so invariance of the second term then forces \(z^\dagger i[Q,V]z=0\). These states are dense and the quadratic form is continuous, hence \([V,Q]=0\) on the whole space. The two commutators are also sufficient.

Demand that the read be invariant under all 24 common tetrahedral permutations and change sign when the two chamber labels are exchanged. In that symmetry class orbit sums give 17 candidate real symmetric matrices and 17 candidate imaginary antisymmetric matrices. The verifier imposes both commutators on each basis using integer rescalings of the inherited matrices, \(10H_0\) and \(2V\). Both constraint matrices have exact rational rank 17. The read therefore vanishes even when off-diagonal entries and complex phase coherences are allowed. This statement is specific to quadratic reads on the unchanged classical Stage VII phase space.

A one-sided balanced mode provides a second check on a possible charge assignment from winding alone. For its vector \(z_0\), \(H_0z_0=z_0\) and \(z_0^\dagger Vz_0=0\). Thus \(r e^{-it}z_0\) is an exact orbit at every real amplitude \(r\). The phase makes one turn per period for every occupation \(r^2\|z_0\|^2\). A count of phase turns therefore leaves the occupation scale unspecified.

## A unit-charge sector in the dressed rotor

The separate dressed-exchange witness adds a \(2\pi\)-periodic angle \(\theta\) and its conjugate momentum. Quantize that rotor with periodic wavefunctions, so \(m=-i\partial_\theta\) has integer spectrum in units of \(\hbar\). Quantize the two matter occupations and restrict to \(N_A+N_B=1\). The hop \(e^{i\theta}A^\dagger B\) raises \(m\) by one while lowering \(N_B-N_A\) by two. The operator

$$
Q=N_B-N_A+2m
$$

commutes exactly with the hopping and the free rotor kinetic energy. The charge is odd in this one-matter sector. For fixed odd \(Q\), the two basis states are \(|A,(Q+1)/2\rangle\) and \(|B,(Q-1)/2\rangle\), with Hamiltonian

$$
H_Q=\begin{pmatrix}
(Q+1)^2/(8I) & h_{\rm hop}\\
h_{\rm hop} & (Q-1)^2/(8I)
\end{pmatrix}.
$$

Its lower eigenvalue is \((Q^2+1)/(8I)-\sqrt{h_{\rm hop}^2+Q^2/(16I^2)}\). It increases with \(|Q|\ge1\) for \(I>0\) and \(h_{\rm hop}\ne0\). Thus the lowest one-matter charged sectors are exactly \(Q=\pm1\). Python verifies the commutator and spectra at three different inertias. This conditional result depends on adding the rotor, choosing periodic quantum boundary conditions and assigning the one-matter sector. The existing optical variables do not provide this rotor. If its phase is assigned to a link with \(\theta=2a\), canonical conjugacy gives \(E=2m\) and \(\frac{m^2}{2I}=\frac{E^2}{8I}\). This fixes \(\kappa=1/(4I)\) for that identification, with \(I\) still free. [Published dressed-exchange witness](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md#6-dressed-exchange-and-a-missing-charge-carrier-d-given-premises)

## What fixes the flat impedance?

The diamond completion gives \(c\propto\sqrt{\kappa\beta}\) and

$$
\alpha_{\rm eff}=\frac{q^2}{4\pi}\sqrt{\frac{\kappa}{\beta}}.
$$

Even after choosing the unit sector \(q^2=1\), \((\kappa,\beta)\mapsto(\lambda\kappa,\beta/\lambda)\) leaves the speed and all free transverse frequencies invariant and multiplies the interaction strength by \(\lambda\). The repository's four-port matching supplies another relative condition. Its reflection coefficient depends on the ratio of the matched impedances, and multiplying both by a common factor preserves it. The published optical closure models therefore retain an absolute impedance to determine. [Diamond gauge normalization](GAUGE_GAUSS_MATCHING.md) · [Four-port electron closure witness](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/ELECTRON_CLOSURE_SETTLEMENT.md)

The archived geometric estimate takes \(\alpha_{\rm tree}^{-1}=137+1/28\). The exploratory B14 refinement adds \(\alpha_{\rm tree}/(8\pi)\) to that inverse. Neither formula follows from the two commutators or the rotor. With either formula taken as input, the conversion to ohms is \(Z_0=2(h/e^2)\alpha\), using the independently defined SI elementary charge. This is a conversion of a candidate coupling to impedance, not a microscopic determination of \(e\). [Coles notes on the geometric estimate](../../../GFD_COLES_NOTES.md#82-fine-structure-constant-e) · [Archived B14 proposal](../../unified-closure-action/algebraic-bridges/72-node-supplement/GFD_72_NODE_DAG_SUMMARY.md)

## Correlated helium and O VII without atom-by-atom fitting

For a common Coulomb coupling \(\alpha\) in both electron–nucleus and electron–electron interactions, rescaling length by \(\hbar/(m_ec\alpha)\) gives the same dimensionless two-electron Hamiltonian. Every level difference in energy units is then \(m_ec^2\alpha^2\) times its dimensionless gap. The verifier solves the correlated Coulomb problem with the previously documented diffuse quintuple-zeta basis for both atoms, then applies each specified coupling. It uses the same electron mass, charge assignments and spin statistics for each row.

| Coupling input | \(Z_0\) in SI ohms | He I gap (eV) | O VII gap (eV) |
| --- | ---: | ---: | ---: |
| Geometric tree | 376.73109662 | 0.254490128 | 5.299808533 |
| B14 single-face proposal | 376.73029840 | 0.254489049 | 5.299786075 |
| CODATA control | 376.73031341 | 0.254489070 | 5.299786497 |
| NIST centroids |  | 0.253918001 | 5.283828909 |

The tree input differs from the measured \(\alpha\) by about 2.08 parts per million. It shifts the computed helium gap by \(1.058\,\mu\mathrm{eV}\). The remaining error with the measured \(\alpha\) is \(571.07\,\mu\mathrm{eV}\) in this finite-basis, fixed-nucleus, spin-free calculation. Thus the agreement at about \(0.23\%\) is a transfer test of the prescribed coupling through atomic physics. It leaves helium unable to distinguish these impedance inputs at this accuracy.

To test whether the same native equations plus wave speed enforce the gap, keep \(q=1\) and the wave speed fixed in the gauge completion. Changing the geometric impedance input by factors \(1/2,\ 1,\ 2\) gives helium gaps of \(0.063622532,\ 0.254490128,\ 1.017960512\,\mathrm{eV}\), respectively. The dynamical input that would collapse this family is an absolute electric-to-magnetic stiffness ratio tied to the physical charged sector.

## Reproduction

With NumPy, SciPy, SymPy and PySCF installed, run

~~~sh
OPENBLAS_NUM_THREADS=1 python verify_impedance_charge.py
~~~

The script computes the integer-rank charge obstruction, checks the dressed-rotor quantization, runs the two correlated atomic calculations and propagates the untouched coupling inputs to both gaps.
