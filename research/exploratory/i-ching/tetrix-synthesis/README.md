# Tetrix, the eight layers and the test at 192

**38 studies · 14 December 2026 · Exploratory nuclear research**

[Read the illustrated synthesis](Tetrix-synthesis.pdf) · [See all 38 trials](#the-38-trials) · [Eight layers](Tetrix-steps.pdf) · [21 gates](../tetrix-gates/) · [Matched scores](matched.csv)

A four-way subdivision gives **64 centers** after three steps. Along a tip axis they occupy eight layers. The first four layers from the broad face contain **27 + 9 + 9 + 3 = 48 centers**. If each center holds four units, this completes three regions of 64 positions each.

**64 + 64 + 64 = 192.** The remaining region has 16 centers and 64 positions. This conclusion depends on the height rule, the chosen axis and the four-unit convention. Identifying the fourth corner tetrahedron with a time face or a physical escape route requires another argument.

[Full research archive and summary](../../../nuclear/tetrix-archive/) · [Excel workbook](../../../nuclear/tetrix-archive/Tetrix-results.xlsx)

## What survived the mass tests

Each forecast uses three measured neighbors to estimate the fourth binding energy. The entries below are mean absolute errors in MeV per target. The proton and neutron columns score the same nuclei with different training exclusions. The later test trains on 1,911 eligible AME2016 cells and uses three old neighbors for each new AME2020 target.

| Estimator | Held-out Z, 1,728 | Held-out N, 1,728 | Later, 46 |
|---|---:|---:|---:|
| reference | 0.311485 | 0.312490 | 0.433763 |
| refit_shell | 0.286650 | 0.286311 | 0.433763 |
| offset | 0.267693 | 0.266183 | 0.404316 |
| smooth | 0.252600 | 0.250148 | 0.386645 |
| no_contacts | 0.250239 | 0.247415 | 0.377665 |
| completed | 0.247449 | 0.245311 | 0.380896 |
| completed_gate | 0.247536 | 0.245733 | 0.380893 |
| up | 0.267022 | 0.263117 | 0.382273 |
| down | 0.277963 | 0.273033 | 0.408841 |

The completed model saves **5.15 keV per target** relative to the same-size smooth control in the proton split. It wins on 971 of 1,728 targets and in 8 of 11 proton bands. Removing contact terms increases this error by 2.79 keV, but improves the later score by 3.23 keV. The explicit 192 gate brings no consistent gain.

For the 1,410 targets at A ≤ 192, proton-split errors are 0.343689 for the reference, 0.276269 for the smooth control, 0.271227 for the completed model and 0.271350 MeV with the gate. The seven differences **centered** on 192 have target A = 194. There the gate saves 2.47 keV against the shell baseline in study 38 and costs 2.65 keV when added to the completed model. The local sign depends on the comparison.

Earlier 1,732-case runs included four cells above the gate model’s 256 limit. The matched run removes them from both training and testing. All model comparisons are exploratory because these targets informed multiple choices.

### How to read the model names

- The forecast quantity is D = B(Z,N) − B(Z−2,N) − B(Z,N−2) + B(Z−2,N−2). A forecast error in D equals the error in total binding reconstructed from the three known masses. The later test also allows reversed steps.
- The reference fixes the symmetry coefficient at 23.29 except on the later split. The refit estimates symmetry and absolute neutron excess together. Both use shell sharing. The offset adds the mixed difference of ZN/4, and smooth adds the mixed difference of A³/24, equal to A−2 for the ordinary step.
- The completed model replaces this smooth slope by the full three-sweep response. It encodes separate proton and neutron pairs, averages over species order, and permits repeated occupancy. It uses the four-port boundary from the [Hadamard return](https://github.com/fielddynamics/research/tree/main/proofs/hadamard-vortex-return). The no_contacts control removes the contact and port penalties. The up and down rows score partial products of the three digit filters using weights 13, 17 and 21.
- The additional gate is a separate function of A. It averages middle power over ties at the current height. Study 38 adds this term to the shell reference. The matched comparison adds it to the completed model. A coefficient is fitted on the training set.
- The matched script fits bulk terms by least absolute deviations, then fits the remaining terms to residuals. Each held-out band spans ten values. Training excludes all cells touching the band or its lower four-value buffer. The replay verifies the reference against the archived predictions.

## The step-counting polynomial

Pair lines (1,4), (2,5), (3,6) of a six-line hexagram. Encode each as 2a + b, where a and b are the paired bits. Height is the bitwise OR of the trigrams. The layers from the tip contain **1, 3, 3, 9, 3, 9, 9, 27** centers. The height matches contact-graph distance. Hamming distance counts only the number of changed digits.

Cycle all nonzero digits together. The tip stays fixed and 63 addresses form 21 triplets. Write z for height and u for the number of changed digits. Fix the leading nonzero digit by rotation and allow each remaining digit to be either zero or any of three nonzero letters.

    P(z,u;s) = uz + s uz²(1 + 3uz) + uz⁴(1 + 3uz)(1 + 3uz²)
    P(1,1;s) = 1 + 4s + 16
    1 + 3P(1,1;1) = 64

The three groups span heights 1, 2–3 and 4–7 respectively. In the spectral calculation the first term represents one invariant contrast. The fixed center is counted separately. The three values 13, 17 and 21 are signed traces. The extended polynomial counts layers while leaving 78,382,080 orders even if only complete triplets enter.

At three levels the recursive read retains 3 + 12 + 48 differences plus one common sum. Rotation reduces these to 1 + 4 + 16 contrasts. The 21 projective gates form another basis of that invariant space. For strict height order the middle power first returns to zero at 16 centers from the tip or 48 from the face. All tied choices obey the same rule. In the full 256-site problem, 48 complete quartets and 64 three-quarter fills give finest powers of **0 and 48** respectively. These are dimensionless.

### A test that separates total count from species

At the same A, any additive gate term depending only on A cancels when comparing two chains. Study 38 found an excess of +0.523433 MeV at Os-192 and −1.082760 at Pt-192 using five masses per chain. A candidate proton–neutron placement rule must explain their **1.606193 MeV** difference without tuning to those two chains. This is a target for further research. The analysis establishes no universal instability threshold at 192.

## Data and reproduction

- [All 38 summaries](trials.csv) and [original Markdown notes](Study-notes.zip). Relative links inside the original notes refer to their full study folders.
- [Score ledger](Scores.zip) with 11,193 rows, including controls and repeated samples, and [individual errors, bands and fold coefficients](Fits-and-errors.zip). The notes archive includes a workbook builder.
- [Compact Python replay](Replay.zip). Extract and run the commands in its README using NumPy and SciPy. It includes the model surfaces and AME extracts needed for the matched comparison.
- [Layers in both directions](layers.csv), [all 21 gates](linear_gates.csv), [geometry proof](../tetrix-gates/) and [AME sources](../tetrix-gates/SOURCES.md).

The ledger covers 27 studies with numerical MAE tables or reconstructible mean errors. The other eleven give geometric results, sign counts, bounds or individual examples. A zero in MAE_rows means no pooled score. Compare rows only within the same observable, units, sample and protocol. Archive filenames are relative to studies/. The line number includes the CSV header. Fold-level diagnostics stay in the original studies.

## The 38 trials

### 01 · Why 192?

**Does removing one corner minimize the exposed boundary?** The minimum nonzero cut has three edges. A complete 64-site corner and its 192-site complement both attain it. The same theorem includes smaller corners.

For 180 masses at A = 192–208, Paper XIII, liquid drop and three-scale errors were 0.288854, 0.034972 and 0.070902 MeV per nucleon.

### 02 · Reaching the throat

**Must the fourth region touch the central gate immediately?** If its three outer parts fill first, 48 more positions remain available after 192. The central 16 can stay vacant through 240.

The curves cross near 208. The N = 126 contrast in alpha Q is +3.052 MeV. Neither observation determines a decay rate.

### 03 · Alpha transfer

**Can an adjacent pair of alpha energies isolate packing?** The difference cancels every correction depending only on A. Proton and neutron information survives.

On 103 heavy contrasts, a shell term reduced the bulk MAE from 0.549591 to 0.479479 MeV.

### 04 · Oriented circulation

**Can a circulating phase distinguish a tie?** A signed response distinguishes cases with equal undirected contact scores. Its value changes with the orientation convention.

On 103 contrasts, the oriented phase at π gave 0.545437 MeV versus 0.549591 for bulk.

### 05 · Hamming distance

**Does changing a digit reproduce physical contact?** One changed digit can represent a short or long step. The starting end matters for the proposed energy.

On 103 contrasts, one tip gave 0.542162 MeV and three tips gave 0.663898.

### 06 · Helium quartets

**What does a whole quartet explain?** At multiples of four the cut calculation favors complete quartets. Measured excess binding relative to free alpha particles changes sign.

Be-8 gave −0.091840, C-12 +7.274748 and O-16 +14.436666 MeV. Twice the carbon excess overshoots oxygen by 112.83 keV.

### 07 · Zinc as a missing entry

**Can masses reconstruct the labels in a full block?** With Zn-64 withheld, ten lists had graph witnesses. Balanced distance scores give zero for B(Ni) − 2B(Cu) + 2B(Ga) − B(Ge) at A = 64.

The measured combination is −0.399651 MeV. The ledger separates the fitted residuals from forecasts.

### 08 · Static loops

**Does a stationary current resolve the zinc ambiguity?** All nine isobars reach the same maximum loop score, so a fitted coefficient cannot separate them.

Leave-one-out MAE was 0.394614 MeV with or without loops. The global alternative gave 0.549379.

### 09 · Tile values and π

**Does first-visit order improve a frozen read?** Adding one position can revalue occupied tiles. The π schedule and the Walsh transform perform distinct operations.

Step one, 871 cells, rose from 0.459343 to 0.465965 MeV. Step two, 467 cells, rose from 0.685740 to 0.711070.

### 10 · Plate 06 completion

**Can three triangular motifs determine a center?** Equal Walsh power forces a center under the stated sign assumptions. Several filling paths still give that final pattern.

The comparison picks Ni at 64. At 192, Po trails Os by 34.075 MeV of total binding.

### 11 · Signs from contacts

**Can incoming links set the state of a step?** The trial assigned s = m − 2 for one, two or three occupied links. It tested the direction of a gap change.

On 1,695 nonzero neutron cases it got 857 signs right. Always predicting positive got 835.

### 12 · Contact return

**Does the sign survive in a gap forecast?** An A-only model must give equal raw gaps to different isobars. The empirical median gives a 0.587082 MeV lower bound in that class.

On 551 neutron gaps the richer baseline gave 0.562674 MeV. The contact return gave 0.563282.

### 13 · Species at contacts

**Do unlike neighbors matter?** Separating proton and neutron labels helped one contrast and weakened another. A scalar fill hides that distinction.

On 404 isobar cases MAE fell from 1.7217 to 1.5429 MeV. On 551 neutron gaps it rose from 0.5627 to 0.5642.

### 14 · Phase and species

**Does extra phase resolution help?** The eight-read version improved on the four-read version. The simpler unlike-contact term remained stronger.

On 404 isobar cases the phase variants gave 1.6973 and 1.5898 MeV versus 1.5429 for contacts.

### 15 · Distance to a gate

**Do internal and external links carry different information?** The three incoming corner labels are 21 apart in the base-four listing. Splitting link types improved the isobar prediction.

On 404 isobar cases the control gave 1.0616 MeV and the split gave 0.9846.

### 16 · Topology as selector

**Does the invariant read choose one packing?** On all 22 ties tested it selected the smallest central occupancy. The choice persisted for all three signs.

This is a geometry test. It cannot identify the value of s from the selected arrangement.

### 17 · Comparison with Proof 32

**Can the fourth region improve a three-neighbor estimate?** Keeping every corner of the mass difference within 192–256 leaves 295 eligible cases.

The shell reference gave 0.169445 MeV and the packing correction gave 0.169467. This subset is easier than the full sample.

### 18 · Sphere packing

**Can tangencies realize the contact graph?** Equal spheres realize the assumed contacts. That construction provides no independent conversion from tangency to energy.

The balance term gave 0.169458 MeV on 295 cases versus 0.169445 for the shell reference.

### 19 · One vortex per face

**Can several settings resolve signals behind one face?** With the specified signed couplings, five settings supply enough independent observations to resolve 64 coordinates.

The test establishes observability in the model. It has no fitted MeV output.

### 20 · Braided channels

**Can 16 windings retain information about orientation?** A phase-sensitive observable distinguishes mirror arrangements that a symmetric scalar cannot distinguish.

The result assumes access to the relative phases of the three-state windings.

### 21 · Core access

**Does observing the center recover the whole register?** A single central observation misses cyclic components. Three specified contacts allow complete recovery under the read protocol.

This tests which inputs are visible. The Hamiltonian still needs a rule assigning binding energy.

### 22 · Energy of a responsive face

**Does an additional quartet change the core enough?** The fifth quartet reaches the core. The allowed response is too small for the heavier alpha chain.

Ge-64 exceeds four O-16 nuclei by 35.367494 MeV. The proposed response supplied only 7.052 to 7.871 MeV.

### 23 · Twelve alpha-chain masses

**How does the helium and oxygen calibration transfer?** The vortex estimate underbinds the Ne-20 to Ge-64 sample. Models with measured neighbors use additional information.

Total MAE on 12 cases was 20.716198 MeV for the vortex, 2.500042 for liquid drop and 1.137639 for Test 86.

### 24 · Inventory replay

**Does transmission preserve an existing forecast?** All 2,548 noiseless inventories replayed. With 1% noise and 64 samples, 25,110 of 25,480 trials recovered the inventory.

The Test 86 step-two MAE stayed at 0.311398 MeV on 1,732 cases. Recovery preserves the estimator’s errors.

### 25 · Circular gate

**Does an incircle give a useful response?** A radius one third of the triangle height gives a dimensionless filter. Its effect depends on the calibration.

On 1,732 targets the fixed baseline moved from 0.311398 to 0.305901 MeV. The refitted version moved from 0.286767 to 0.286296.

### 26 · Three circular reads

**Does filtering each digit remove the light-nucleus error?** The three filters make a small additional change. The restricted shell model still has a large error floor near the diagonal.

Fixed calibration gave 0.304585 MeV on 1,732 targets. The restricted Ne-20 to Ca-40 floor was 1.094971.

### 27 · Reciprocal return

**Can feedback beat smooth changes in mass number?** The return improves the refitted shell estimate. Counting and smooth controls explain more of the gain.

On 1,732 targets the return gave 0.27901 MeV, the count 0.27701 and the smooth control 0.252317.

### 28 · Relative rotation

**Does rotating one species improve the mixed signal?** Including a constant mixed term and a relative rotation made the comparison competitive with the smooth control.

MAE was 0.249455 MeV on 1,732 cases and 0.377602 on 46 later masses.

### 29 · Equilibrium

**Can attraction choose the relative placement?** Attraction favors shared positions in the unphased model. This choice differs from the rotated placement.

The offset and attraction variant gave 0.257850 MeV on 1,732 cases, above the rotation result.

### 30 · Shared frame

**Can matching moments resolve orientation?** Equal second moments select a representative among many ties. The mass test barely distinguished two frame choices.

On 1,732 targets the three-digit rule gave 0.257684 MeV and the volume rule 0.257766.

### 31 · Tetrix contacts

**Do four occupied tiles have to sit at corners?** The constrained and free arrangements differ. Twelve free minima compete with one fixed-tip solution under this restriction.

Free and fixed gave 0.246940 and 0.246595 MeV on 1,732 cases. Later they gave 0.380104 and 0.381422.

### 32 · Four-port return

**Does the sign of the reflection select the geometry?** A contrast constraint alone does not force four corner sites. Reversing the reflection changed the score slightly.

On 1,732 targets the Proof 31 convention gave 0.246966 MeV and the reversal 0.246579.

### 33 · Order of the sweeps

**Does observing the intermediate states help?** With 13, 17 and 21 as trial weights, bottom first beats top first. Waiting for the completed read improves further.

The 1,732-case MAEs were 0.266973, 0.277805 and 0.246966 MeV, respectively.

### 34 · Feedback among sweeps

**Can the three observations condition one another?** A simultaneous equilibrium couples them without a time sequence. The preferred variant changes across samples.

Completed plus feedback difference gave 0.249652 MeV on 1,732 cases and 0.376145 on the later 46.

### 35 · Octahedral voids

**How much reaches the root?** At depth three, direct root contacts see 12 positions. Local differences and a common sum recover all 64.

Adding total trapped power increased the 1,732-case MAE from 0.246966 to 0.247910 MeV.

### 36 · Resonant clock

**Does perfect transfer fix the echo?** Both the timed and padded static networks transfer the register. A depth-three round trip gives 13 for the first and 21 for the second.

The mean operator gives 17. This result uses a phase reference and does not fix a MeV scale.

### 37 · Counting the steps

**Can a polynomial record the eight layers?** The generating polynomial counts 21 triplets. Strict height order gives one internal middle-scale zero, at 16 centers from the tip or 48 from the face.

A quartet per center maps the second result to 192. The ordering within a layer remains free.

### 38 · The 21 gates

**Is the 192 gate a general energy correction?** Four of the 21 centered linear gates activate the middle scale. The proposed large-region gate belongs to the other 17.

Shell plus face raised MAE from 0.311485 to 0.311972 MeV on 1,728 targets. In seven centered cases it fell from 0.181812 to 0.179346.
