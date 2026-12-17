# Four ports, two transfer directions and the BBP clock

[Six-page note](GFD-Boundary-Clock.pdf) · [30 Python tests](test_boundary_clock.py) · [Recorded test results](verify.txt)

The suite asks what is visible through the existing Flower boundary, which preparations separate the two current directions and whether the earlier flywheel clock can carry the BBP coefficient pattern. The internal Stage IX couplings are fixed throughout the principal tests. A scattering experiment adds four external leads. It has a different physical meaning from a return under closed evolution.

## Findings and scope

- **One occupied field.** A signal with all lateral row and column sums zero is invisible to its own Origin in isolation. Its two chamber amplitudes reach the four separate neighbouring polar Origins at orders three and four in time. Their combined power has a seventh-order term proportional to the signed transfer. Keeping only the central part of the overlap blocks this signal.
- **Four occupied fields.** A particular alternating pattern gives an exact closed subsystem on four source and six receiver sites. Equal calibration powers occur twice. The later crossing rejects reverse input in one chamber and gives the BBP sensitivity under a real source-amplitude perturbation. This does not show why a field would prepare that pattern or choose the second event. No irreversible transfer follows.
- **A new scattering application.** The leading polar power of independently weighted templates gives the tetrahedral contrast matrix. The mean template cannot return exactly in free evolution. With four external template leads, an exact determinant certificate gives a frequency for the four-point reflection for any common positive lead strength. A sign change on one input and output, plus a common phase, gives the normalized Walsh matrix. The chosen leads, frequency search and phase convention are explicit inputs. This differs from the 15-site return of Proof 31.
- **Clock compatibility.** On the earlier isolated Stage VII orbit, an integer subdivision of the calibrated quarter cycle must be even for the normalized period-8 sequence, and a multiple of six for the normalized period-24 sequence. The latter corresponds to 12 slots with a negative multiplier. These are minimum sampling requirements for a fixed, phase-insensitive read with no independent counter. They do not derive a clock selection law or the geometric amplitude decay.

All frequencies, amplitudes and times are in model units. The two stages are distinct. No astronomical or laboratory data enter these tests.

## Run the suite

The Python files are self-contained in this directory. The reference run used Python 3.12.16 and the [pinned dependencies](requirements.txt).

~~~bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B -m unittest -v test_boundary_clock
python3 -B measure.py
~~~

The test command leaves the recorded outputs intact. [measure.py](measure.py) rewrites [response.csv](response.csv) and [scattering.csv](scattering.csv) and prints the numerical witnesses and exact leading minors in [results.txt](results.txt). The energy scan uses the spectral weights of the full network, brackets scalar phase crossings and prefers a root separated from other eigenvalues. A separate complex linear solve checks all 16 entries. Root selection and residuals may vary with numerical libraries. The exact existence argument on page 5 does not rely on a floating-point search.

| Tests | Main calculation | Control or obstruction |
|---|---|---|
| 01–07 | [boundary.py](boundary.py) reconstructs the single cell and 54-field graph, checks all ten inputs and resolves the neighbouring Origin derivatives. | Central-only filtering, loss on spatial summation and a global shift in frequency |
| 08–16 | Compact launches, exact rank 19, polar Gram matrix, calibrated events and direct evolution at 19 input phases | Reversed template, other receiving chamber and irrational free-return frequencies |
| 17–23 | [scattering.py](scattering.py) checks 24 symmetries, exact integer determinants, the mean resolvent and full-network complex scattering | Detuning and three different lead strengths |
| 24–30 | [clock.py](clock.py) recovers Taylor coefficients and harmonic support, a root-of-unity constraint and minimum polynomial degrees | Linear phase readout fails, fixed periodic output lacks radial decay |

## Connection to the research repository

The base revision is 28fdf13f0e628c083af5ab0177cfa37f6b267841. The two input matrix fingerprints were computed independently from the geometry verifiers at that revision. Within each cell the reordered indices are the twelve A lateral tiles in lexicographic (i,j) order, four A bases, the same two groups on B, scalar Origin and three polar coordinates. Cells use the original site order. Test 01 compares SHA-256 of row-major signed byte matrices H for one cell and 9H for the whole graph.

- [Original cell construction](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/research/hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py)
- [Network construction](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/research/hadamard-null-cone-vortex-flywheel/verify_unified_flower.py)
- [Optical boundary and scattering convention](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/research/hadamard-null-cone-vortex-flywheel/OPTICAL_FOUR_PORT_RESONATOR.md)
- [Proof 31 convention for the four-point reflection](https://github.com/fielddynamics/research/blob/28fdf13f0e628c083af5ab0177cfa37f6b267841/proofs/hadamard-vortex-return/proof.tex)

The prior [chamber closure](background/GFD-BBP-Closure.pdf) and [flywheel direction](background/GFD-Flywheel-Direction.pdf) notes supply the response definition and coordinate theorem. The [TeX source](GFD-Boundary-Clock.tex) builds with two pdfLaTeX passes using the packages in the preamble.
