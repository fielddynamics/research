# Do three neighboring vortices generate gravity?

*GFD Field Lab · Study 35 · Six coordinated experiments and an operator audit*

**The engine produces synchronized neighboring vortices and directed circuits through their shared center. The measured clock shifts and accelerations depend on the probe. The exterior clock signal fails a static AQUAL flux test over the measured interval.** We find collective circulation, with no demonstrated universal gravitational field.

Open **Experiments → Triad** or the standalone **GFD-Triad.html**. Start at t = 5.90, inspect the 21 directed edges, and switch off contact. Then cut the neighboring core bonds. The two controls separate the current pattern from the contact-sensitive rate. The lower panels compare native gate hopping with a designed hybrid, replay the 13 Pascal modes, and reproduce the conditional Paper 07 calculation.

## What the six experiments measure

| Investigation | Finding |
|---|---|
| [I Ching and Pascal launch](SELECTION35.md) | The equal-phase triple A012, A031, A023 excites the three off-axis cores at order t⁵ in current. Reflection reverses the orientation. Center and axial neighbor stay free of winding. |
| [Resolved circuits](CLOSURE35.md) | Of 400 samples through t = 8, all three cores wind in 229. A directed circuit passes through all three in at least 227. Both traversal orders exist in 219. |
| [Clock events](CLOCK35.md) | Restoring 36 neighbor core bonds moves the second parent B peak earlier by 0.000217 and its core peak later by 0.000309. With contacts off, 220 circuit samples remain while both phase rates equal one. |
| [Recursive dynamics](DEPTH35.md) | In four mesh refinements the matched two-mode direct coupling has rank one. The signed amplitude starts at order t and the symmetric partner at t³. |
| [Acceleration](PROBES35.md) | Two Pascal probes with matched vacuum motion give opposite changes in inward acceleration at t = 2. The sign of a pooled result can depend on the chosen probes. |
| [AQUAL geometry](AQUAL35.md) | The mean exterior flux decreases from 0.000802 to 0.000139 across two interior cuts of 83 cells. A 147-cell run gives a third value of 0.0000193. A calibrated static source gives equal flux. |

Each spatial cell carries two 64-amplitude chambers plus six axial sites. The default five-cell launch has total power 0.5625. The three neighbors are related by the rotation of the whole cluster. Their synchrony follows from the preparation. The controls remove both directions of the twelve internal octahedral bonds per neighbor, keeping diagonal terms, the shared center, the axial neighbor and all interface couplings. This also changes the spectrum. The AQUAL gain and the log-clock potential are readouts, with no imposed gravitational force in the evolution.

## From local winding to a cluster current

Each interface has 49 resolved links. Opposite directions on separate links can close a circuit through the center although the five-cell graph is a tree. At t = 5.90 the selected route crosses six interfaces and has minimum current 0.000106887. It is a simultaneous flow pattern. One cannot infer a particle travel time or a 21-step clock from its length. The route search certifies examples and can miss other circuits. Reflected launches use reflected site ordering to break ties.

On larger open diamond grids, sum the 49 currents before testing whole-cell reachability. Retain a directed bond when the net current exceeds 10⁻¹⁰. A closed walk exists when each of the three neighbors can reach the next in one cyclic ordering. A walk may repeat cells. Four simple 12-bond circuits away from the center provide a stricter check.

| Cells | Core bonds | Spacing | First walk | Walk samples through 24 | Simple circuit on route 7 |
|---:|---|---:|---:|---:|---:|
| 41 | Intact | 0.02 | 16.52 | 32 / 1200 | 31 |
| 41 | Intact | 0.01 | 16.51 | 65 / 2400 | 62 |
| 41 | Cut | 0.02 | 14.90 | 26 / 1200 | 26 |
| 83 | Intact | 0.02 | 19.12 | 24 / 1200 | 2 |

Raising the reachability threshold to 10⁻⁸ preserves these counts. No whole-cell walk appears through t = 8 in the tested 41- and 83-cell configurations. The mean oriented current along route 7 reverses with the mirrored input even in this early interval. An oriented average can be nonzero while individual edges oppose one another. The later onset shifts with boundary distance and survives cutting neighbor hopping. It cannot be attributed solely to the three core vortices.

## Is there a specifically three-body response?

An independent DOP853 integration evolves the exact real-linear perturbation and its matched vacuum. Use all eight on/off settings of the three neighbors in five cells. Write A(S) for the vacuum-subtracted inward centroid acceleration with subset S active. The change A(123) − A(∅) includes single and pair effects. To isolate dependence on all three switches, compute

    A(123) − A(12) − A(13) − A(23) + A(1) + A(2) + A(3) − A(∅).

Across five probe choices and four times, the largest absolute three-way difference was 1.74 × 10⁻⁸, compared with 5.87 × 10⁻⁵ for the largest all-on minus all-off change. Halving the stencil spacing changed the three-way differences by at most 5.80 × 10⁻¹⁰. The smaller entries should not be assigned reliable signs. This finite difference isolates dependence on the switches, which also affect the mode frequencies.

At t = 2, restoring the bonds gives +2.119 and −1.068 for A012 and A013 in millionths of a bond length per model time squared. In 17 cells the corresponding values are +1.953 and −0.982. The finite-perturbation and tangent results for the five-cell full-minus-cut changes agree within 2.49 × 10⁻⁸ in unscaled units. A smaller common component could coexist with the observed probe dependence.

## How the proposed determinant fits

The [revised synthesis](SYNTHESIS35.md) tests all seven sections of the supplied note. The [operator audit](SCHUR35.md) constructs a real, symmetry-preserving hybrid with 19 internal destinations of mixed exchange parity and two chamber transfers. The phase-speed ratio alone cannot diagnose equal coupling. The [exact Pascal reduction](PASCAL35.md) gives a separate 13-dimensional invariant space for the native linear cell and an explicit frequency-dependent hopping law. Its grade has constant trace 13. The same space remains closed under the native isolated nonlinear contact. Of the first power entering surrounding cells from either full-shell input, exactly three quarters escapes the neighbors’ local 13-dimensional spaces. Neither full-shell input produces the local winding detected for the three-tile TIME launch.

The main open experimental question is whether any autonomous read process can suppress cross-label transport while preserving circulation. The native matrix has 80 nonzero cross-label terms and 21 diagonal terms. An imposed diagonal filter yields equal magnitudes. Demonstrating that the dynamics generate such a filter would require measuring the full return matrix without inserting it into the evolution.

## Reproduce the audit

Use Node, Python, NumPy and SciPy. The browser test additionally needs Playwright and Chromium. Run from the source folder.

    python -B bundle.py
    node audit35.js
    node audit35.js --tracks
    OPENBLAS_NUM_THREADS=1 python -B audit35.py
    python -B triad35_browser_test.py

The short Node test checks the two archived CSV replays, reflected launch, reciprocal cuts, identities and cross-solver comparisons. The extended run repeats the trajectories. The Python audit recomputes the operator, mesh, AQUAL and tangent tables. The data35 folder contains the measurements. The long runs are separate from interactive playback.
