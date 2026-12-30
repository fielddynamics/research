# GFD Hadamard Field Lab v3 · Release audit

**Result.** All ten interactive checks, the independent numerical tests, the comparisons against the GFD sources and the Chromium workflows passed in this build. These tests establish agreement with the specified finite graph models over the cases below. Physical validation remains open.

## Resolved two-cell interface

The [five-part derivation](INTERFACE.md) separates the inherited Flower model from two additional assumptions. The three shared base edges remain matched when the lateral triangles unfold, and section children use constant normalized amplitudes. Under those assumptions the result is unique. Dropping the shared-edge condition allows another equivariant routing with 36 different labeled weights.

- The engine computes child overlap by inclusion-exclusion. A second implementation clips polygons on the actual midplane. A third counts elementary triangles on an exact integer grid.
- All four bond orientations yield a 16 × 16 matrix with 49 positive weights, rank 13, total overlap fraction 2/3 and exact compression to the existing four-channel matrix. Checks cover all 24 simultaneous relabelings and each directed coupling in 2-, 5- and 17-cell networks.
- The default Port contrast gives 10.62605% receiver power at time 1. The uniform comparison gives 1.62243%. The signed preparation gives 3.51281% under resolved transport and stays confined under uniform averaging.
- The new exact series test checks receiver loop sums and the response to phase rotations through degree nine. Port 0 and the unbiased TetB contrast give opposite initial currents on receiver faces 1 and 3. A scalar origin pulse preserves reflection symmetry and leaves all these loop sums zero.
- In the [resolved network audit](INTERFACE_AUDIT.md) the largest nonlinear discrepancy against SciPy DOP853 through time 0.625 was 4.26 × 10⁻¹² for a pair and 8.73 × 10⁻¹³ for 17 cells. Shorter steps improved the most sensitive pair test. The measured cellwise flux balance residual stayed below 2 × 10⁻¹⁵.
- Chromium exercised the default pair, direct switching of direction and law, both matrix displays, click and Shift-click, the time-1 comparison, CSV export and replay. The matrix export includes every tile pair. The UI suppresses near-zero phase readings to avoid displaying roundoff angles.

## Regression against the 64-address experiment

For an unbiased TetB contrast in one refined cell, with vacancy strength g = 1, the existing GFD64 experiment gives the following results. Each run sampled 3,201 states from time 0 to 32 at intervals of 0.01.

| Depth rate ω | Peak signed power | Sample time | Largest difference from GFD64 in percentage points |
|---:|---:|---:|---:|
| 0 | 4.61322816% | 13.38 | 5.15 × 10⁻¹⁰ |
| 1 | 8.24845313% | 18.93 | 2.79 × 10⁻⁹ |

The largest absolute sum on any of the eight oriented face loops across both runs was 1.58 × 10⁻¹⁴. The signed projection can grow while these circulation observables remain numerically zero. The observation concerns the specified loops and inputs. Local currents can still flow. With a +0.125 central bias on the TIME face and g = ω = 1, the TetB TIME loop instead starts with slope −0.23362032. Changing the bias sign reverses that slope. The bias is an imposed preparation.

**To inspect the difference**, open Benchmarks and replay Signed excitation, switch the chart to TetB loop currents, then replay TIME current. A nonzero signed projection alone does not establish an unstable background or spontaneous selection of a face. The simulations provide no derivation of γT = ln 2.

## Continuing checks from the earlier solver review

| Finding | Resolution and check |
|---|---|
| Near capacity, the old splitting could keep norm nearly constant while producing inaccurate amplitudes. | Adaptive integration reduced the maximum complex disagreement between one 0.1 step and 100 smaller steps from 0.259 to 8.46 × 10⁻¹³. Energy drift fell from 0.066 to 4.84 × 10⁻¹¹. This comparison tests convergence. An independent exact orbit at radius 0.975 gave error 4.24 × 10⁻¹². |
| An unresolved trajectory could approach the singular force. | Retry at smaller steps, check every sampled stage and endpoint, restore the incoming state on failure. Verified exact rollback after exhausting the trial budget. No automatic renormalization. |
| CLI input could silently restart a browser snapshot from its configuration. | Accept both snapshot versions directly, validate shapes and settings, reject ambiguous jobs and check exact subsequent states against the engine. The browser and CLI use the same CSV definitions. CSV column names changed in v2. |
| Overlapping surfaces and dense clusters made inspection ambiguous. | Marker and frontmost-triangle picking, explicit phase hands, current arrows from active couplings and per-cell grid labels. Dense views filter arrows for readability. Closely overlapping points can still require the Inspector. |
| The power chart alone hid changes in sign and flow. | Added phase, signed power, flux, threefold grades, four loop traces and conservation drift. History stores full complex states. Stepping after a rewind branches from the selected sample. |

## Independent checks

- Rebuilt the two tetrahedra, core and surface connectivity from vertices. Checked all 1,296 Stage IX and 17,424 refined matrix entries against [the research baseline](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7), all four Stage IX Bloch channels, all 64 atlas labels, parity signs and contact pairs. The 64 addresses are shared by two chamber fields. The four origin components bring the state to 132 amplitudes per refined cell.
- Checked all 15 basis returns at π, signed transfer at π/4, Walsh inversion, threefold detail ranks, energy and flux balance in open clusters of 1, 2, 5 and 17 cells. Tested every cell with complex initial amplitudes.
- Against SciPy, the largest linear error was 9.25 × 10⁻¹⁶ at time 0.375. The uniform baseline nonlinear 17-cell run with 2,244 amplitudes, g = 1.25 and ω = 0.75 gave maximum complex error 2.49 × 10⁻¹² at that time. A single cell with g = ω = 1 gave 7.14 × 10⁻¹³ at time 2.
- Headless Chromium tested the standalone HTML in memory at 1380 × 865 and 390 × 844. Checks included tile selection, phase intervention, rewind, replay, CSV values against Node, save and reload, 17-cell selection and landmarks. Mobile viewport emulation covers layout and interactions. Physical mobile devices and other browser engines remain untested.

## Limits and reproducibility

The refined interface law, continuous depth rate and vacancy force placement are modeling choices. The last two are off by default. The signed trace 17 + 4s counts invariant modes. It does not fix a physical clock or a coupling strength. This model has no calibrated gravitational units.

The UI and CLI stop if relative squared-norm drift exceeds 10⁻⁵ or absolute energy change exceeds 10⁻⁴ times max(1, |initial energy|). The UI restores the last recorded state. These thresholds are alarms. They give no global trajectory error bound. Near capacity the solver may stop, and sampled clearance cannot establish continuous clearance from the singularity.

See [verification.txt](verification.txt) for measured values and [README.md](README.md) for commands. The [numerical notes](NUMERICS.md), [physics checks](PHYSICS.md) and [equations](MODEL.md) describe each test and assumption. The included GFD64 reference files come from the prior *Four faces and the dynamics of 64 addresses* study. The optional upstream source comparisons require a separate trusted checkout.
