# Hydrogen transition current and the SST Maxwell radiation channel

The hydrogen \(1s/2p_z\) transition gives a conserved source with a known spatial profile. Coupling it to the SST Maxwell sector gives the Lyman-\(\alpha\) line at \(10.19871545\,\mathrm{eV}\), a transverse \(\sin^2\theta\) radiation pattern, and an outgoing power of \(2.55920\times10^{-10}\,\mathrm W\) for equal coherence. In a quantized transverse-mode calculation, an initially pure \(2p_z\) transfers its energy to photons on the \(1.5962\,\mathrm{ns}\) lifetime scale. The input is the conventional reduced-mass Coulomb envelope and charge. This establishes an emission benchmark for a native charged mode when one is available. [SST Maxwell action](https://github.com/fielddynamics/research/blob/main/research/em/maxwell-from-the-sst-action/README.md) · [Native scalar-band control](RADIATIVE_CHANNEL.md)

## The transition supplies a conserved current

Use a fixed source centre and the reduced mass \(\mu=m_em_p/(m_e+m_p)\). Write \(a_\mu=\hbar^2/(\mu\kappa)\) and \(\kappa=e^2/(4\pi\epsilon_0)\). In dimensionless coordinates \(\mathbf x=\mathbf r/a_\mu\), \(r=|\mathbf x|\) and \(z=x_z\), the normalized real envelopes are

$$
g=\frac{e^{-r}}{\sqrt{\pi}},\qquad p=\frac{ze^{-r/2}}{4\sqrt{2\pi}},\qquad
\omega_0=\frac{3\hbar}{8\mu a_\mu^2}.
$$

For the equal superposition, omit the common \(1s\) time phase and write the state as \(a_\mu^{-3/2}(g+p e^{-i\omega_0t})/\sqrt{2}\). With physical fields defined by the real part of phasors times \(e^{-i\omega_0t}\), the oscillating source is

$$
\rho_\omega=q a_\mu^{-3}gp,\qquad
\mathbf J_\omega=\frac{iq\hbar}{2\mu a_\mu^4}(p\nabla_{\mathbf x}g-g\nabla_{\mathbf x}p),
\qquad q=-e.
$$

The Coulomb eigenvalue equations give \(\Delta_{\mathbf x} g=(1-2/r)g\) and \(\Delta_{\mathbf x}p=(1/4-2/r)p\). Thus

$$
p\Delta_{\mathbf x}g-g\Delta_{\mathbf x}p=\frac34 gp,\qquad
\nabla_{\mathbf r}\cdot\mathbf J_\omega=i\omega_0\rho_\omega.
$$

The density phasor integrates to zero by odd parity. The total electron charge stays \(q\), and including the fixed proton gives total charge zero. The continuity identity makes the coupling \(\int(\mathbf J\cdot\mathbf A-\rho\phi)\,d^3\mathbf r\,dt\) gauge invariant up to a boundary term.

## Transverse projection gives the entire finite-wavelength form factor

Set \(a=3/2\) and \(C=1/(4\sqrt2\pi)\). The dimensionless current profile has the decomposition

$$
p\nabla g-g\nabla p
=-Ce^{-ar}\left(\hat{\mathbf z}+\tfrac12 z\hat{\mathbf r}\right)
=-C\left(1+\frac{1}{2a}\right)e^{-ar}\hat{\mathbf z}
+\frac{C}{2a}\nabla(ze^{-ar}).
$$

For a wave vector \(k\hat{\mathbf n}\), the transverse projector \(\Pi_T=I-\hat{\mathbf n}\hat{\mathbf n}^{\mathsf T}\) kills the Fourier transform of the gradient. Using \(\int e^{-ar}e^{-i\mathbf K\cdot\mathbf x}\,d^3\mathbf x=8\pi a/(a^2+|\mathbf K|^2)^2\), the physical transverse current is

$$
\widetilde{\mathbf J}_T(k\hat{\mathbf n})=-i\omega_0 d\,F(ka_\mu)\Pi_T\hat{\mathbf z},
\qquad d=q a_\mu\frac{256}{243\sqrt2},
\qquad F(K)=\left(1+\frac{K^2}{a^2}\right)^{-2}.
$$

Here \(d\) is the signed dipole matrix element. At \(k=\omega_0/c\), one has \(ka_\mu=3\alpha_{\rm fs}/8\), where \(\alpha_{\rm fs}\) is the fine-structure constant. The finite size of the source therefore multiplies on-shell power by exactly

$$
F(\omega_0a_\mu/c)^2
=\left[1+\left(\frac{\alpha_{\rm fs}}4\right)^2\right]^{-4}
=0.9999866873.
$$

This is a 13.3 parts per million decrease within the fixed-centre, nonrelativistic envelope model. A precision line calculation would also require centre-of-mass recoil, the finite-momentum proton current, and relativistic and radiative atomic effects.

## The retarded field carries power to infinity

For the homogeneous SST Maxwell sector, write the local dressing \(s=\exp(-2\Phi/c^2)\). The permittivity and permeability are \(\epsilon=\epsilon_0s\) and \(\mu_{\rm em}=\mu_0/s\). Thus the wave speed is \(c\) and the impedance is \(Z=Z_0/s\). At large observation radius \(R\), the outgoing phasors are

$$
\mathbf E_\omega=\frac{i\omega_0\mu_{\rm em}e^{ikR}}{4\pi R}\widetilde{\mathbf J}_T(k\hat{\mathbf n}),
\qquad \mathbf B_\omega=\frac{\hat{\mathbf n}\times\mathbf E_\omega}{c}.
$$

The time-averaged Poynting flux is \(|\mathbf E_\omega|^2/(2Z)\). With \(\theta\) measured from the \(2p_z\) axis, this gives

$$
\frac{dP}{d\Omega}=\frac{\omega_0^4|d|^2F^2}{32\pi^2\epsilon c^3}\sin^2\theta,\qquad
P_{\rm coh}=\frac{\omega_0^4|d|^2F^2}{12\pi\epsilon c^3}.
$$

Radiation peaks in the equatorial plane and vanishes on the axis. At fixed source the power scales as \(1/s\). The numerical hydrogen values use \(s=1\). The fixed-source scaling isolates propagation and does not compute changes to the bound state on a different background. The prepared coherence calculation gives the initial power in the weak-backreaction approximation.

## Pure \(2p\) decay transfers energy into transverse vacuum modes

A pure \(2p_z\) state has zero electric dipole expectation by parity. Spontaneous emission couples the transition current to the transverse field matrix element between the vacuum and a one-photon state. In a homogeneous medium, the single-mode vector potential contributes \(\sqrt{\hbar/(2\epsilon\omega V)}\), with \(V\) the normalization volume. The sum over the two transverse polarizations gives \(|\Pi_T\hat{\mathbf z}|^2=\sin^2\theta\). Integrating the mode density \(V\omega^2d\omega\,d\Omega/(2\pi c)^3\) gives the on-shell rate

$$
A=\frac{\omega_0^3|d|^2 F(\omega_0a_\mu/c)^2}{3\pi\epsilon\hbar c^3},
\qquad P_{\rm coh}=\frac{\hbar\omega_0 A}{4}.
$$

To follow the energy after emission begins, restrict the velocity-gauge interaction to one excitation, retain the near-resonant rotating-wave term, and discretize the transverse continuum over a narrow band around \(\omega_0\). For a fixed transition current, the off-resonance mode weight within this band is proportional to \(\omega F(\omega a_\mu/c)^2\). The factor of \(\omega\) comes from the mode density \(\omega^2\) and the vector potential normalization \(1/\omega\) in the squared coupling.

Let \(u_j=(\omega_j-\omega_0)/A\) and use \(At\) as the time coordinate. With the carrier subtracted, the excited atom has diagonal entry zero, each one-photon mode has diagonal entry \(u_j\), and the atom couples to mode \(j\) with dimensionless real strength

$$
g_j^2=\frac{\delta u}{2\pi}\frac{\omega_j}{\omega_0}
\left[\frac{F(\omega_j a_\mu/c)}{F(\omega_0a_\mu/c)}\right]^2.
$$

If \(b_e\) is the excited amplitude and \(b_j\) the photon amplitudes, the Hermitian evolution preserves \(|b_e|^2+\sum_j|b_j|^2=1\). Its physical energy in units of \(\hbar\omega_0\) is

$$
\frac{E_{\rm tot}}{\hbar\omega_0}
=\underbrace{|b_e|^2}_{\text{atom}}
+\underbrace{\sum_j\frac{\omega_j}{\omega_0}|b_j|^2}_{\text{field}}
+\underbrace{\frac{2A}{\omega_0}\operatorname{Re}\!\left(b_e^*\sum_j g_jb_j\right)}_{\text{interaction}}=1.
$$

The initial condition is \(b_e=1\), \(b_j=0\). The calculation uses no fitted lifetime. Widening the frequency window from \(\pm40 A\) to \(\pm120 A\) reduces the maximum deviation from \(e^{-At}\) over the first four lifetimes from \(0.0205\) to \(0.0071\) in survival probability. Halving the frequency spacing in the wider band changes the populations by less than \(2\times10^{-5}\). At four lifetimes the field carries \(98.18\%\) of the initial transition energy. The relative energy residual was below \(2\times10^{-13}\) in all three runs, and the smaller rotating-frame energy is checked separately. The finite band and rotating-wave restriction define the modeled timescale and exclude a precision QED line profile.

## Transfer from hydrogen to oxygen

For an ion with one electron and nuclear charge \(Ze\), replace \(\kappa\) by \(Z\kappa\) and use that isotope's reduced mass \(\mu_Z\). Describing the envelopes in units \(a_Z=\hbar^2/(\mu_Z Z\kappa)\) gives the same dimensionless current and transverse transform. Then \(\omega_Z\propto\mu_Z Z^2\), \(d_Z\propto1/(\mu_Z Z)\), and \(k_Za_Z=3Z\alpha_{\rm fs}/8\). Within the fixed-centre source model this gives

$$
A_Z\propto\mu_Z Z^4\left[1+\left(\frac{Z\alpha_{\rm fs}}{4}\right)^2\right]^{-4}.
$$

The table compares the calculation with NIST ASD reference levels. Each reference wavelength is computed from the energy centroid \((E_{1/2}+2E_{3/2})/3\) of the \(2p\) doublet above \(1s\), since the nonrelativistic model has a single \(2p\) level. All eight wavelengths agree within \(0.087\%\) without a fit. The lifetimes are leading model values. [NIST Atomic Spectra Database](https://physics.nist.gov/PhysRefData/ASD/levels_form.html) · [NIST isotope masses](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl)

| Spectrum | Coulomb wavelength (nm) | NIST centroid (nm) | Model lifetime (ps) |
| --- | ---: | ---: | ---: |
| H I | 121.568446 | 121.567004 | 1596.215 |
| He II | 30.379733 | 30.378221 | 99.727 |
| Li III | 13.501308 | 13.499756 | 19.699 |
| Be IV | 7.594354 | 7.592774 | 6.233 |
| B V | 4.860333 | 4.858731 | 2.554 |
| C VI | 3.375217 | 3.373597 | 1.232 |
| N VII | 2.479735 | 2.478101 | 0.665 |
| O VIII | 1.898538 | 1.896891 | 0.390 |

For neutral atoms, the Maxwell part still applies once the source comes from the interacting electronic states. In the nonrelativistic many-electron Hamiltonian the Coulomb potentials, including electron repulsion, commute with the local charge density operator. The kinetic term generates its divergence current, so the transition identity \(\nabla\cdot\mathbf J_{ge}=i\omega_{eg}\rho_{ge}\) holds with the sum over electron currents. In the electric-dipole limit the radiating matrix element is \(-e\langle g|\sum_i\mathbf r_i|e\rangle\). The energies and transition currents now depend on antisymmetry, screening and electron correlation.

The neutral helium ground-state singlet resonance \(1s2p\,{}^1P^{\rm o}_1\to 1s^2\,{}^1S_0\) is at \(58.433436\,\mathrm{nm}\). A correlated two-electron calculation tests its wavelength, rate and triplet counterpart and transfers the calculation to the two-electron ion O VII. Neutral oxygen has a ground-state resonance near \(130.2168\,\mathrm{nm}\) involving \(2p^4\) and \(2p^3 3s\) configurations. [Two-electron calculation](TWO_ELECTRON_RADIATION.md) · [NIST neutral helium lines](https://physics.nist.gov/PhysRefData/Handbook/Tables/heliumtable3.htm) · [NIST neutral oxygen lines](https://physics.nist.gov/PhysRefData/Handbook/Tables/oxygentable3.htm)

## What the native electron model has to match

The benchmark gives a charge continuity identity, a signed transition dipole, a transverse current form factor and a photon energy balance. The existing native work supplies orbital angular readouts and the signed radial matter read. To connect them to this calculation, a native charged Hamiltonian needs a conserved total charge and a local flux satisfying its continuity equation. The \(1s/2p\) transition matrix elements must then obey the same continuity identity and agree with the transverse on-shell amplitude using an independently fixed charge and length scale. The neutral optical ring and the lowest Flower scalar band already provide controls for this test. With a verified current, the bound-free matrix element could be tested by comparing radiative capture with inverse photoionization. [Electric winding and native charge](ELECTRIC_WINDING.md) · [Neutral rings and the scalar radiation channel](RADIATIVE_CHANNEL.md)

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
OPENBLAS_NUM_THREADS=1 python verify_hydrogen_radiation.py
~~~

The script checks the normalized wavefunctions, continuity and transform in SymPy, then performs independent current quadrature, Poynting sphere integration at two radii and three dressings, and unitary time evolution with frequency-window and spacing checks. It also compares the one-electron series from H I through O VIII with NIST level centroids.
