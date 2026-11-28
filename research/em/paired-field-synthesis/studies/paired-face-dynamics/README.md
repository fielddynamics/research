# Four coupled faces: an exact paired-register reduction of H36

> Synthesis audit: the A/B labels in the original paired algebra refer to **port-side groups**, not geometric ownership of every triangle. See the [corrected dictionary](../../chapters/01-foundations-and-dictionary.md). The original derivations are retained for provenance.

*Gravity Field Dynamics | Electromagnetic algebra research | November 2026*

The organizing unit is a **pair of corresponding Triforce faces**, not an isolated tetrahedral face. The eight constituent face structures are retained, but are indexed as four paired faces with two chamber amplitudes per channel. This note changes coordinates in the inherited Stage IX graph; it neither deletes dynamical modes nor adds an oscillator. The physical TIME-face identification and electromagnetic source dictionary remain hypotheses.

## Reading order

1. [Paired geometry and equations](PAIRED_FACE_ALGEBRA.md) — exact face-by-face interactions and Origin coupling.
2. [Resonance and readout](ORIGIN_RESONANCE_AND_READOUT.md) — exact transfer functions, reduced chains and observable modes.
3. [Electromagnetism and the TIME face](EM_AND_TIME_FACE.md) — polar/axial responses, the distinction between the collective scalar and a designated time face, and open research directions.
4. [Source register](SOURCES.md), [verification log](verification.log), [numerical observations](results.json).

![Paired face interactions](figures/paired-blocks.svg)

## Principal results

- Four face pairs, sixteen paired channels at this refinement: a pair stores two amplitudes, not one. H36 has 32 tile coordinates and four Origin coordinates.
- Exact inversion decomposition: 17 even and 19 odd dimensions. The scalar Origin reads the sum of four central pair sums; the polar triplet reads three contrasts of central pair differences. These are not the discrete coupling values 13, 17, 21.
- Each within-chamber face has the four-tile clique, and each distinct cross-chamber face pair has a rank-one tile coupling supported on just two channel addresses. The four paired faces therefore interact with each other.
- The full Origin-visible subspace has dimension 15: one three-mode scalar chain and three identical four-mode polar chains. Its orthogonal complement has dimension 21. Filtered external port histories resolve 11 more dimensions, leaving 10 invisible to both. Neither count is identified with the 21 contrast invariants of Proof 26.
- Closed-form frequency-domain response of every tile to each Origin coordinate, checked against the full original 36-coordinate matrix.
- A single linearly polarized contrast cannot give a nonzero axial moment; complex relative phases between nonparallel contrasts can. A scalar-plus-directional superposition supports a polar read. These are model observables, not a physical identification with Maxwell E and B.

## Reproduce

```sh
python -m pip install numpy sympy matplotlib
python verify_paired_faces.py
python plot_results.py
```

The verifier checks exact matrix identities using SymPy, including all 144 entries of the Origin resolvent and the orthonormal reduced chains. Numerical root and weight extraction is separately reported. No upstream proofs, original research or previous tests are changed; no new fitted constants. The inherited model itself is conditional on its chosen hoppings and Origin coordinates.
