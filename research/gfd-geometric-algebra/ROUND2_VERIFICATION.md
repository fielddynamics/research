# Verification — second algebraic investigation of plates 01–09

## Reproducibility and scope

The input archive was `gfd_atlas_all_chapter_investigations.zip`. The primary chapters 01–09 were reopened and expanded in place. The chapter 10–11 content and original geometry plates are unchanged. The four source blobs listed in [SOURCES.md](SOURCES.md) were reopened on GitHub, and the inherited H36 implementation was preserved. No upstream Lean verifier was run and no repository changes were made. The supplied visual references were not remeasured; geometric results concern explicitly idealized constructions.

- `python -m pytest -q test_chapter_algebra_advanced.py` — 39 new cases, including parameterized cases for distinct chain lengths, interfaces and address depths.
- `python verify_all.py` — 89 atlas + 65 collective + 17 settlement = 171 passing cases. Counts include overlapping inherited checks, not independent discoveries.
- `python plot_advanced_chapters.py` — nine scientific vector diagrams.
- [Combined execution log](round2-combined.log); [task register](CHAPTER_INVESTIGATIONS.md).

## Audit and numerical limitations

1. Reflection-resolved signed traces initially had an incorrect expected split (5,1). A failed assertion prompted an independent fixed-word calculation: each reflection fixes two labels and has signed trace zero. The correct invariant traces are (3,3). The compressed spectra were independently checked. This is a correction to the initial hypothesis, not to Proof 26.
2. Floating-point subtraction of large unscaled H^16 root moments loses digits. Two modular integer-scaled path checks, a closed path-count argument and a direct sum of the 24 shortest paths avoid relying on that subtraction. Nonzero modular residue certifies a nonzero rational coefficient; modular equality alone would not prove equality over the rationals. Exact cancellation before order 16 follows from the path-length argument, and the filtered coefficient additionally reduces analytically to a rank-four matrix. The Origin onset is supported by the port support argument and modular witnesses.
3. Chapter 05's new uniform-perimeter stationary result uses a candidate cell-local norm nonlinearity, not Stage VII's saturation. Its stationary residual includes the empty exterior; stability is not asserted. Chapter 08's current optimum is restricted to a specified two-mode linear eigenspace. The geometric overlap comparators in Chapters 01–04 and 09 are not automatically native GFD dynamics.
4. Chapter 07's Hessian is derived from the inherited conditional Proof 27 action. The complete nonlinear constitutive response, source and normalization have not been obtained from H36. The finite-spacing symbol and independent periodic mesh test address the precise discrete action. The linearized Green function applies only about a nonzero affine background.
5. The archive uses dimensionless graph time/frequency, mathematical refinement levels, and the term low-acceleration regime. No claim about observing or accessing TetB is inferred from a hidden graph coordinate or a projected diagram.

## What the tests check

Each test has a research-purpose docstring. Symbolic formulas in the chapters are derived analytically and compared with independent graph diagonalization, matrix exponential, exact integer residues, finite differences, variational matrices, or geometric quadrature as appropriate. This is numerical and algebraic verification of the specified models, not a proof of their physical identification or an exhaustive mathematical verification by Lean.

## Archive integrity

All 256 local Markdown link targets and 39 SVG XML files were checked successfully.
