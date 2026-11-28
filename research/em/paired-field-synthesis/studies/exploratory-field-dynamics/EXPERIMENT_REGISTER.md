# Individual experiment register

Each entry identifies the question, method, observations and interpretation. All numerical findings refer to the model and sampled domain; a pass certifies the experiment, not its scientific outcome. All quantities are dimensionless. [Sources](SOURCES.md) · [Quality checks](QUALITY.md).

## I. Native spectrum

### E01 · Eigenvalue atlas

What distinct frequencies and degeneracies exist before external coupling?

**Method.** Diagonalize the symmetric 36×36 matrix; cluster at 10⁻⁸.

**Observed.** 14 distinct energies; degeneracies include fivefold levels at 0 and 2.

**Interpretation.** A native mode atlas, not a match to a coupling-polynomial count.

[Python implementation](test_native_spectra.py#L7) · [Raw observations](results/E01.csv) (14 rows).

### E02 · Chamber parity atlas

Resolve the native spectrum into even/odd parity by the exact chamber interchange.

**Method.** Swap matched opposite ports; apply +1 to scalar and −1 to directional Origin coordinates. Restrict the parity operator to each eigenspace.

**Observed.** Even and odd support is separated in most levels; E=2 has three even and two odd modes.

**Interpretation.** The parity decomposition refines the energy atlas.

[Python implementation](test_native_spectra.py#L16) · [Raw observations](results/E02.csv) (14 rows).

### E03 · Origin spectral weight

Where do scalar and directional Origin coordinates have spectral support?

**Method.** Take traces of the eigenspace projector on the four Origin coordinates.

**Observed.** Scalar support occurs at three eigenenergies; directional support at four triply degenerate energies.

**Interpretation.** The scalar and directional spectral channels are distinct in the inherited isolated cell.

[Python implementation](test_native_spectra.py#L25) · [Raw observations](results/E03.csv) (14 rows).

### E04 · Tile localization

Measure projector-diagonal concentration, not arbitrary degenerate eigenvectors.

**Method.** Normalize each projector diagonal by multiplicity; aggregate over Origin, inner and outer tiles.

**Observed.** The E=0 and E=2 levels are Origin-dark; compare effective site counts in the CSV.

**Interpretation.** Projector participation avoids basis-dependent localization claims.

[Python implementation](test_native_spectra.py#L33) · [Raw observations](results/E04.csv) (14 rows).

### E05 · Port spectral channels

Map spectral strength for three distinct local interface launch shapes.

**Method.** Launch normalized filtered, lateral-contrast and base vectors on one port; project onto each energy group.

**Observed.** The E=2 group carries 31.25% of the lateral-contrast launch, but essentially none of the base or filtered launches.

**Interpretation.** Port preparation strongly selects spectral content.

[Python implementation](test_native_spectra.py#L44) · [Raw observations](results/E05.csv) (14 rows).

### E06 · Origin return spectrum

Map coherent scalar and vector return probability over 40 native time units.

**Method.** Evolve scalar and directional unit impulses over 40 units, 801 time points.

**Observed.** The two return histories differ; full temporal values are retained.

**Interpretation.** Interference between supported energy levels produces different return patterns.

[Python implementation](test_native_spectra.py#L53) · [Raw observations](results/E06.csv) (801 rows).

### E07 · Base to origin conversion

Explore scalar/directional conversion from a central triangular tile impulse.

**Method.** Evolve an inner tile impulse for 20 units at 0.05 intervals; measure four Origin coordinates and inner tiles.

**Observed.** The initial inner tile can populate scalar and directional Origin coordinates.

**Interpretation.** This is amplitude transfer, not a derived physical field source.

[Python implementation](test_native_spectra.py#L59) · [Raw observations](results/E07.csv) (401 rows).

### E08 · Phase resolved origin chirality

Vary the phase between two orthogonal Origin coordinates; measure axial read.

**Method.** Launch two directional coordinates with equal magnitudes and 17 relative phases; observe 301 samples over 15 units.

**Observed.** Peak axial magnitude ranges from numerical zero to 1 while mean directional power is approximately 0.31273.

**Interpretation.** Relative phase selects axial response without increasing initial norm.

[Python implementation](test_native_spectra.py#L65) · [Raw observations](results/E08.csv) (17 rows).

### E09 · Spectral visibility tradeoff

Compare full and filtered observable weights across every energy eigenspace.

**Method.** Use full 32 port rows and eight normalized filtered rows; project every energy eigenspace.

**Observed.** The two fivefold E=0,2 eigenspaces have zero filtered rank.

**Interpretation.** Reproduces the earlier dark-mode result and maps the visible spectrum around it.

[Python implementation](test_native_spectra.py#L75) · [Raw observations](results/E09.csv) (14 rows).

### E10 · Spectral projector transport

For each eigenspace measure projected coupling between opposite full ports.

**Method.** Compute F₀ᵀ P_E F₄ and F₀ᵀ P_E F₁; measure squared Frobenius norms and ranks.

**Observed.** At E=2 the opposite/adjacent strengths are 0.0078125 and 0.0390625.

**Interpretation.** Local spectral transport can prefer particular port pairs; this is not a dynamical scattering probability.

[Python implementation](test_native_spectra.py#L81) · [Raw observations](results/E10.csv) (14 rows).

## II. Neighbourhood

### E11 · Single neighbour launch

Track where the initial excitation travels in the central and four adjacent cells.

**Method.** Single base-port launch into one leaf; compare both overlaps over 24 units, 481 samples.

**Observed.** Peak central norm is about 0.5881 (full), 0.5637 (filtered); unexcited leaves receive some norm.

**Interpretation.** Excitation spreads through the finite open star.

[Python implementation](test_neighbourhood.py#L19) · [Raw observations](results/E11.csv) (962 rows).

### E12 · Neighbour phase interference

Scan two-neighbour relative phase, at fixed initial norm, in both interfaces.

**Method.** Scan 17 relative phases between two equal neighbours at fixed total norm.

**Observed.** Full model peak scalar is about 0.1426 at zero phase and vanishes at π; directional power peaks near 0.1993.

**Interpretation.** Phase reorganizes the response, rather than simply increasing its magnitude.

[Python implementation](test_neighbourhood.py#L28) · [Raw observations](results/E12.csv) (34 rows).

### E13 · Coherent neighbour count

Compare one to four in-phase neighbours with identical total launch power.

**Method.** Activate 1–4 equally phased leaves, normalizing total input norm to 1.

**Observed.** Full-model peak scalar increases from 0.0713 to 0.2851; vector peak falls from 0.1495 to numerical zero.

**Interpretation.** Neighbour coherence selects the scalar channel; count alone is not loading.

[Python implementation](test_neighbourhood.py#L37) · [Raw observations](results/E13.csv) (8 rows).

### E14 · Four face walsh launches

Launch each face sign pattern and observe scalar, directional and axial conversion.

**Method.** Use the four sign rows of H4 as the four-leaf phase patterns.

**Observed.** Common launch gives scalar peak 0.2851; each contrast gives directional peak 0.1993 and negligible scalar power (full).

**Interpretation.** This is an observed common/contrast selection in the coupled graph, not an imposed physical read.

[Python implementation](test_neighbourhood.py#L42) · [Raw observations](results/E14.csv) (8 rows).

### E15 · Chiral neighbour phases

Sweep a travelling phase around the four labelled neighbours; order is a trial.

**Method.** Sweep four-leaf phase step −π…π (17 points) in the chosen label order.

**Observed.** At ±π/2 full-model axial peak is 0.1993 and scalar power is negligible.

**Interpretation.** Quadrature selects axial circulation read; the ordering is illustrative, not a physical loop.

[Python implementation](test_neighbourhood.py#L48) · [Raw observations](results/E15.csv) (34 rows).

### E16 · Port shape dependence

Vary the injected lateral/base mixture without changing native hopping.

**Method.** Mix base and antisymmetric lateral tile with 13 angles from 0 to π.

**Observed.** At π/2 the filtered link shows essentially no central transfer; the full link still transfers.

**Interpretation.** Extends short-time interface discrimination to a finite evolution and continuous launch family.

[Python implementation](test_neighbourhood.py#L57) · [Raw observations](results/E16.csv) (26 rows).

### E17 · Interface strength response

Sensitivity scan of the open-patch bond multiplier, not a physical fit.

**Method.** Multiply all four links by 0,.125,.25,.5,1,2,4; single base launch.

**Observed.** Zero coupling gives zero transfer; filtered peak central norm reaches 0.723 at multiplier 4.

**Interpretation.** Sensitivity only: the multiplier is not a fitted physical parameter.

[Python implementation](test_neighbourhood.py#L67) · [Raw observations](results/E17.csv) (14 rows).

### E18 · Central to neighbour recruitment

Compare scalar, directional and chiral Origin launches into the adjacent cells.

**Method.** Launch scalar, one directional or quadrature directional state at the central Origin; record four leaf occupancies.

**Observed.** Total recruited norm reaches about 0.882 in the scan; chosen symmetric launches keep leaf spread near numerical zero.

**Interpretation.** A finite-patch redistribution result; no radial continuum claim.

[Python implementation](test_neighbourhood.py#L72) · [Raw observations](results/E18.csv) (2,886 rows).

### E19 · Star resonance splitting

Map the finite star's resonances and central weight under both inherited links.

**Method.** Diagonalize each 180×180 star and trace projectors onto central cell and Origin.

**Observed.** 58 distinct groups full, 45 filtered; largest sampled degeneracies 12 and 25.

**Interpretation.** Changing the overlap changes the collective spectrum.

[Python implementation](test_neighbourhood.py#L82) · [Raw observations](results/E19.csv) (103 rows).

### E20 · Phase disorder ensemble

Compare random coherent neighbourhood phases against the in-phase launch.

**Method.** 40 seeded uniform-phase quadruples plus common phase; compare coherence |mean exp(iφ)|² to output.

**Observed.** In this symmetric launch family scalar peak tracks coherence, directional peak anticorrelates; axial peak varies.

**Interpretation.** An empirical symmetry relation worth deriving, not evidence of a universal phase law.

[Python implementation](test_neighbourhood.py#L91) · [Raw observations](results/E20.csv) (82 rows).

## III. Nonlinear vortex

### E21 · Stationary branch landscape

Survey branch load, frequency, circulation and reduced stability across gain.

**Method.** Scan gain g=0.12…1.82; use the inherited top reduced branch, verify stationary residual for positive norm.

**Observed.** Candidate norm is negative through g=0.32; positive branch at 0.37. Reduced growth indicator changes sign between 0.82 and 0.87.

**Interpretation.** No physical state on that candidate branch when norm is negative; reduced stability is not full nonlinear stability.

[Python implementation](test_nonlinear_vortex.py#L49) · [Raw observations](results/E21.csv) (35 rows).

### E22 · Inventory amplitude landscape

Load one existing TetB inner tile over a range of trial amplitudes.

**Method.** Add real amplitude 0…0.75 to one inner TetB tile; refine 0.05…0.10 in 0.005 increments. Repeat after rescaling to the original norm.

**Observed.** At 0.050 the gain stays positive, min fidelity ≈0.996; at 0.055 it reaches −1.46 and min fidelity ≈0.73 in both protocols.

**Interpretation.** Sharp finite-window crossover survives fixed-norm control; not yet a bifurcation theorem or physical threshold.

[Python implementation](test_nonlinear_vortex.py#L64) · [Raw observations](results/E22.csv) (50 rows).

### E23 · Inventory phase landscape

At fixed injected amplitude, measure sensitivity to phase relative to the vortex.

**Method.** Add amplitude 0.25 at 17 phases on the same tile; integrate 12 units.

**Observed.** Mean moment spans 0.0213…0.0334; initial total norm spans 1.034…1.091.

**Interpretation.** Relative phase matters; fixed added amplitude does not hold total norm or energy fixed.

[Python implementation](test_nonlinear_vortex.py#L78) · [Raw observations](results/E23.csv) (17 rows).

### E24 · Chamber loading comparison

Compare loading corresponding TetA and TetB tiles, with no assumed asymmetry.

**Method.** Add 0.25 to each corresponding inner tile in each chamber separately.

**Observed.** Corresponding A/B cases have matching recorded summaries to numerical accuracy.

**Interpretation.** No intrinsic chamber asymmetry was found by this symmetric trial.

[Python implementation](test_nonlinear_vortex.py#L83) · [Raw observations](results/E24.csv) (8 rows).

### E25 · Peripheral and inner loading

Compare an existing lateral tile, central tile and point coordinate perturbation.

**Method.** Inject 0.25 at lateral, inner or point coordinate for four relative phases.

**Observed.** Peak point occupancy across cases spans 0.00150…0.0625.

**Interpretation.** Which existing coordinate is loaded matters.

[Python implementation](test_nonlinear_vortex.py#L91) · [Raw observations](results/E25.csv) (12 rows).

### E26 · Collective load patterns

Hold added amplitude norm fixed while spreading a trial load across TetB sites.

**Method.** Spread added norm 0.3² across 1…4 inner B tiles with phase steps 0,π/2,π.

**Observed.** Peak point occupancy spans numerical zero to 0.0423.

**Interpretation.** Load shape can be more informative than site count; total combined norm is not fixed.

[Python implementation](test_nonlinear_vortex.py#L99) · [Raw observations](results/E26.csv) (12 rows).

### E27 · Nonlinear gain sensitivity

Scan the inherited gain family's parameter t, holding the same loaded state.

**Method.** Use identical loaded state and inherited t values .25,.5,1,2,4.

**Observed.** Mean moment spans 0.0184…0.0701; gain span increases from 2.276 to 4.846.

**Interpretation.** Model parameter sensitivity, not a determination of t.

[Python implementation](test_nonlinear_vortex.py#L109) · [Raw observations](results/E27.csv) (5 rows).

### E28 · Temporal frequency atlas

FFT of observed core and gain under loading; frequencies are descriptive bins.

**Method.** For amplitudes 0,.1,.3,.6, integrate 40 units and Hann-window the demeaned gain, moment and core series.

**Observed.** At .1 gain peak bin ≈0.275 cycles/unit while core peak ≈1.773; at .3 the peaks shift to ≈1.074 and 2.298.

**Interpretation.** Finite-window spectral observations, not eigenfrequencies or exact integer ratios.

[Python implementation](test_nonlinear_vortex.py#L115) · [Raw observations](results/E28.csv) (6,012 rows).

### E29 · Perturbation separation

Measure finite-time projective separation for nearby loaded states, not a Lyapunov claim.

**Method.** Compare a loaded reference with four small added perturbations from 10⁻⁵ to .01; use projective distance.

**Observed.** The largest observed distance is 0.268 over 12 units.

**Interpretation.** Finite-time sensitivity, not an asymptotic Lyapunov exponent.

[Python implementation](test_nonlinear_vortex.py#L126) · [Raw observations](results/E29.csv) (1,204 rows).

### E30 · Native vortex numerical resolution

Measure numerical convergence on a loaded nonlinear trajectory before interpreting it.

**Method.** Compare DOP853 tolerances 2e−8,2e−10,2e−12 against 2e−13 reference; log absolute state and energy errors.

**Observed.** Finest max state error 3.11e−8 and energy drift 3.17e−9.

**Interpretation.** Numerical confidence for one representative loaded trajectory; not a proof of all scans.

[Python implementation](test_nonlinear_vortex.py#L135) · [Raw observations](results/E30.csv) (3 rows).

## IV. Spectral ledger

### E31 · Time resolved ledger grades

Observe common and hierarchical detail power as energy traverses the patch.

**Method.** Compute the exact half-owned port-energy ledger over 30 units for four quadrature leaves; separate orthogonal common/face/channel/pair grades.

**Observed.** Full: common 6.38%, channel 22.32%, pair 71.30%, face below roundoff. Filtered: 6.90%, 18.86%, 74.25%, face below roundoff.

**Interpretation.** The sampled energy ledger concentrates in fine pair detail; no chronological sweep follows from this.

[Python implementation](test_spectral_ledger.py#L27) · [Raw observations](results/E31.csv) (1,202 rows).

### E32 · Walsh mode spectral atlas

Rank the 64 Walsh coefficients by actual time-integrated power, without selecting 21.

**Method.** Apply normalized 64×64 Walsh transform to actual ledger snapshots; record each coefficient mean power and peak.

**Observed.** The highest-power full modes include 8,4,12,3,1; filtered includes 0,1,2,3,4.

**Interpretation.** No a priori 21-mode mask used; mode labels depend on address ordering.

[Python implementation](test_spectral_ledger.py#L36) · [Raw observations](results/E32.csv) (128 rows).

### E33 · Ledger phase sensitivity

Compare phase-dependent grade distributions with the initial norm held fixed.

**Method.** Scan 13 two-leaf relative phases, integrate grade power and signed total-energy RMS.

**Observed.** Pair share spans about 71.6–72.9%; face share 2.72–4.09%.

**Interpretation.** Unlike the quadrature four-leaf case, the face grade is clearly populated.

[Python implementation](test_spectral_ledger.py#L45) · [Raw observations](results/E33.csv) (13 rows).

### E34 · Ledger temporal rank

Measure singular spectrum of centered ledger trajectories; no forced rank.

**Method.** Center each 601×64 ledger time matrix, compute its singular spectrum for three launch types and two overlaps.

**Observed.** 99% of variance captured by 2–7 principal components, depending on launch and overlap.

**Interpretation.** Trajectory-specific effective dimension; not a bound on arbitrary states or proof of compression mechanism.

[Python implementation](test_spectral_ledger.py#L54) · [Raw observations](results/E34.csv) (384 rows).

### E35 · Coherent vs incoherent ledger

Compare coherent four-cell launch with equal incoherent mixture of single launches.

**Method.** Compare coherent in-phase four-leaf launch with average of four single-leaf ledgers.

**Observed.** Maximum ledger distance ≈0.0811; coherent peak ledger power exceeds mixed peak.

**Interpretation.** Coherent and incoherent preparations need not share an interaction-energy ledger.

[Python implementation](test_spectral_ledger.py#L64) · [Raw observations](results/E35.csv) (601 rows).

### E36 · Grade temporal correlations

Compute lagged correlations between face/channel/pair powers, not an assumed sweep order.

**Method.** Use two quadrature leaves, resolve all three grade variations; normalized cross-correlations over ±6 time units.

**Observed.** All three pairs peak at zero lag in this window (0.648, 0.716, 0.854).

**Interpretation.** No evidence here for a staggered chronological grade progression; other launches may differ.

[Python implementation](test_spectral_ledger.py#L72) · [Raw observations](results/E36.csv) (723 rows).

### E37 · Ledger basis compressibility

Compare loss from truncated coordinate and Walsh representations on the same trajectory.

**Method.** Learn coefficient ordering from first 300 time samples; score remaining 301 on fixed coordinate and Walsh bases.

**Observed.** At 13/17/21 retained coefficients Walsh retains 80.19/96.72/97.31% of held-out power; coordinate retains 94.30/95.41/95.80%.

**Interpretation.** No unique 21 cutoff; compare full compression curves, not an isolated target count.

[Python implementation](test_spectral_ledger.py#L85) · [Raw observations](results/E37.csv) (20 rows).

### E38 · Ledger return landscape

Compare return of the 64-vector with return of the total complex state.

**Method.** Select the max-power ledger within first 100 samples, then track state fidelity, ledger distance and total difference.

**Observed.** Ledger distance spans 0.00185…0.0669 while state fidelity spans 0.00033…0.967.

**Interpretation.** The observables can return differently; no exact recurrence time inferred.

[Python implementation](test_spectral_ledger.py#L95) · [Raw observations](results/E38.csv) (554 rows).

### E39 · Pair energy and current phase

Measure real and imaginary cross-port quadratures over a trajectory.

**Method.** Calculate real and imaginary weighted pair overlap on each face along the same trajectory.

**Observed.** Bond energy ranges −0.0465…0.0556; imaginary quadrature ranges −0.0713…0.0702.

**Interpretation.** Distinguishes static energy from phase-dependent transport; sign convention stated in code.

[Python implementation](test_spectral_ledger.py#L103) · [Raw observations](results/E39.csv) (2,404 rows).

### E40 · Grade ordering sensitivity

Compare face-first hierarchy to other axis orderings of the same pair ledger.

**Method.** Permute all six axis orders of the same 4×4×4 ledger, then recompute grade fractions.

**Observed.** First detail can be near zero or about 20.8%; third detail ranges ≈4.1–73.4%.

**Interpretation.** Hierarchical grade power depends on chosen address factorization; it is not itself a physical time order.

[Python implementation](test_spectral_ledger.py#L113) · [Raw observations](results/E40.csv) (6 rows).

## V. Lattice spectrum

### E41 · Bloch band paths

Full band dispersion from Gamma along three directions for both overlaps.

**Method.** Diagonalize 72×72 Bloch matrices along axis, face and body directions, 61 momenta 0…1.5.

**Observed.** All ordered dispersion curves are recorded for both overlaps.

**Interpretation.** Sorted bands can exchange identity at crossings; no branch continuity assumed.

[Python implementation](test_lattice_spectra.py#L10) · [Raw observations](results/E41.csv) (26,352 rows).

### E42 · Bloch origin weights

Track scalar and directional spectral support through momentum space.

**Method.** Use spectral groups along body direction at 41 momenta; trace scalar and directional support across both cells.

**Observed.** Momentum-dependent spectral weights distributed across energy groups; see data.

**Interpretation.** A map for following Origin-carrying bands without arbitrary vectors at degeneracies.

[Python implementation](test_lattice_spectra.py#L21) · [Raw observations](results/E42.csv) (3,494 rows).

### E43 · Flat band landscape

Measure variation of ordered eigenvalues over a fixed momentum ensemble.

**Method.** Sample 100 seeded points in cube [−π/2,π/2]³; compare each ordered eigenvalue span.

**Observed.** 48 filtered and 8 full ordered eigenvalues have sampled width <10⁻⁸.

**Interpretation.** Sampled flatness, not a proof of a globally flat band or localization.

[Python implementation](test_lattice_spectra.py#L31) · [Raw observations](results/E43.csv) (144 rows).

### E44 · Ground band curvature

Measure the lowest-band stiffness as k approaches zero in three directions.

**Method.** Compare lowest eigenenergy with Γ along three axes for 18 logarithmic momenta .005…0.6.

**Observed.** At .005 stiffness ≈0.124295 full and 0.105094 filtered, nearly direction-independent.

**Interpretation.** Reproduces inherited long-wave stiffness and maps its finite-k deviations.

[Python implementation](test_lattice_spectra.py#L40) · [Raw observations](results/E44.csv) (108 rows).

### E45 · Ground band character

Observe the lowest mode's internal composition as momentum increases.

**Method.** Trace lowest eigenspace weights on both Origins and inner tiles over 41 points/direction.

**Observed.** Origin share ≈0.0774…0.0838; inner-tile share ≈0.531…0.549.

**Interpretation.** Lowest band is predominantly inner-tile weighted in this scan.

[Python implementation](test_lattice_spectra.py#L51) · [Raw observations](results/E45.csv) (246 rows).

### E46 · Group velocity landscape

Compare numerical momentum derivatives of sorted branches away from crossings.

**Method.** Centered difference Δk=10⁻⁴ of sorted energies over 41 points/direction; report minimum gap.

**Observed.** Maximum absolute ordered-band derivative reaches ≈0.351.

**Interpretation.** Not a measured speed; derivatives near crossings are ordered-branch diagnostics only.

[Python implementation](test_lattice_spectra.py#L64) · [Raw observations](results/E46.csv) (246 rows).

### E47 · Regularized scalar resolvent

Probe scalar and directional spectral susceptibility near the lower band edge.

**Method.** Solve regularized resolvent at three offsets .001,.01,.1 below Γ edge over 24 momenta .01…1.

**Observed.** At k=.01, offset .001, scalar response ≈38.4 full / 40.2 filtered; directional ≈0.173/0.176.

**Interpretation.** Strong scalar response near the lower edge; finite regulator prevents interpreting divergence as a physical force.

[Python implementation](test_lattice_spectra.py#L75) · [Raw observations](results/E47.csv) (144 rows).

### E48 · Overlap interpolation atlas

Interpolate the two inherited interfaces solely as a model sensitivity diagnostic.

**Method.** Interpolate full/filtered overlaps in 21 increments at four body momenta, solely as sensitivity.

**Observed.** At k=.7, ten eigenvalues within 10⁻⁸ of E=2 at filtered endpoint, none at 5% full mixture.

**Interpretation.** Exact degeneracy is sensitive to this overlap change; no physical mixing law chosen.

[Python implementation](test_lattice_spectra.py#L88) · [Raw observations](results/E48.csv) (84 rows).

### E49 · Bloch cell coherence

Measure cross-cell coherence of the lowest eigenspace, independent of eigenvector phase.

**Method.** Construct lowest projector density; measure cell share, cross-block norm and magnitude of trace.

**Observed.** Cell share 0.5 and cross-block norm 0.5; diagonal overlap ranges 0.483…0.499.

**Interpretation.** The first two quantities are largely symmetry/purity diagnostics; overlap reveals modest k-dependence.

[Python implementation](test_lattice_spectra.py#L99) · [Raw observations](results/E49.csv) (246 rows).

### E50 · Density of states sample

Sample uniform cube of reciprocal coordinates; descriptive DOS, not exact Brillouin integration.

**Method.** 192 seeded uniform-cube momenta; histogram ordered energies and Origin projector weights in 95 bins.

**Observed.** Both density and Origin-weight fractions sum to 1; complete histogram retained.

**Interpretation.** Descriptive cube sample, not a normalized physical density of states over the true Brillouin zone.

[Python implementation](test_lattice_spectra.py#L110) · [Raw observations](results/E50.csv) (190 rows).

