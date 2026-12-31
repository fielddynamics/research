# Circulation in the Octahedral Core
## Editorial and verification record

This revision covers the three-chapter I Ching companion. It retains the monograph's six-by-nine-inch format, 18 sections, opening summaries and reading direction. The original 41-page manuscript and both repositories are unchanged. Nothing was published.

| Chapter | Prose words | Reading pages | With proofs | Additional derivations |
|---|---:|---:|---:|---:|
| The Geometry of a Reading | 2,962 | 5–20 | 5–21 | 4 |
| How the Core Carries Current | 2,746 | 21–32 | 22–35 | 5 |
| A Pulse on the TIME Face | 2,958 | 33–47 | 36–53 | 6 |

The counts use the shared reading path in printed order, including the short explanations, chapter lead and pull quote. They omit navigational rows, headings, proofs, maths notation, figures, tables, captions and references. LaTeX tokenisation can change the count slightly. The script and counts by section are included.

## Decisions

Four AI roles worked on the book. The lead editor handled architecture, history, figures and production. A physics author rewrote the text. A referee checked the proofs and reconstructed the numerical experiment independently. A separate reader began with the original companion without the outline or answers. The final uninterrupted reading was a repeat by the same AI reader. It took place before the final tightening of the gate discussion and the addition of the closing illustration. The referee rechecked those changes. There was no human undergraduate test.

- One example now runs from the six lines of the Cauldron to a measurable prediction for its mirror. The historical sources establish the figures and the binary analogy. Pairing heights, choosing a tile and evolving it are modern operations.
- The cube contains both tetrahedra. TetA contains 000. From Earth the six outer children and six inner sites project to separate hexagons. The two orbit arrows follow the same turn, while the reflected step goes against it.
- Chapter 2 follows the first signal through A003 and B112. The proof edition calculates the leading core power as 13t⁴/3. Equal power alone fails to fix the phase of a control.
- The experiment now precedes the proposed extensions. The manuscript distinguishes twelve-bond alignment from an axial moment, waist transfer from surface current, and the 134-coordinate pulse run from the 128-coordinate gate construction. The reader independently reconstructed the sign prediction and a case where winding alone misses a reversed edge. Pages 42–44 of the reading edition are the densest passage.
- Added the line-pair calculation, the two-step response and a closing mirror comparison. The subdivision and reflected-orbit diagrams were redrawn. The 22 numbered figures are vector graphics. The archival triangle and cover mark are separate.

## Source control and historical checks

