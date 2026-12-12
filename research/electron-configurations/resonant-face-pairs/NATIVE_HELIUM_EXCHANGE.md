# Native TetA/TetB resonance tested against helium exchange

The inherited Stage VII scalar overlap gives **zero \(1s\)-\(2p\) exchange**. Its kernel preserves the tetrahedral symmetry type of each input, so it cannot interchange a scalar and a polar orbital between two electron labels. The Stage IX polar work read gives a bright symmetric pair and an exactly dark antisymmetric pair under a spin-independent one-body coupling. That reproduces the electric-dipole selection rule once fermionic spin and statistics are supplied. It does not produce the measured \(0.253918\,\mathrm{eV}\) helium gap or fix an absolute line rate. [Stage VII model](../../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py) · [Correlated helium benchmark](TWO_ELECTRON_RADIATION.md)

## What the native nonlinear overlap contributes

The inherited Stage VII model uses \(E(z)=z^\dagger H_0z+F_t(u)\), where

$$
u=\tfrac12 z^\dagger Vz,\qquad
F_t(u)=2(1+t)\left[|u|-t\chi\ln\left(1+\frac{|u|}{t\chi}\right)\right],
\qquad
\chi=\frac{59}{308}.
$$

The first term capable of generating a pair interaction is
\(F_t(u)=\frac{1+t}{t\chi}u^2+O(|u|^3)\). To give it a two-electron test, lift \(z^\dagger Vz\) to the sum of one-particle operators, \(V_1+V_2\), and normal-order the quartic term. The two-body part on the two-particle space is

$$
W_4=\frac{1+t}{2t\chi}V_1V_2,\qquad
K_{sp}
=\langle s(1)p(2)|W_4|p(1)s(2)\rangle
=\frac{1+t}{2t\chi}|\langle s|V|p\rangle|^2.
$$

Normal ordering removes \(V_1^2\) and \(V_2^2\), which are one-body terms. This lift is a diagnostic of the classical interaction. The classical amplitudes do not supply a derivation of fermionic quantization, occupation units or an energy conversion to eV.

Let \(P_s\) be the average over the 24 permutations of the tetrahedral labels in both chambers. It projects onto the invariant scalar sector. The actual Stage VII slot matrices obey \([V,P_s]=[H_0,P_s]=0\). For a scalar \(s=P_s s\) and any nonscalar \(p=(I-P_s)p\), including the odd polar triplet, \(\langle s|V|p\rangle=0\). This kills the quartic exchange even at exact frequency match. The same kernel has nonzero off-diagonal elements between distinct frequency bands **of the same spatial symmetry type**. This explains how the nonlinear frequency-sum exchange already present in the classical model can survive while helium's scalar–polar matrix element vanishes. [Frequency-sum resonance](../../hadamard-null-cone-vortex-flywheel/closure-audit/time-face-resonance/REPORT.md)

The obstruction extends to the spectral lift \(F_t((V_1+V_2)/2)\) at every order. It commutes separately with \(P_s\otimes I\) and \(I\otimes P_s\). Thus it leaves \(\mathcal H_s\otimes\mathcal H_{\rm other}\) and its reversed ordering invariant. Particle exchange is a unitary equivalence between the two blocks. Every eigenstate in one block pairs with a state of the same energy in the other. Their symmetric and antisymmetric combinations are degenerate. Any one-body counterterms that preserve the same symmetry leave this result intact. Python checks the full 140-dimensional blocks at \(t=1/4,1,4\). It also checks the published gain-one winding state \(w\). Its linearized saturation term contains the factor \(\operatorname{Re}(w^\dagger V\delta z)\), which vanishes for scalar or chamber-odd polar perturbations. This loaded-state check concerns that specific winding branch and those probe sectors.

## Which native read gives the brightness test

On Stage IX the ordinary optical hopping lifts additively as \(H_{36}\otimes I+I\otimes H_{36}\). The two product orderings have the same energy \(E_s+E_p\) for all four polar-port-visible poles. The retained axial receiver has only polar-to-polar matrix elements at the Origin. Its operator annihilates the scalar factor, whose polar Origin amplitude is zero.

