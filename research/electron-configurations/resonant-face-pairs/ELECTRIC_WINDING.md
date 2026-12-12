# Electric binding, dipole excitation, and orbital winding

The vortex picture suggests two tests. The electric field establishes where an electron can bind, and the relative phase of an electric drive can select whether the excited orbital carries circulation. Hydrogen separates those two effects cleanly. This document uses the conventional hydrogen Hamiltonian as a benchmark for the proposed field-object picture. [Repository hydrogen recruitment model](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-hydrogen-recruitment/README.md)

## Static binding and time-dependent excitation

In the relative coordinate of the proton and electron, let \(\mu=m_em_p/(m_e+m_p)\). The leading hydrogen Hamiltonian is

$$
H_0=-\frac{\hbar^2}{2\mu}\nabla^2-\frac{e^2}{4\pi\varepsilon_0r}.
$$

The second term is the proton's attractive electric potential energy. The electron contributes to the atom's gravitational mass-energy. For the electron–proton pair the Newtonian force divided by the electric force is

$$
\frac{Gm_em_p}{e^2/(4\pi\varepsilon_0)}=4.41\times10^{-40}.
$$

A gravity-field description of the electron therefore needs an electric coupling of the strength in \(H_0\) to explain binding. The repository's hydrogen recruitment model imposes the Coulomb source and derives a conditional continuum limit from its lattice. The signed charge and total energy are separate reads in the existing matter study. [Matter, vortex response and charge](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md)

The stationary hydrogen \(1s\) state has a radial probability density and zero orbital probability current. A static Coulomb field supplies the bound eigenstates. A time-dependent electric field can transfer population between them. For a nearly uniform applied field in electric-dipole approximation the perturbation is \(H'(t)=e\,\mathbf E(t)\cdot\mathbf r\), using \(\mathbf r\) pointing from the proton to the electron. An excited \(2p\) state can emit light on decay. A neutral ground-state atom has zero net electric monopole at long distance; its near field and induced polarization still affect its surroundings.

## The hydrogen windings selected by light

In reduced-mass Bohr units the radial functions are \(R_{10}=2e^{-r}\) and \(R_{21}=r e^{-r/2}/(2\sqrt6)\). The normalized real \(p\) angular basis is \(\sqrt{3/(4\pi)}\,(X,Y,Z)\) on the unit sphere. The dipole matrix between \(1s\) and this basis factorizes into one radial integral and the spherical second moment \(\langle X_iX_j\rangle=\delta_{ij}/3\):

$$
\langle 2p_i|r_j|1s\rangle
=\frac{\delta_{ij}}{\sqrt3}\int_0^\infty r^3R_{21}(r)R_{10}(r)\,dr
=\delta_{ij}\frac{256}{243\sqrt2}.
$$

The vector of \(2p\) amplitudes is thus aligned with the complex polarization of the resonant electric drive, up to a common scalar. A \(z\)-polarized drive gives \(p_z\), which has \(m=0\) and zero azimuthal current. The two circular polarizations give \((p_x\pm ip_y)/\sqrt2\), with phase \(e^{\pm i\phi}\) and \(m=\pm1\). These two states have identical densities and opposite orbital probability currents. With the applied field off and vanishing vector potential, the probability-current velocity around a loop linking the node is \((\hbar/\mu)\nabla\arg\psi\), so its circulation is \(\pm 2\pi\hbar/\mu\). This describes orbital winding in the relative coordinate. A scalar polar drive from \(1s\) to \(2s\) has a zero dipole matrix element by angular parity, even though the nonrelativistic \(2s\) and \(2p\) energies coincide.

| Quantity | Conventional reduced-mass hydrogen value |
| --- | ---: |
| \(1s\) to \(2p\) transition energy | \(10.198715\) eV |
| Corresponding vacuum wavelength | \(121.568446\) nm |
| Dipole length between \(1s\) and a matching \(2p\) polarization | \(0.74493554\) reduced-mass Bohr radii |
| Oscillator strength summed over the \(2p\) multiplet | \(8192/19683\approx0.41619672\) |

These are leading Coulomb benchmarks. The experimental Lyman-alpha line includes fine structure and other small corrections. [NIST hydrogen lines](https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable3.htm)

## What the tetrahedral read can see

Let \(N\) have the four tetrahedral sign vectors as its rows. The same angular \(p\) amplitudes \(b\) feed the normalized four-direction read \(q=Nb/2\), with \(N^\mathsf{T}N=4I\). For the three unit inputs \(e_z,(e_x+i e_y)/\sqrt2,(e_x-i e_y)/\sqrt2\), **each of the four sampled intensities is exactly \(1/4\) in all three cases**. Nevertheless their phase records have axial reads

$$-i\,\bar b\times b=0,\quad +e_z,\quad -e_z.$$

Thus the read needs relative phase in order to distinguish a standing \(p\) pattern from either winding direction. The imaginary face-pair coherence flips sign with optical handedness. That is the same polar-to-axial algebra used in the repository's paired-field study. [EM and TIME-face readout](https://github.com/fielddynamics/research/blob/main/research/em/paired-field-synthesis/studies/paired-face-dynamics/EM_AND_TIME_FACE.md)

Python also checks that the inherited Stage IX polar Origin resolvent is a scalar times the identity at three complex dimensionless probe frequencies, preserving the distinction between these three states. This verifies the polarization readout in the native port. A physical identification needs the electron Hamiltonian to determine the charge source, the coupling of \(\mathbf E\) to that port, and the conversion of its poles to eV. [Conserved-charge research](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md)

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
python verify_electric_winding.py
~~~

The script verifies the normalized hydrogen integrals, the exact dipole strength, the orbital winding eigenvalues, the equal-intensity tetrahedral samples and the inherited polar response. An independent numerical radial integration checks the dipole length.