- [Monograph](https://github.com/fielddynamics/gfd-monograph/tree/2e80370d5a972569e3e9f2aa270ad6c5126e05a6) at 2e80370d5a972569e3e9f2aa270ad6c5126e05a6. The first-person passages draw on the coupling chapter's chamber question and the readings chapter's account of the oscillator and eight tips.
- [Pinned research](https://github.com/fielddynamics/research/tree/98013234489e4c24342d0beb82bc2d918c93041a/proofs) at 98013234489e4c24342d0beb82bc2d918c93041a. All 32 registered sources verified. The proofs directory has no changes between this pin and the research snapshot used below. The register's corrections were already present.
- [I Ching research](https://github.com/fielddynamics/research/tree/93ad01ed681d9527fd182a6f973bec87cd28837d/research/exploratory/i-ching) at 93ad01ed681d9527fd182a6f973bec87cd28837d. This later revision supplies the experimental sources. The referee map gives individual proof passages, Lean declarations and engine paths.
- Checked the lower and upper trigrams in [Ding](https://zh.wikisource.org/wiki/周易/鼎), the family passage in the [Discussion of the Trigrams](https://zh.wikisource.org/wiki/周易/說卦), the [Leibniz–Bouvet correspondence](https://archive.swarthmore.edu/leibniz-bouvet/index.html) and the attribution of the [Chinese arithmetic triangle](https://math.ntnu.edu.tw/~horng/letter/hpmletter22%282%29.pdf#page=5). The date of the reproduced printing remains unknown.

## Verification

The Volume I test run collected 139 tests, with 138 passing and one skipped because no review-only theorems remain. Both reference builds ran for the real chapter IDs readings and coupling in prose and proof form. The companion has its own build. The supplied source kit rebuilt its two complete editions, including the regenerated diagrams. Both passed the page bounds, figure label, contents link and bookmark checks. Both were visually inspected. The formal check consisted of source and audit inspection. No Lean build was run and no formal source was edited.

The engine regenerated the launch table and trajectory CSV byte for byte. The independent integration reproduced all eight archived arrays. A further direct reconstruction from the geometry agreed with the engine's six core amplitudes within 4.99 × 10⁻¹² at their common times. The twelve-bond test passed at 45 of 32,001 samples, in two groups of 28 and 17. It also passed 36 times with the contact force removed. The linear control changes the first group's direction. These are sampled intervals, with no inference about an exact crossing time.

## Research questions

1. Do independently evolved sites at more than one radius show a narrowing core and sustained circulation after the pulse?
2. Can the gate-level transfer reproduce the measured reversal between triangles without prescribing a matched coupling or angle?
3. Can a physical clock and probe law yield a common acceleration? The tested exterior flux ratio of about 0.173 fails the source-free equality for that trial field. Neither the determinant nor the single-cell run fixes Newton's constant.

The full chapter spines follow. The source kit adds the referee map, paragraph outline, independent reader tests, editable diagrams, numerical evidence and logs.
# Chapter spines and editorial decisions

Follow one pulse with a familiar name. Total power on a face loses information. An address recovers the missing position, equations determine what the pulse excites and the complete current record tests what turned.

| Chapter | Inheritance and question | Decisive result | Conditions | Open issue and handoff |
|---|---|---|---|---|
| 1 | A marked triangle. How can six lines locate it? | Pair heights and change one digit by XOR. The Cauldron gives A012. Reflection reverses the sign. | Bottom first, Volume I parity, engine addressing | Static data leave motion open. Chapter 2 uses the address in the surface matrix and the three-cycle in the symmetry test. |
| 2 | A012 and the inner hexagon. Which measurements distinguish a circuit? | Two links explain onset. Summing currents eliminates four Fourier powers. Keep individual signs too. | Isolated corner cell, equal internal weights, below capacity, viewed from Earth | Asymmetry permits a turn. Chapter 3 tests when it occurs with moment, winding and current thresholds. |
| 3 | A sign, a launch and a test. Is circulation sustained? | Test sixteen positions. Two short groups of samples agree on all twelve bonds. Same turn, opposite waist flows. | One unit launch at a time, fixed couplings and sampling grids | Six sites cannot give a radial profile. The exterior flux check tests a separate source. A sustained hourglass and universal acceleration remain open. |

## Chapter 1 · The geometry of a reading

Trigram parity gives two tetrahedra. A sign pattern on one leaves its complement inseparable. Reading both restores the record. Two more choices locate a pulse within a face. Converting paired lines to a tile word distinguishes mirror positions.

Starting with Walsh signs, tetrahedra, gates, orbits, Pascal parity and finally a hexagram leaves a transform unused through several changes of scale. Starting with the Cauldron earns the first geometry theorem in section two. Returning to the trigrams serves a purpose. First they locate corners and then a tile.

| Section and word allowance | Entry and decisive inference | Source and example | What breaks if removed |
|---|---|---|---|
| The eight trigrams · 250 | Turn a line into a wall choice. | Ding, Leibniz, Fig. 1.1 | Read Wind bottom first and see why the rows matter. |
| Two tetrahedra in one cube · 480 | Two changes are the only nonzero even distance in three bits. | P01 and P04, Figs. 1.2–1.3 | Regularity, uniqueness and distinction of the two projected hexagons. |
| What the Hadamard table recovers · 540 | Complementary patterns coincide up to sign on one tetrahedron. | P17 and the oscillator account | Recover 5 and 2 from 7 and 3 and identify what a snapshot omits. |
| Sixteen triangles on a face · 620 | Two divisions yield channel and tile. Group means leave three contrasts. | P23, P26, P37, MODEL, Fig. 1.4 | Locate the mirrors and distinguish a trace from a dimension. |
| Two trigrams at one address · 650 | Pair the heights, invert XOR, compare the turn with spatial rotation. | P26, Studies 34 and 36, Figs. 1.5–1.6 | Return from 012 to Wind and Fire. Distinguish tile, face and gate. |
| The signed Pascal shell · 400 | Squaring modulo two separates binary weights. | Chinese triangle, multinomial identity, Figs. 1.7–1.8 | Compute the two signs without assigning a force. |

## Chapter 2 · How the core carries current

Every core site has four neighbours. Relative phases determine current. A012 reaches the core in two steps. Summing currents can hide opposing arrows. Symmetry gives a control and the winding test a stricter measurement.

An operator-first route through the 134 entries, symmetry, modes, bond law, projection and test delays a physical meaning for the sign. The selected route gives a conserved current before writing the full matrix. Wave 2 shows why a second measurement is necessary.

| Section and word allowance | Entry and decisive inference | Source and picture | What breaks if removed |
|---|---|---|---|
| The two sides of the core · 310 | Restore the two planes. | P01 and hexagon audit, Fig. 2.1 | Enumerate six single and six double steps. |
| From amplitude to current · 420 | Resolve a neighbour along a clock hand. | Real symmetric evolution, Fig. 2.2 | Reverse the current and recover conservation. |
| The equations of one cell · 760 | A column vanishes. Two neighbours contribute at second order. | CORE31 and VOID31, Fig. 2.3 | Explain fourth-order power, the norm bound and the extra directions. |
| The six waves of the hexagon · 500 | Sum both step types. Orthogonality removes mixed terms. | Hexagon audit, Fig. 2.4 | Explain how wave 2 can circulate with zero axial moment. |
| What a turn preserves · 410 | Symmetry of both equations and data survives by uniqueness. | Study 34 and corner model | Compare a uniform face with one tile. |
| How to recognise a vortex · 330 | Winding can conceal a reversed step. | Pulse analysis, Fig. 2.5 | Use three windings and twelve signs subject to numerical floors. |

## Chapter 3 · A pulse on the TIME face

Reflection predicts how the sign map must change. Almost equal moments hide very different currents. The direction of turn and current across the waist are independent questions. The control isolates how much the nonlinear term explains.

Opening with the determinant and field proposal risks treating a constructed operator as part of the pulse simulation. The selected order lets a surprising pair of samples carry the argument before extending it to the separate proposals.

| Section and word allowance | Entry and decisive inference | Source and picture | What breaks if removed |
|---|---|---|---|
| The sixteen launches · 250 | Change position alone. | Launch table, Fig. 3.1 | Compare large stored power with a resolved turn. |
| The mirror experiment · 330 | Reflection reverses the signed moment. | Cell symmetry, Fig. 3.2 | Predict ten zeros and distinguish a coherent sum from independent trials. |
| Two short intervals · 440 | Inspect signs at almost equal moments. | High-resolution amplitudes, Figs. 3.3–3.4 | Reconstruct a triangle advance and count sample spacings. |
| The current across the waist · 340 | Subtract downward from upward flow. Balance the surfaces separately. | Waist record, Figs. 3.5–3.6 | Explain reversal with unchanged winding. |
| Which mechanism is sufficient? · 990 | Remove contact. Examine distinct register proposals. | Linear control, Studies 35–36, action audit | Explain what interference suffices for and what the determinant assumes. |
| From the core to an exterior field · 510 | Compare two enclosing surfaces. | Fig. 3.7, drain audit, AQUAL35 | Identify missing spatial and gravitational tests. |

Each exit above doubles as a removal test. The proofs add intermediate geometric, matrix and symmetry calculations to the common text. Personal material is confined to the documented chamber question and oscillator work. The historical sources supply a reading of lines and an arithmetic tradition. The model is contemporary.
