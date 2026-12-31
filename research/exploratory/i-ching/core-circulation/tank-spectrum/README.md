# Joint parity instabilities of the signed Pascal background

These experiments use the Study 36 isolated 134-coordinate cell and the signed Pascal tangent in the accompanying chirality-audit folder. They use unit nonlinear contact, fixed corner links and no imposed phase. The two backgrounds are X = r(χ, sχ, 0) with s = ±1 and rotating-frame frequency 3 − 2s + r/(1−r). These are prepared solutions.

## Result

At s = +1 and r = 0.565 there are three unstable pairs with appreciable six-axis overlap in each copy of the two-dimensional nontrivial rotation representation. Growth and angular frequency are in inverse model time. Core fraction sums the squared magnitudes of the axial entries of the unit tangent eigenvector across both quadratures.

| Spatial inversion | Growth | Frequency | Core fraction |
|---|---:|---:|---:|
| Even | 0.393928 | 0.676506 | 0.07453 |
| Odd | 0.060085 | 0.618962 | 0.07680 |
| Odd | 0.023197 | 2.574297 | 0.25320 |

The largest odd growth of 0.438236 instead has core fraction below 10⁻²⁸. The table counts only modes with direct axial overlap. The first two rows are a near-frequency pair selected after scanning loads. They are not a resonance or a prediction of a critical occupancy.

For the selected mirror-even representatives, write the complex positive cap amplitudes as e and o in the two inversion sectors. Total caps are e+o and e−o. Both sums over three entries vanish because the modes belong to the nontrivial rotating subspace. Summing the six inter-cap edges gives −2 Im(e† o). For unit-norm real-tangent eigenvectors, taking the real part of each evolving eigenvector separately, the absolute coefficients after removing the common growth envelope are 0.007855 at the angular difference and 0.036486 at the angular sum. The slow term has period 109.19. Linear analysis is useful only while perturbations stay small. These coefficients are a possible bilinear contribution, not the Fourier spectrum of the nonlinear release.

A single real perturbation adds 10⁻⁴ at A012, reducing its original negative amplitude in magnitude. The result is rescaled to power 48r². At r = 0.565, 4,589 of 12,000 samples through t = 120 at spacing 0.01 show co-rotation. Among those, 18 are simultaneous forward through-flow samples and 35 are reverse. The largest consecutive run in either sign combined occupies 18 samples. The two last windows of length 20 give mean waist currents +0.002252 and −0.006484. These results indicate intermittent crossing, not a persistent one-way stream. The even and odd perturbations grow at different rates. Faster modes, initial projections and nonlinear mixing all affect the outcome.

A sample has co-rotation if all six triangle currents are positive or all are negative, using common XYZ cap order. Through-flow requires net A→core, negative→positive cap and core→B currents to align. All strict tests use 10⁻⁸ on each current magnitude. The sign of the co-rotation is independent of the flow direction. The full inter-cap sum is used for the nonlinear state. Direct A→B bonds are tracked separately. Instantaneous currents can coincide without tracking the same field across each cut.

## Reproduction

From this folder, set PYTHONPATH to both source directories, separated by a colon on Linux.

    export PYTHONPATH=/path/to/gfd-engine:/path/to/chirality-audit
    export OPENBLAS_NUM_THREADS=1
    python -B history.py > history.txt
    python -B validate.py > validate.txt
    python -B overlap.py > overlap.txt
    python -B launch.py > trial.txt

The two trajectories use SciPy DOP853 with tolerances 2×10⁻¹¹ and 2×10⁻¹². The script checks agreement of all forward and reverse joint events at shared times. The two CSV files store raw results including dynamics of the inversion-even and inversion-odd core powers. trial.txt is a separate initial exploratory scan to t = 48 at lower accuracy.

validate.py creates scan.csv for r = 0.005 to 0.995 every 0.005 on both signs. It lists eigenvalues with positive real part above 10⁻⁶ and nonnegative imaginary part. Missing rows do not prove stability. The rotation projection removes the fixed space. The spectrum is computed in one mirror copy because mirror conjugates rotation to its inverse, so the two nontrivial copies are equivalent. The code checks the two copies at the selected load. Results near capacity and branch collisions require separate conditioning checks before quantitative use.
