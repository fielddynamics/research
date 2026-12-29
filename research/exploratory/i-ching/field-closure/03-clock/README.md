# The TIME clock and circulation

[Read the seven-page report](GFD-clock-and-circulation.pdf) or the [derivations with upstream links](analysis.md). Based on [fielddynamics/research](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758) revision c44bf55.

The central comparison holds the angular data fixed. A common reconstructed clock yields zero direct contrast. If the 24 separate amplitudes retain their incident tile rates, an anisotropic lapse can create contrast. The frequency coupling is an added proposal. No spontaneous gravitational alignment, measured signal or physical unit calibration is claimed.

## Verify

With Python 3.11+, NumPy, SciPy and SymPy run

    python -B check.py

The checks are local and require no network. Compare with [results.txt](results.txt). Small floating-point numbers near zero may vary. For the optional matrix and sign comparison with an upstream checkout, including the dependencies of its gravity studies, use

    python -B check.py --upstream /path/to/research

The standalone matrix reconstruction is in cell.py. Exact integer incidence tests and a symbolic six-state reduction are followed by numerical solid-angle integrations, a clock reconstruction, a spherical lapse calculation and full 60-state dynamics. A comparison after switching the clock term extrapolates the second derivative from three time intervals. All time measurements and frequencies are in model units. The fixed-rate runs check energy and norm. The switch changes the Hamiltonian.

## Rebuild

Use Pandoc and pdfLaTeX with the packages listed in report.tex. From this directory run

    python make_report.py

Optional review with PyMuPDF and Pillow uses python review_pages.py to generate build/pages.png.