The existing polar work probe has the scalar-to-polar matrix element. Write its \(a\) component as
\(D_a=|O_0\rangle\langle O_a|+|O_a\rangle\langle O_0|\), with \(O_0\) the scalar and \(O_a\) the polar Origin component. For \(d_a=\langle s|D_a|p\rangle\), the spin-independent one-body read gives

$$
\langle ss|D_a(1)+D_a(2)|\Psi_+\rangle=\sqrt2\,d_a,\qquad
\langle ss|D_a(1)+D_a(2)|\Psi_-\rangle=0.
$$

Python finds a nonzero symmetric amplitude and zero antisymmetric amplitude at all four visible poles. Their absolute amplitudes are in native probe units. Pair spatial symmetry is associated with the physical spin singlet and triplet by the assumed fermionic antisymmetry. The Stage IX read neither derives that spin assignment nor identifies a physical charged current. [Existing Origin work probe](../../hadamard-null-cone-vortex-flywheel/closure-audit/flower-pair/REPORT.md)

## A pair interaction with the right symmetry and sign

A term \(W_P=\sum_{ab}B_{ab}D_a(1)D_b(2)\) is allowed under **simultaneous** tetrahedral operations when \(B\) is the scalar tensor. In contrast to the Stage VII scalar vertex, each \(D_a\) separately changes orbital symmetry. Its exchange element is \(K=d^\dagger B d\), so positive \(B\) raises the symmetric pair. A stable neutral oscillator statically eliminated from \(\frac12 X^{\mathsf T}A X-X^{\mathsf T}(D(1)+D(2))\), \(A>0\), gives \(B=-A^{-1}\) and the opposite ordering at this level. A viable native coupling needs the scalar-to-polar transition density and a repulsive kernel, or another explicitly derived interaction that yields the same sign and size.

The repository's conditional constrained Gauss energy does have the required sign. With a signed charge operator on each site and its usual two-particle lift, the cross term of the field energy gives \(q^2 L^+_{ij}\), where \(L^+\) is the diamond Laplacian pseudoinverse. Between the product orderings its exchange coefficient is

$$
K_{\rm Gauss}=q^2\,t^\dagger L^+t,\qquad t_i=\bar s_i p_i,\qquad\sum_i t_i=0.
$$

In graph occupation units this is strictly positive for a nonzero transition density on a connected graph. Separate one-particle densities are insufficient. The interaction acts on their **off-diagonal transition density**, which changes each electron's orbital symmetry while the whole term respects the physical spatial symmetry. To test the conditional kernel numerically, the verifier solves the two-sublattice diamond Poisson equation with the same four bonds and ordinary Coulomb normalization. For frozen, unscreened hydrogenic helium the splittings on the three grids are \(1.171833,\ 1.626581,\ 1.808398\,\mathrm{eV}\), approaching the independent continuum quadrature value \(1.858055\,\mathrm{eV}\). These calculations assume the conventional charge and orbitals. With the full correlated Coulomb Hamiltonian the earlier calculation gives \(0.254489\,\mathrm{eV}\), close to the \(0.253918\,\mathrm{eV}\) reference. [Conditional Gauss settlement](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md#7-static-gauss-settlement-on-the-existing-diamond-graph) · [Correlated calculation](TWO_ELECTRON_RADIATION.md)

The actionable native target is the two-particle kernel on transition densities such as \(\bar s p\). In a two-level effective representation it must give a positive exchange of about \(0.12696\,\mathrm{eV}\) after radial relaxation and correlation are folded in. Testing it without fitting requires a conserved charge amplitude, a physical energy scale, and the same kernel and current for helium and the two-electron oxygen ion. Rescaling the zero of the inherited scalar vertex cannot satisfy this target.

The [gauge and Gauss follow-up](GAUGE_GAUSS_MATCHING.md) derives a conserved source for a specified charge and shows that matching the transverse wave speed leaves the electrostatic strength free.

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
OPENBLAS_NUM_THREADS=1 python verify_native_helium_exchange.py
~~~

The script checks the quartic reduction in SymPy, reconstructs the Stage VII symmetry projector, compares the complete spectra of the paired orderings, verifies the Stage IX radiation selection rule and inverts the diamond Gauss kernel on three grids.
