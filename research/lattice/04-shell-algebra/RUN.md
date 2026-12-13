# Study 04 reproduction

Run in research/lattice/04-shell-algebra with Python 3, SymPy, NumPy, SciPy and Matplotlib. The archive keeps the parent ring.py and lattice.py, Study 03 response table and the existing AQUAL solver in their relative locations.

```sh
python3 -B shells.py
python3 -B constitutive.py
python3 -B test_shells.py
python3 -B plot.py
python3 -B paper.py
```

The last step is optional and requires Pandoc and pdflatex. Tests vary in elapsed time.

- sites.csv uses center first, then the three increasing radii in counterclockwise order. The weight columns apply all eight source Walsh characters to K, with the x component in the low bit. Indices in edges.csv and faces.csv are zero-based rows of sites.csv after the header.
- The 85-dimensional operator is shells.dirac. The edge metric in the weighted test varies seven rotational orbits. Vertex masses stay fixed.
- gaps.csv uses the dimensionless second-order normalization of Study 03. The gap is main minus midpoint at radius 2. The last column concerns the inner boundary current, a separate observable.
- contours.csv contains predictions of the additional opposed-channel model, with h=0 and 1 denoting limiting shapes.
