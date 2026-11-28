# Synthesis verification

This documentation package is source-based; no new execution of the 150 historical DFP classes was performed. Earlier H36 results are copied verbatim in the two `native_h36_prior_*` files and are not fresh executions.

New independent arithmetic checks performed while generating the synthesis:

- All 24 permutations of first visits in a tetrahedron yield completion times [3,4,4,4]. The designated face is first in 6 cases and ties last in 18 cases.
- Tetrahedral second moment and zero sum verified numerically.
- The equal-impedance scattering matrix is orthogonal and the stated diagonal sign transformation produces the chosen normalized Hadamard matrix.
- Full overlap W has rank 4, central branch Wc rank 1, and their central columns agree.
- The independent uniform eight-address coupon-collector expectation is 21.74285714285714 draws.
- Coverage index contains exactly 150 distinct (module,class) entries, assigned once to a primary chapter.

These checks are reproduced as executable tests in [`test_engine_synthesis_checks.py`](../test_engine_synthesis_checks.py); run `pytest tests/` from the repository root.

The SVG diagrams are explanatory geometry and schematics, not empirical field maps. In particular the four-neighbour illustration is a schematic projection, not a literal packing cross-section.
