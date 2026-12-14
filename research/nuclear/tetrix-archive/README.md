# Tetrix nuclear research archive

**38 studies of tetrahedral packing, the three Hadamard sweeps and nuclear binding energy**  
Field Dynamics Research · 14 December 2026 · Exploratory research

[Download the full archive (69.5 MiB)](https://raw.githubusercontent.com/fielddynamics/research/main/research/nuclear/tetrix-archive/Tetrix-Research.zip) · [Excel workbook](Tetrix-results.xlsx) · [Illustrated synthesis](../../exploratory/i-ching/tetrix-synthesis/Tetrix-synthesis.pdf) · [All 38 study summaries](../../exploratory/i-ching/tetrix-synthesis/#the-38-trials) · [Checksums](SHA256SUMS)

## Follow-up study on compression in TetB

[Five tests and derivations](../tetrix-compression/) · [Illustrated report](../tetrix-compression/Tetrix-compression.pdf) · [Download the complete follow-up](https://raw.githubusercontent.com/fielddynamics/research/main/research/nuclear/tetrix-compression/Tetrix-Compression.zip)

Under strict bottom-up filling, 192 uniquely minimizes the boundary between occupied and vacant regions after accounting for their sizes. Without that ordering, 64 and 128 tie it. The compression model allows early entry into the upper region. The study also tests the flywheel fraction 2/77 and compares the new energy estimates with the earlier results on the same mass data.

## What the studies found

The geometric question was whether filling a tetrahedron from its broad face could explain why 192 appears in the proposed TetB packing model. The nuclear question was whether that rule improves predictions of measured binding energies.

Three subdivisions give 64 tetrahedral cells. The fourth creates one new octahedral void inside each of those 64 cells. Along a tip axis, their centers occupy eight layers. Reading from the broad face gives the following cumulative counts.

| Layer from broad face | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New centers | 27 | 9 | 9 | 3 | 9 | 3 | 3 | 1 |
| Centers filled | 27 | 36 | 45 | **48** | 57 | 60 | 63 | 64 |
| Positions at four per center | 108 | 144 | 180 | **192** | 228 | 240 | 252 | 256 |

At the fourth layer the three large regions contain **64 + 64 + 64 = 192** positions. One region of 64 remains. Under strict height ordering, this is the only intermediate fill at which the middle Hadamard signal vanishes. A different arrangement with three occupied positions in every quartet gives the same total and can also silence that signal. The finest scale distinguishes them with dimensionless powers of 0 and 48.

The 63 nonzero addresses form 21 rotation triplets. Grouping them by scale gives the coupling polynomial **1 + 4s + 16**. Its signed values are 13, 17 and 21. Retaining the height in the polynomial counts the steps, while ties within a layer leave many possible orders. The [eight-layer derivation](../../exploratory/i-ching/tetrix-synthesis/Tetrix-steps.pdf) and [21-gate atlas](../../exploratory/i-ching/tetrix-gates/) explain the construction.

## How the energy estimates compare

Each estimate uses three measured neighbors to reconstruct a fourth binding energy. The table reports mean absolute error in MeV per target. The first two columns hold out different groups of the same nuclei. The last column tests additions to AME2020 using AME2016 neighbors.

| Model | By proton number, 1,728 | By neutron number, 1,728 | Later masses, 46 |
|---|---:|---:|---:|
| Shell reference | 0.311485 | 0.312490 | 0.433763 |
| Smooth control | 0.252600 | 0.250148 | 0.386645 |
| Completed three-sweep response | **0.247449** | **0.245311** | 0.380896 |
| Completed response with the 192 gate | 0.247536 | 0.245733 | 0.380893 |

The completed response uses separate proton and neutron inventories. It saved 5.15 keV per target against the equally parameterized smooth control in the proton split. The additional gate depends only on total mass number and gave no consistent gain. These comparisons reuse observations explored during development. The physical packing order and its possible role in decay remain open questions.

## Inside the download

- Start with the extracted **README.md** and the 16-page **synthesis/Tetrix-synthesis.pdf**.
- **studies/** contains the 38 study folders and an earlier coordinate atlas. The original notes, data tables, diagrams and code stay together.
- **synthesis/Tetrix-results.xlsx** indexes 11,193 score rows including controls and repeated samples. Filter by observable, units, sample and protocol before comparing errors. Eleven studies report other evidence without a pooled error.
- **tools/** contains the study index, matched benchmark, table builders and packaging scripts. The original studies include 329 Python files, with nine more in the package tools.
- The internal **SHA256SUMS** lists all 1,105 payload files. The workbook beside the ZIP is identical to the copy inside.

## Verify and reproduce

Download the ZIP, workbook and [SHA256SUMS](SHA256SUMS) into one directory. On Linux, verify both downloads and the extracted files with the following commands.

```sh
sha256sum -c SHA256SUMS
unzip Tetrix-Research.zip
cd Tetrix-Research
sha256sum -c SHA256SUMS
```

Use Python 3.10 or later with NumPy and SciPy. Run these commands from the extracted Tetrix-Research directory after verifying the files.

```sh
python -B studies/tetrix-steps/verify.py
python -B tools/matched.py
python -B tools/ledger.py
python -B tools/tables.py
```

The matched benchmark starts from stored geometric responses. See the [mass sources](../../exploratory/i-ching/tetrix-gates/SOURCES.md) and [comparison protocols](../../exploratory/i-ching/tetrix-synthesis/). The [compact replay](../../exploratory/i-ching/tetrix-synthesis/Replay.zip) is sufficient to rerun the matched comparison alone.
