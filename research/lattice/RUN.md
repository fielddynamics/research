# Reproduction
Python 3, NumPy, SymPy and Matplotlib. No network access needed.

- Run `python3 compare.py` to compute the geometric comparisons from the manual estimates in measure.py. The six inner positions per image determine the fit. The remaining 12 positions per image are compared in those normalized coordinates. For photo A the displayed frame was 1280 by 883 pixels and for photo B approximately 1280 by 1290. The origin is at top left. The manual coordinates are estimates and should be checked independently if a precise measurement matters.
- Run `python3 lattice.py` for the exact enumeration, pair table and displacement bins. Bit strings are labels. Spreadsheet imports should preserve leading zeros.
- Run `python3 ring.py` to verify the alternating tensor as a skew matrix on endpoint pairs and its exact Walsh and Fourier identities.
- Run `python3 diagram.py` for the comparison plot. The primary landmarks in B are difficult to identify near the bottom. The six between-axis markers, including all outliers, determine the model comparison.
- The optional report renderer uses Pandoc with pdflatex. Run `python3 paper.py`.
- The optional `python3 check_round05.py ../aqual/chemistry-benchmark/05-oriented-shell` compares all 64 entries with the local Round 05 module if available. The exact checks above run independently of that module.

## Study 02

Change into `02-cube-recovery` and run the following commands. Keep the parent folder alongside it, since the scripts import the study 01 cube conventions.

```sh
python3 recovery.py > results.txt
python3 test_recovery.py
python3 figure.py
python3 paper.py
```

The first two commands use Python 3.10+ and SymPy. Plotting needs Matplotlib and NumPy. PDF rendering uses Pandoc and pdflatex. The elapsed time in tests.txt varies by machine.

The matrix CSV files have no header. Use exact fractions for the inverses. The input order is lexicographic from 000 through 333 in base four. The output order follows the rows of schedule.csv for which keep_in_64 equals 1. The pinned variant replaces the indicated sum with a direct measurement. The original schedule uses the sum.
