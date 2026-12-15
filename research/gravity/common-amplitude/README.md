# 12 · The missing common amplitude

[Illustrated report](common.pdf) · [Measurement and reconstruction](common.py) · [30 tests](test_common.py) · [Outputs](results.txt) · [Exact minors](shifts.csv) · [Test log](checks.txt)

Study 11 recovered all 20 relative complex amplitudes. Here the unused scalar sector of the existing comparison supplies the remaining linear information. This experiment asks what a detector could recover. It assumes the Study 08 encoder, coherent access to the center during the return, known transfer coefficients, exact input shifts and repeated preparations. The readings across models are combined in the calculation. A single autonomous lattice implementing these operations remains open.

## Three reproducible results [T] within the specified measurement model

1. **One extra reading.** On each spectator slice the 15-site component of the Study 08 encoder starts with zero center amplitude. The center is empty again at pi. At half time its response to the all-ones vector on a nonzero spectator is 4 h2 (3 + z2), which is nonzero for the negative-link clock in Proof 31. This row is a mixture of amplitudes. Subtracting the already recovered relative component yields the complex mean. The first 20 integer rows from the Study 11 shifts 0, 3, 6 augmented by this row divided by h2 have determinant 524288 (3 + z2).
2. **Two cycle settings.** Take the seven independent directional amplitude readings of Study 11 and both independent scalar readings for each of the two comparisons at half time. Shifts 0 and 8 suffice. The same is true for all shorter separations from 2 through 8 on the 21-cycle. The word setting counts a choice of shift, with multiple preparations and recorded amplitudes at each shift. Using both quarter and half times gives full recovery at every nonzero separation. With both times, one setting alone has dimension 13. This dimension counts independent measurements and has no demonstrated physical identification with TetB.
3. **The three grades.** Two times separate the mean over six octahedral sites from the common corner-family mean. An equal-weight sum of all entries in the prepared pair table selects the frequency line c = 0. The second comparison singles out (1,0,0) on that line. Four further shifts, 1, 4, 14 and 16, read the other four lines through the same point. Subtracting the shared point once from each gives the sixteen remaining positions exactly once. This recovers the three amplitude sums. For a uniform unit-entry input those are 1, 4 and 16. The weights of the coupling polynomial are supplied separately.

## What the central vortex contributes

The eight outer rings and the collective core are included in the 33-site Stage VII check. Its stationary state has nonzero currents around the central triangles and zero scalar amplitude at the center. A common phase leaves all bond currents unchanged. A current-only read without a reference therefore cannot return the arbitrary complex mean. The successful linear measurement uses the 15-site transient, separately from the 72-coordinate directional read. Current, scalar amplitude and power are distinct observables.

## Independent checks

- Directly sum the ordered pair table and compare with the 18 by 16 encoder's geometry and the two normalized corner means.
- Calculate scalar spectral projector weights from the characteristic polynomials, then check the time responses with the full 15-site matrix exponential. The rational bounds on the three border entries come from Proof 31. Its original verifier also passed 49 checks during this study.
- Compute the generic rank over rational functions for each gap, then use symbolic minors and exact root counts on the whole certified interval for the physical ratio. Rows and columns in shifts.csv are zero-based. The final two singular-value columns use all four spectator labels and the raw transfer gains, so they gauge numerical sensitivity under that particular normalization.
- Independently propagate complex input data with the 72-coordinate geometric tile graph and the 15-site graph. Fit the complex amplitudes by least squares without giving the solver the mean. The test uses a tolerance of 1e-11 in a noiseless simulation. It does not establish experimental sensitivity.
- Rebuild the 33-site, 104-bond witness and check its invariant subspace, all eight rings, collective current and core norm fraction 2/77. Also verify that the zero address under inverse Walsh gives a separate algebraic reference while the constant Walsh frequency is absent.

## Reproduce

Keep the sibling directories clock-alignment and origin-read in place. Use Python 3.10 or later with NumPy, SciPy and SymPy. From this directory run

    python3 -B common.py > results.txt
    python3 -B -m unittest -v
    python3 -B plot.py
    pdflatex common.tex
    pdflatex common.tex

The plot records the center amplitude in spectator label 1 for the normalized uniform input. The second output of plot.py lists the cycle positions on each of the five lines in the diagram.

## Sources

- [Proof 31, scalar clock and sign convention](https://github.com/fielddynamics/research/blob/527566f/proofs/hadamard-vortex-return/proof.tex) and [Proof 35, projective cycle and signed trace](https://github.com/fielddynamics/research/blob/527566f/proofs/hadamard-gravity/proof.tex).
- [Stage VII eight-vortex witness](https://github.com/fielddynamics/research/blob/527566f/research/hadamard-null-cone-vortex-flywheel/SUSTAINED_TRIFORCE_FLYWHEEL.md).
- [Study 08, comparison](../paired-core/) · [Study 09, clock conventions](../clock-alignment/) · [Study 11, relative measurements](../origin-read/).
