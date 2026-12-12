# From static recruitment to an outgoing radiation channel

The existing matter model has three distinct pieces. The signed radial read supplies a candidate electric source. The surrounding neutral rings respond to the matter coherence. The bound-field capture specification requires a way to account for energy leaving a captured state. The next atomic test can combine the hydrogen dipole matrix element with the repository's transverse Maxwell sector and check the outgoing energy, while the scalar lattice response supplies a control. [Matter and charge](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md) · [Capture specification](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/BOUND_FIELD_CAPTURE.md)

## What charge reversal tests

In the published neutral ring energy the load is \(S_i=v_{Ai}v_{Ai}^\dagger+v_{Bi}v_{Bi}^\dagger\). Exchanging the two matter registers flips the signed source \(q=n_B-n_A\) and preserves \(S_i\). Thus the neutral-ring equation is identical for the two source signs at the same matter polarization. The ring can describe a neutral optical response. Electric binding and repulsion of a charged probe require the separate signed read. The graph Gauss model already gives an interaction proportional to the product of the two signed charges, once its source dictionary is assumed.

Also, a static Hamiltonian conserves the weight in any fixed spectral projector. The repository's capture specification already notes that a freely propagating state with zero bound projection cannot gain a bound component through static evolution alone. For radiative atomic capture, the outgoing field must take the incoming kinetic energy and the energy difference to the populated bound level. A simpler test of the same radiation channel is \(2p\to1s\) decay.

## An emission benchmark using the existing dipole calculation

For conventional reduced-mass hydrogen the previous benchmark gives \(E_{2p}-E_{1s}=10.198715\,\mathrm{eV}\) and a dipole length \(d/e=0.74493554\,a_\mu\), where \(a_\mu\) is the reduced-mass Bohr radius. Coupling that dipole to the ordinary vacuum Maxwell field gives the leading electric-dipole rate for one \(2p\) sublevel

$$A_{2p\to1s}=\frac{\omega^3|d|^2}{3\pi\varepsilon_0\hbar c^3},
\qquad \omega=\frac{E_{2p}-E_{1s}}{\hbar}.$$

Python gives \(6.26490306\times10^8\,\mathrm{s}^{-1}\), or a lifetime of \(1.596194\,\mathrm{ns}\). This is a target for the radiative coupling, using the conventional electron charge and hydrogen dipole. The calculation uses the leading electric-dipole approximation and omits fine and hyperfine corrections. [Dipole and polarization benchmark](ELECTRIC_WINDING.md)

A classical Maxwell test can start from an equal coherent superposition of \(1s\) and one real \(2p\) component. Its dipole expectation begins as \(d\cos(\omega t)\) for a fixed real \(d\). In the leading, weak-backreaction limit the cycle-averaged outgoing power is \(\omega^4|d|^2/(12\pi\varepsilon_0c^3)\). A pure stationary \(2p\) has zero oscillating dipole expectation. Predicting its spontaneous decay requires a quantized transverse channel or a derived fluctuation mechanism with the equivalent emission matrix element.

## Can the native scalar band supply the radiation channel?

The [spectral gravity study](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/SPECTRAL_GRAVITY_READ.md) already identifies a simple scalar ground band of the native 72-amplitude Flower lattice. In its inherited dimensionless first-order time convention, the branch has \(\Omega(k)=E(k)-E(0)=D|k|^2+O(|k|^4)\). Its local polar Origin amplitude is \(i\beta k+O(|k|^2)\), longitudinal to first order. The [EM07 study](https://github.com/fielddynamics/research/blob/main/research/em/paired-field-synthesis/studies/algebraic-exploration/tasks/EM07-vortex-recruitment-and-photons.md) already distinguishes this static scalar pole from the two free transverse Maxwell polarizations.

The new check extends that comparison to the local radiative spectral weight. Taylor expansion of the full Bloch eigenproblem gives a second-order local polar read of the form \(\gamma(k_yk_z,k_zk_x,k_xk_y)\), with opposite sign on the two lattice sites. These derivatives are evaluated from the eigenvalue equation and checked by independent small-momentum eigensolves. The leading magnitudes are

| Inherited contact kernel | \(D\) | \(|\beta|\) | \(|\gamma|\) |
| --- | ---: | ---: | ---: |
| Full | 0.12429467 | 0.02462432 | 0.02454375 |
| Filtered | 0.10509418 | 0.02253007 | 0.02253007 |

At a single site, define the band contribution to a probe's spectral weight by integrating its squared amplitude with \(\delta(\Omega-D|k|^2)\,d^3k\). The three-dimensional phase-space factor is \(k^2\) and the radial Jacobian contributes \(1/(2Dk)\). The total polar weight therefore scales as \(k^3\), or \(\Omega^{3/2}\). With the longitudinal component removed the first generic amplitude is quadratic, giving \(k^5\), or \(\Omega^{5/2}\). The angular average of the normalized squared transverse quadratic read is \(4/35\), so the leading transverse contribution survives the angular average. A coherent sum across the two sites cancels their opposite-sign quadratic term and is a different probe.

The Maxwell electric-dipole rate instead uses a linear dispersion, two transverse field modes, and electric amplitude squared proportional to frequency. Those give the \(\omega^3\) spectral factor in the emission rate. Thus the inherited scalar band with its local polar read cannot supply the leading Maxwell radiation spectrum in its native time convention. This test does not assume how a different band, a loaded nonlinear background, or an added coupling to Maxwell behaves.

## The hydrogen radiation calculation

The [follow-up calculation](HYDROGEN_RADIATION.md) derives the conserved current of the conventional hydrogen envelope, solves for its retarded field using the SST Maxwell sector, and verifies that transverse vacuum modes carry the lost excitation energy. The source fixes the target that a native charged mode would have to reproduce before applying the coupling to radiative capture from an incoming state.

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
python verify_radiative_channel.py
~~~

The script checks charge reversal in the published neutral ring generator, evaluates the conventional radiative benchmark, and calculates the lowest-band derivatives for both inherited Flower kernels.
