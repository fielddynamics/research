# Verification register

Run `OPENBLAS_NUM_THREADS=1 python -m pytest -q test_atlas.py`. The 18 tests are independent named checks, not 18 independent physical discoveries. See [execution log](verification.log). The test statements validate mathematical constructions and numerical integrity only.

| ID | Method | Result |
|---|---|---|
| 01 | Five-cycle eigenvalues and hub coupling | Pass |
| 02 | Exact intersection vertices and areas; disk lens | Pass |
| 03 | Cube projection, Walsh spectrum, rhombus areas | Pass |
| 04 | Exact integer characteristic polynomial of the 32-node graph | Pass |
| 05 | Schur inverse versus full resolvent for both 8 and 32 nodes | Pass |
| 06 | Six-cycle phase eigenstates and hub spectrum | Pass |
| 07 | Triangular orientation counts and dyadic refinement | Pass |
| 08 | Exact six-edge polar/axial basis and projectors | Pass |
| 09 | All 24 signed tetrahedral actions and signed duality | Pass |
| 10 | Maxwell comparator symbol, eigenvalues and duality | Pass |
| 11 | Projected directional moments and sixth harmonic | Pass |
| 12 | Second-neighbour structure factor | Pass |
| 13 | Triple disk intersection by numerical quadrature | Pass |
| 14 | All 224 compact-mode preparations with metric and exterior checks | Pass |
| 15 | Honeycomb and diamond Bloch line-graph spectra | Pass |
| 16 | Actual and projected cube cycle ranks | Pass |
| 17 | Sixth-order directional difference under refinement | Pass |
| 18 | Phase conjugation preserves intensity and reverses current | Pass |

## Audit decisions

The initial fourth-moment coefficient of 192 was incorrect. Direct summation and the two-ring Fourier calculation give 160. The corrected coefficient was independently tested, including a refined structure-factor directional difference. The nine plates were rendered as an overview to inspect layout; they are idealized reconstructions, not exact image fits. No new physical electromagnetic identification is asserted, and no upstream files were modified.

## Chapters 10–11 extension

Combined execution: [30 passed](verification-extended.log), including all 18 inherited tests (and their 224 compact eigenvector checks). Twelve new named tests independently compare the algebra to inherited model matrices, actual graph bonds and finite-time/frequency calculations.

| Test | Verification | Result |
|---|---|---|
| inherited collective subspace | H36 intertwiner, Gram metric, Stage VII stationary witness | Pass |
| ring current dictionary | Explicit three-ring bond currents, central bond current, antipodes and divergence | Pass |
| Walsh and cubic orientation | Linear reconstruction and cubic sign read | Pass |
| circular capacity complement | Several orientations; winding and coherent port complement | Pass |
| native interface power | Actual four full and filtered hopping blocks, complex preparations | Pass |
| recruitment reversal | Threshold, angular preference and coefficient | Pass |
| dark surface and release | Exact short-time coefficients plus independent star evolution | Pass |
| circular source multipole | Monopole cancellation, dipole coefficient and angular law | Pass |
| twelve-direction structure | Projected shell radii, structure factor and Laplacian expansion | Pass |
| fixed band-edge source | H72 zero-momentum receiver and contrast read | Pass |
| band-edge derivative | Moving receiver eigenvector and curvature vs finite differences | Pass |
| intensity multipoles | Monopole, first moment, phase reversal and opposite pair cancellation | Pass |

During verification the filtered norm coefficient was corrected: the inherited denominator is 54 but the port vector has squared norm 39. The full interface onset coefficient remains 2/81; the corrected filtered coefficient is 637/2916. No inherited matrix or prior test was changed. The two new reference plates are stylized register diagrams and the physical source/clock normalization remains open. All 30 named tests validate specified model mathematics, not physical GFD predictions. No upstream Lean proofs or full Stage VII nonlinear verifier were rerun.
