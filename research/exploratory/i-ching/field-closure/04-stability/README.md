# Stability of the signed GFD aperture

[Report](GFD-signed-aperture-stability.pdf) and [mathematical derivations](analysis.md) for the unit Study 22 model at [fielddynamics/research c44bf55](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758). This is a research extension. The exact rotating orbit, a seeded test on that orbit, and the ordinary real-input trajectory are separate experiments.

## Reproduce

With Python 3.11 or later and NumPy, SciPy and SymPy installed, run

    python -B run_checks.py

The offline scripts reconstruct both matrices, verify the character probes and full Walsh transforms, isolate polynomial roots, and integrate the nonlinear and variational equations. See [results](results.txt). Floating-point residuals may vary. Late unrestricted trajectories are sensitive to symmetry-breaking roundoff. The six-coordinate nonlinear reduction respects the exact initial symmetry.

- cell.py contains the previous Study 19–22 reconstruction and early-time controls.
- sections.py checks Pascal extremizers, branching, probe Gram matrices, holonomy normalization and the reduced density.
- study.py checks the exact eigenvectors, scaled limit and the spectral intervals of the rotating orbit's triangle block.
- evolve.py tests two growing perturbations, phase bias with empty chambers, signed exchange, nonlinear saturation and the time-dependent tangent map of the ordinary drive.

An optional comparison against the original gravity modules and their dependencies is available with

    python -B run_checks.py --upstream /path/to/research

The PDF can be rebuilt using Pandoc and pdfLaTeX by running python make_report.py. Optional page inspection uses python review_pages.py with PyMuPDF and Pillow.
