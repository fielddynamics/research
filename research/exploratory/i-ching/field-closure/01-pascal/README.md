# Pascal weights and tetrahedral circulation

[Read the nine-page report](GFD-Pascal-and-circulation.pdf). The geometric results use the GFD address convention. The two dynamical counterexamples concern the specific proposed Study 22 extension. No new experiment, measured energy or gravitational constant is claimed.

- [Recursive geometry and the density hypothesis](pascal/README.md) gives the extremal proof, depth-four counterexamples and the conditional Gaussian limit.
- [Native and extended dynamics](native/README.md) derives the two early-time coefficients and explains the symmetry obstruction.
- [Contact measurements](bridge/README.md) gives the all-depth Walsh transform, four phase-sensitive probes, and a conditional estimate of contact sensitivity.
- The numerical logs are [Pascal](pascal/checks.txt), [dynamics](native/results.txt) and [joint checks](bridge/results.txt).

## Reproduce

Use Python 3.10 or later with NumPy and SciPy. From this directory run

    python -B run_checks.py

This command requires no network and makes no changes to the source data. It compares two small CSV extracts from the [GFD research repository](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching) against direct calculations, reconstructs the matrices, runs twelve Study 22 simulations and one additional half-sensitivity control, and checks the measurement identities. Small roundoff differences are expected. Exact proofs and numerical checks are distinguished in the notes.

For an optional comparison with the original GFD code at revision c44bf55c6cf62c57f468a4b12e330c6662640758, install the gravity study dependencies including SymPy and mpmath and run

    python -B native/check.py --upstream /path/to/research

This comparison was performed when preparing the study. The two generator matrices, sign vector and directed triangle matched exactly. The reference files are linked in the technical notes. The project is self-contained for the main checks.

To rebuild the PDF with Pandoc 3 and pdfLaTeX including TikZ, mathpazo and titlesec, run

    python make_report.py

The PDF build writes intermediate files in build/. The report is included so recompilation is optional.
