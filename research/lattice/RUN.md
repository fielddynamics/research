# Reproduction
Python 3, NumPy, SymPy and Matplotlib. No network access needed.

- Run `python3 compare.py` to compute the geometric comparisons from the manual estimates in measure.py. The six inner positions per image determine the fit. The remaining 12 positions per image are compared in those normalized coordinates. For photo A the displayed frame was 1280 by 883 pixels and for photo B approximately 1280 by 1290. The origin is at top left. The manual coordinates are estimates and should be checked independently if a precise measurement matters.
- Run `python3 lattice.py` for the exact enumeration, pair table and displacement bins. Bit strings are labels. Spreadsheet imports should preserve leading zeros.
- Run `python3 ring.py` to verify the alternating tensor as a skew matrix on endpoint pairs and its exact Walsh and Fourier identities.
- Run `python3 diagram.py` for the comparison plot. The primary landmarks in B are difficult to identify near the bottom. The six between-axis markers, including all outliers, determine the model comparison.
- The optional report renderer uses Pandoc with pdflatex. Run `python3 paper.py`.
- The optional `python3 check_round05.py ../aqual/chemistry-benchmark/05-oriented-shell` compares all 64 entries with the local Round 05 module if available. The exact checks above run independently of that module.
