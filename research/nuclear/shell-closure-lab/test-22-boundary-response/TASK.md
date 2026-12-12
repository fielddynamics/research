# Task 22 · Can a face measurement detect an interior resonance?

**Completed · Can start alongside Task 21 · Linear response**

[Plan](../TETB_PLAN.md) · [Interior modes](../test-20-tetb-chamber/) · [Earlier full-cell elimination](../test-12-dynamic-throat/)

**Hypothesis.** An accessible surface drive can distinguish the chamber from the exterior-only graph. Four invariant fine directions respond to the added quadratic cost. Their visibility to a particular drive is unknown.

- [x] Form the graph Laplacian $L_\lambda=L_{\rm out}+\lambda M^TM$ with one signed incidence row in $M$ per interior contact. Verify the 12 independent rows and the four invariant combinations under simultaneous threefold rotation $Q$.
- [x] Define a four-column face read $F_{wi}=1$ if cell word $w$ omits digit $i$, zero otherwise. Normalize each column and retain the overlap matrix. Compare the common input, the three independent zero-sum inputs and a second read using only the extreme cells 000, 111, 222, 333.
- [x] Compare $F^T(zI-L_\lambda)^{-1}F$ at $\lambda=0,1$ using exact moments $F^TL_\lambda^jF$ first. Find the first differing moment for each read or certify equality by a rational identity. For two 64-state operators the first 128 moments suffice by Cayley–Hamilton on their direct sum.
- [x] Compute the rank of the reachable subspace after projection onto the four invariant interior directions. Report observable pole residues, grouping degenerate eigenvalues. Zero response to one symmetric drive need not imply zero response to all drives.
- [x] Check whether the repository's Stage VII or IX dynamics supply a justified map to these 64 amplitudes and the coupling range from Task 21. Document normalization, symmetry and any free parameters. A graph Laplacian by itself supplies neither a physical frequency nor a MeV conversion.

**Decision.** Require an explicit input and output with a nonzero difference that survives subtraction of the common mode. If the native map is absent, retain the result as a conditional graph prediction. If the reads are identical, state exactly which measurements cannot distinguish the models.

**Deliverables.** Reproducible matrices, visibility ranks, first distinguishing moments, response figure and a derivation or a precise account of the missing physical map.
