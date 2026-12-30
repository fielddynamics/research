# Four faces and the dynamics of 64 addresses

Read GFD-64-dynamics.pdf. The diagram on page 1 labels the 16 tiles of face 0. Pages 2–3 derive the address decomposition and transport equation. Page 4 introduces a candidate interaction. Pages 5–8 test signed excitation, stability, timing and oriented graph current.

## Reproduction

Use Python 3.11 or later with NumPy, SciPy and SymPy. With assertions enabled run

    python -B run_checks.py

The four concurrent worker processes reproduce the symmetry checks, sweep calculations, signed stability tests, phase crossings, full trajectories and loop tests. Each writes its own text log. Numerical errors can differ by platform. power.csv contains the two signed power traces at 0.01 time intervals. The atlas and its face-indexed version use bottom-first bit strings. Preserve leading zeros by treating these fields as text.

To repeat the optional matrix comparison, point the script at a checkout of [fielddynamics/research at e686fec](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7) with its gravity modules available.

    python -B run_checks.py /path/to/research-repository

The original comparison matched all 17,424 entries of the 132-coordinate check matrix. Its two surfaces each have 64 tiles. The four remaining entries in the state are the scalar and polar components of the Field Origin. match.txt records the result.

To regenerate the illustrations and paper use

    python -B figures.py
    pdflatex -halt-on-error -no-shell-escape report.tex
    pdflatex -halt-on-error -no-shell-escape report.tex

## Reading the code

- model.py constructs triangles, enumerates shared edges, builds both exchange sectors and defines the contact read. All labels use the face first. The alternating sign uses the Pascal convention.
- sweeps.py checks both quadratures and the polynomial. It calculates the exact characteristic coefficients in the opposite-chamber TIME sector.
- stability.py and clock.py restrict to the exact reflection-odd subspace. The single zero factor in the squared-rate polynomial is neutral. Tiny apparent exponents near zero from floating-point eigensolvers are resolved by the rational root isolation.
- trajectories.py uses the full matrix and 24 pair potentials, twelve per surface. Its flow function reports the shared-edge part of a loop current. current.py includes the additional clock coupling in the full current, checks the seven-coordinate nonlinear restriction, and compares direct loading with an origin drive.
- match.py compares the reconstructed geometry to the existing implementation. The other calculations are independent of the checkout.

## Source boundaries

[Proof 23](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/proofs/recursive-triforce-closure) supplies the geometric convention. [Proof 26](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/proofs/recursive-field-closure-response) supplies the invariant grades. [Study 19](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/native-transfer) supplies the shared-edge and origin dynamics. [Test 83](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/nuclear/shell-closure-lab/test-83-unified-response) supplies the depth echo. [Study 22](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/gravity/aperture-source) supplies the vacancy function. Its placement directly on pairs of subchannels and the simultaneous continuous depth evolution are hypotheses. All times are in model units.

A central input bias and a prepared signed background are different experiments. The former produces an initial loop-current slope. The latter permits a phase-growth experiment. The tests do not establish that the ordinary input prepares the latter or that an unmarked initial state picks one physical face.
