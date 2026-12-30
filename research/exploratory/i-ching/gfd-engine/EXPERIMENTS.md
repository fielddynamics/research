# GFD Field Lab v4 · Six experiments

**The strongest finding is a limit on what the current model can produce.** A symmetry of the periodic two-chamber Hamiltonian forbids an isolated pair of bands from splitting linearly in every spatial direction. A loop around the paired line still carries a geometric phase of π. These are compatible results. They distinguish a line of touching bands from a point with light-like dispersion.

## What was tested

The [engine](MODEL.md) retains 16 subchannels × 4 faces = 64 addresses per chamber. Each cell has two chambers plus four Field Origin amplitudes. We use the same 132-coordinate cell in a periodic lattice, an open 17-cell cluster or an isolated cell as specified below. The [resolved port](UNFOLDING.md) assumes shared-edge unfolding and constant amplitudes on the child patches. Uniform averaging provides a second coupling law. All reported numbers use dimensionless model units.

| Area | Measurement and control | What it establishes |
|---|---|---|
| [Effective mass](MASS.md) · 6 cases | The resolved band mass is 4.99379 at unit hopping. Uniform averaging gives 5.73406. Removing the lowest mode from the initial field leaves zero linear occupancy. With vacancy strength 2, the sampled peak is 0.00380672%. | Curvature depends on the coupling. Only a small fraction transfers during the sampled interval. Conservation excludes full capture for that input. |
| [Light](SPECTRAL.md) · 4 cases | The bottom band is quadratic near zero momentum. At (π/2, 0.36, 0) the resolved gap slopes are 0.494, 0 and 0.159. All 264 bands were screened at 29 momenta per law. | The observed crossing has a tangent direction with zero splitting. A symmetry argument covers all isolated doublets. Higher multiplicities elsewhere remain open. |
| [Spin and topology](SPECTRAL.md) · 2 cases | The linked loop gives π and the offset loop gives zero. Two lattice half-turns give +I. A sublattice offset of 0.01 changes the phase to 0.299π on the resolved radius-0.05 loop. | There is a geometric sign change under transport. The tested physical rotation lacks the spin-½ sign. |
| [Gravity probe](PROBE.md) · 4 cases | Isolating the weak probe cancels the linear signal. With vacancy strength 1, the near-source centroid acceleration at time 1 changes from −0.002765 to +0.001047 when the phase changes by π/2. | The response depends on coherence. Two source sites with different coordination cannot identify a distance law. |
| [Electromagnetism](FIELDS.md) · 3 cases | Joint changes of site and link phases preserve the signal to within 10⁻¹⁴. Imposing ±π/2 on one link gives initial currents ±0.5. Independently differentiating energy recovers the bond current. | The extended hopping law has static gauge covariance. Link phases are supplied externally. Dynamical fields and backreaction remain open. |
| [Closure and TIME](FIELDS.md) · 4 cases | Both laws recover the parent Hamiltonian at all 25 couplings tested. Up to 78.49% of power enters unresolved child detail. At ω = 0 and depth 11, γΔτ is 0.69249 for kicks scaled by 1/2 and 1.09860 for 1/3. | Projection matches the initial derivative. Later evolution needs extra information. The kick sequence sets the logarithm. The unstable signed orbit is prepared. |

## How to interpret the measurements

The physical input differs across experiments. The dispersion and rotation tests use the linear lattice alone. The occupancy and gravity tests add the optional contact energy. The flux test prescribes a link field. The clock test prepares an opposite signed background and applies a sequence of initial kicks in separate trials. No experiment calibrates a mass, light speed, charge, force or clock against external observations. The binary and Walsh address maps organize the basis. They do not determine a physical time unit.

The six most informative controls are **Orthogonal input**, **Resolved · crossing**, **Resolved · Berry phase**, **Near source · √3**, **Gauge change vs state change** and **TIME clock · ω = 0**. In the last case compare both kick sequences on the same axes. In the source experiment the graph shows displacement and the cards report instantaneous acceleration. The two displacements can have the same sign even when their second derivatives differ.

## Validation

Run `python verify.py` from the source folder for the local tests. Add `--research /path/to/research --browser` for comparison against the trusted fielddynamics/research checkout e686fec and both headless browser suites. See [installation and CLI instructions](README.md) and [the release log](verification.txt). The default verifier re-evaluates the spectral data before comparing with the packaged scans.

* The mass check uses a second Hamiltonian construction, dense eigensolves and DOP853 time evolution. The gravity check separately evolves the infinitesimal perturbation and compares its differentiated centroid with the finite probe.
* The spectral check verifies the cell and port blocks, symmetry relations, a known three-direction cone, offset loops and phase conventions. The rotation control includes a spinor with the expected minus sign.
* The link tests check local continuity, edge reversal, phase periodicity and energy slopes. The recursion tests check the full compressed matrix. The clock tests compare reduced and full dynamics at a crossing, repeat a calculation at half step, and compare with earlier GFD64 timings.
* The browser test exercises the 23 cases, sample inspection, cancellation, narrow screens and session isolation. It checks exports against Node on representative mass and probe cases. CSV contains the plotted scales. JSON includes the setup and interpretation. These checks validate implementations against the stated models.

## Which experiment would change our understanding most?

**Test the interface with an independent measurement.** The earlier GFD Lattice Measurements study showed that matching a long-wave spreading rate leaves two plausible interface laws. Calibrate only that rate, lock it, then test an opposite signed input on a fresh pair. At time 1 and the reference resolved rate, the predicted receiving powers are 3.51281% for the resolved interface and zero for uniform averaging. Repeat on every port and quantify preparation error, losses and timing. Existing engine benchmarks can reproduce the predictions. Distinguishing them in nature requires an independently realized system.

Within the simulation, the next priority is to retain child detail or its memory and predict the full trajectory of a held-out input without fitting it. For the clock, require one unforced trajectory to form the signed state and produce repeated crossings. For the gravity probe, use multiple radii at matched coordination, larger boundaries and independent phase controls before fitting a distance exponent.
