# GFD follow-up on the TIME face, field compatibility and Pascal inventory

[Ten-page report](GFD-TIME-face.pdf) based on [fielddynamics/research at c44bf55](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758). The work is a local research extension. The port cascade, volume-mean measurement and coherent redistribution are test assumptions. No external experiment or measured current is claimed.

- [TIME selection](time/README.md) gives two characterizations of the selected line, a six-coordinate reduction, a three-slot port calculation and full nonlinear controls. [Checks](time/results.txt)
- [Field compatibility](capacity/README.md) compares one pair with twelve in a connected tetrahedron. [Checks](capacity/results.txt)
- [Pascal inventory](inventory/README.md) derives the conserved amplitude construction, minimum transport and static energy bound. [Checks](inventory/checks.txt)

## Reproduce

Use Python 3.11 or newer with NumPy, SciPy and SymPy. In the extracted directory run

    python -B run_checks.py

No network or original checkout is needed. The original local study's cell reconstruction is included as time/cell.py. For an optional comparison with an upstream checkout containing the research/gravity dependencies, run

    python -B time/verify.py --upstream /path/to/research

Integer and symbolic identities are checked exactly. The solver tests use two tolerances and symmetry controls. Very small roundoff residuals can vary across installations. The weak limits and bounds are analytical results. The programs check their ingredients and finite examples.

## Report

To rebuild the PDF with Pandoc and pdfLaTeX with the packages named in report.tex, run

    python make_report.py

Optional visual inspection with PyMuPDF and Pillow uses python review_pages.py to generate build/pages.png.
