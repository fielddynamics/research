# I Ching · DDEE research brief

**Latest — Study 36 · Cuo, Zong and the four gate blocks**<br>
Field Lab v36 · Engine source `c62b0f7` · [Full study](../gfd-engine/CLASSICAL36.md) · [Offline lab](../gfd-engine/GFD-Cuo-Zong.html) · [Exact results](../gfd-engine/data36/exact.json)

**The main finding is that power can enter rotating modes without forming a vortex.** The distinction matters for the proposed link between field closure, clocks and gravity.

## What changed

- **Proved in the model.** The 21 projective labels split into 12 + 4 + 3 + 2. Cuo selects the first 16. At the first interface crossing, both Pascal inputs put 3/4 of the arriving power on those labels. On each off-axis port, 8/9 of that share enters rotating modes, giving **2/3 of the total**. The axial port has zero rotating share.
- **Measured in five cells.** The two full Pascal inputs each produced **0 of 400** samples with directed core loops. The three-tile TIME input produced **229 of 400**. Its lower symmetry allows three distinct amplitudes on a core triangle. Compare [signed](../gfd-engine/data36/signed1.csv), [symmetric](../gfd-engine/data36/symmetric1.csv) and [TIME](../gfd-engine/data36/triple1.csv) runs.
- **Correction to the throat proposal.** Symmetry singles out the signed Pascal direction. Its symmetric partner can mix with the even binary gates. The [constructed hybrid](../gfd-engine/SCHUR35.md) sends current through two modes. The native direct chamber map has rank eight.
- **Still open.** The simulations have yet to show a common clock slowdown, universal acceleration or a static exterior gravitational source. The [Paper 07 calculation](../gfd-engine/SYNTHESIS35.md) depends on physical inputs, including the proposed radiative correction.

**Next experiment.** Hold launch power fixed and vary the input continuously from the signed shell to the TIME triple. Measure the first directed loop, both clock rates and the response of matched probes.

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
