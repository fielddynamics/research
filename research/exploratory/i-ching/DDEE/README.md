# I Ching · DDEE research brief

**Latest — Study 36 · TIME pulse follow-up** · Field Lab v36 · Engine `c62b0f7`

[Read the 49-page companion](../GFD-Circulation-in-the-Octahedral-Core.pdf) · [With proofs · 55 pages](../GFD-Circulation-in-the-Octahedral-Core-With-Proofs.pdf) · [Diagrams and sources](../core-circulation/companion/README.md) · [Watch the pulse](../core-circulation/time-pulse/TIME-pulse.mp4) · [Download the data and code](../core-circulation/companion/GFD-Companion-Data.zip)

**A real pulse on A012 starts with zero current.** All twelve core currents later agree for 28 samples near time 53.05 and 17 near 76.18. In both intervals the two triangles and their perimeter wind in the same sense. The net flow between the triangles changes sign. [Compare the 45 samples](../core-circulation/time-pulse/waist.csv) or [see the reversal](../core-circulation/companion/art/exchange.pdf).

The [linear control](../core-circulation/time-pulse/verified.txt) also turns briefly. The [longer Pascal runs](../core-circulation/tank/README.md) use a different preparation and show transfer in both directions. A sustained hourglass and a gravitational field remain open.

## Recent experiments

| Question | Where to look |
|---|---|
| Which of the sixteen tiles turn? | [Pulse and mirror](../core-circulation/time-pulse/README.md) · [Launch table](../core-circulation/time-pulse/summary.csv) |
| How do core waves cancel? | [Six trigrams and six sites](../core-circulation/hex-check/README.md) · [Offline viewer](../core-circulation/GFD-Stellated-Core.html) |
| What can amplify or reverse the current? | [Chirality](../core-circulation/chirality-audit/README.md) · [Interfaces](../core-circulation/tank-interfaces/README.md) · [Replication](../core-circulation/tank-replication/README.md) |
| What has been tested about gravity? | [Drain](../core-circulation/drain-audit/README.md) · [Sources](../core-circulation/source-audit/README.md) · [Action](../core-circulation/action-check/README.md) |
| Where are all the follow-ups? | [Simulation guide and evidence](../core-circulation/README.md) |

## Study 36 · Cuo, Zong and the four gate blocks

Field Lab v36 · Engine source `c62b0f7` · [Full study](../gfd-engine/CLASSICAL36.md) · [Offline lab](../gfd-engine/GFD-Cuo-Zong.html) · [Exact results](../gfd-engine/data36/exact.json)

**The main finding is that power can enter rotating modes without forming a vortex.** The distinction matters for the proposed link between field closure, clocks and gravity.

### Results from the original five-cell study

- **Proved in the model.** The 21 projective labels split into 12 + 4 + 3 + 2. Cuo selects the first 16. At the first interface crossing, both Pascal inputs put 3/4 of the arriving power on those labels. On each off-axis port, 8/9 of that share enters rotating modes, giving **2/3 of the total**. The axial port has zero rotating share.
- **Measured in five cells.** The two full Pascal inputs each produced **0 of 400** samples with directed core loops. The three-tile TIME input produced **229 of 400**. Its lower symmetry allows three distinct amplitudes on a core triangle. Compare [signed](../gfd-engine/data36/signed1.csv), [symmetric](../gfd-engine/data36/symmetric1.csv) and [TIME](../gfd-engine/data36/triple1.csv) runs.
- **Correction to the throat proposal.** Symmetry singles out the signed Pascal direction. Its symmetric partner can mix with the even binary gates. The [constructed hybrid](../gfd-engine/SCHUR35.md) sends current through two modes. The native direct chamber map has rank eight.
- **Still open.** The simulations have yet to show a common clock slowdown, universal acceleration or a static exterior gravitational source. The [Paper 07 calculation](../gfd-engine/SYNTHESIS35.md) depends on physical inputs, including the proposed radiative correction.

**Earlier proposed experiment.** Hold launch power fixed and vary the input continuously from the signed shell to the TIME triple. Measure the first directed loop, both clock rates and the response of matched probes.

## Latest studies first

| Study | Question answered | Evidence |
|---|---|---|
| [36 · Cuo and Zong](../gfd-engine/CLASSICAL36.md) | Which symmetries control transfer and forbid core winding? | [Four ports and six runs](../gfd-engine/data36/) |
| [35 · Three neighbors](../gfd-engine/TRIAD35.md) | Do shared circuits produce universal acceleration? | [13-mode reduction](../gfd-engine/PASCAL35.md) · [AQUAL](../gfd-engine/AQUAL35.md) · [Data](../gfd-engine/data35/) |
| [34 · Rotation sectors](../gfd-engine/SECTORS34.md) | How can a symmetric cluster contain local circulation? | [22 + 21 + 21](../gfd-engine/GATES34.md) · [Data](../gfd-engine/data34/) |
| [33 · TIME clocks](../gfd-engine/TIME33.md) | Can winding and clock shifts occur separately? | [Clock tests](../gfd-engine/CLOCKS33.md) · [Data](../gfd-engine/data33/) |
| [32 · Octal π](../gfd-engine/WALK32.md) | When does the walk resolve a frozen flow? | [Step 41 and later reads](../gfd-engine/scan32/pi.csv) |

**Try it.** Download the [single-file lab](../gfd-engine/GFD-Cuo-Zong.html) and open it locally. Keep contact on and select port 1. Switch from **Signed Pascal shell** to **TIME triple** and compare the orange curve with the loop count.

[Earlier work and reproduction](../gfd-engine/ARCHIVE.md) · [Engine guide](../gfd-engine/README.md) · [I Ching overview](../README.md) · [Source history](../gfd-engine/engine-revisions.txt)

---

**For the next update** — Replace the brief and source revision above, prepend the new study to the table, and update the overview link in the same commit. Keep older study files at their current paths so citations continue to work.
