# Reproduce Study 03

Run in this folder with Python 3.10+, NumPy, SciPy, SymPy and Matplotlib. PDF rendering additionally requires Pandoc, pdflatex and the packages in header.tex.

```sh
export OPENBLAS_NUM_THREADS=1
python3 -B geometry.py
python3 -B angular.py
python3 -B crossing.py
python3 -B lift.py
python3 -B forecast.py
python3 -B test_bridge.py
python3 -B plot.py
python3 -B paper.py
```

- geometry.py imports the two hidden vectors and the annulus solver. It writes the exact pair directions and the individual boundary fluxes. A unit S denotes normalization before projecting.
- angular.py computes the harmonic recovery matrix, d and f coefficients and sampled responses. crossing.py finds zeros in a fixed interval. lift.py compares angular integrals with direct sampled products.
- forecast.py recomputes all 12 models. It checks the baseline forecasts against Tests 86 and 91. In errors.csv and transfer.csv each model column is prediction minus observation in MeV. In fits.csv the two-slope columns are Y followed by T. In directions.csv the suffix S, T or Y stands for a unit projector. The hidden sum uses S and T. The tetra sum uses Y and T.
- The mass inputs are the repository's AME2020 table and Test 91 AME2016 extract. See the nuclear shell-closure lab for provenance and filters. The test suite uses the output tables. Run the generation commands above to repeat the numerical benchmark.
- The cube has two encodings in this study. The direction quadrature is the degree-seven, 26-node Lebedev rule. Three shell means recover three particular cubic invariant functions. The 16-column lift retains angular values on individual rays. Averaging those 26 values into three numbers first would lose angular states.
