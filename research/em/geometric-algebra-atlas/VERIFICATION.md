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
