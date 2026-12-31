# GFD Field Lab research archive

**[Start with the latest findings and research index](../DDEE/README.md)** · [Engine guide](README.md) · [Downloadable full simulator](Hadamard-Field-Lab.html)

Download an HTML file and open it locally. The labs run offline. The reports include the mathematical assumptions and controls. The numbered evidence folders contain the measurements for each study.

| Study | Offline experiment | Illustrated report | Measurements |
|---|---|---|---|
| [36 · Cuo and Zong](CLASSICAL36.md) | [Register](GFD-Cuo-Zong.html) | [Four gate blocks](GFD-Cuo-Zong-Report.html) | [data36](data36/) |
| [35 · Three neighbors](TRIAD35.md) | [Triad](GFD-Triad.html) | [Circuits and gravity](GFD-Triad-Report.html) | [data35](data35/) |
| [34 · Rotation sectors](SECTORS34.md) | [Sectors](GFD-Sectors.html) | [Register decomposition](GFD-Sectors-Report.html) | [data34](data34/) |
| [33 · TIME](TIME33.md) | [Clocks](GFD-TIME-Lab.html) | [Vortex and rates](GFD-TIME-Report.html) | [data33](data33/) |
| [32 · Octal π](WALK32.md) | [Walk](GFD-Octal-Walk.html) | [Read order](GFD-Octal-Report.html) | [scan32](scan32/) |
| [31 · Octahedral core](CORE31.md) | [Core](GFD-Core-Lab.html) | [Core model](GFD-Core31-Report.html) | [evidence](evidence/) |

## Research map

| Material | Scope |
| --- | --- |
| [Earlier field-closure studies](../field-closure/) | Pascal selection, TIME, clock, stability and the 60-coordinate model |
| [Chinese triangle and I Ching](../pascal-synthesis/) | Parity, signed addresses, figures and concordance |
| [Face register](studies/gfd-face-register/) and [64-address dynamics](studies/gfd64/) | Four faces, 16 subchannels per face, atlas, trajectory checks and report |
| [Metrics](studies/gfd-metrics/) and [wave packets](studies/gfd-wave-packet/) | Lattice, propagation, controls and independent tests |
| [Engine studies](README.md) and [symmetry study](SYMMETRY26.md) | Geometry, evolution, linked cells, clocks, action, transmission and gravity tests |
| [Research priorities](studies/candidates/) | Four additional tests after Study 28 |
| [Stationarity](CLOSURE29.md), [continuous measurements](MONITOR30.md) and [octahedral core](CORE31.md) | Derivations, limits and six individual Study 31 investigations |
| [Electron mass check](PAPER31.md) | Paper IV calculation, assumptions and uncertainty |

## Measurements and reproduction

The [Study 31 evidence](evidence/) includes eight CSV trajectories with 8,001 samples each, six investigation outputs and check logs. The [earlier measurements](measurements/) include release-specific evidence, tests, raw arrays and extra runs. Studies 29 and 30 share the v30 evidence. The older v04–v06 data bundles are unpacked in their respective directories. The Study 20 retained-field arrays are under [additional/hold](measurements/additional/hold/). Some exploratory scripts refer to the original workspace layout. Use the commands in the corresponding study for the maintained reproduction path.

From this directory, run the following on a checkout with unmodified line endings. The archive check requires Python and Git. Numerical tests use the packages in the engine guide.

    python -B check_archive.py --index-only
    python -B check_archive.py
    OPENBLAS_NUM_THREADS=1 python -B audit36.py
    node audit36.js
    node core31_test.js
    OPENBLAS_NUM_THREADS=1 python -B window31.py --from-runs evidence

The quick index check verifies the latest study, the source revision, the order of the brief and links in the three entry points. The complete archive check also verifies the manifest, trajectory and source history.

The large [trajectory](measurements/emit/) contains 241 observations × 17 sites × 132 coordinates × 16 launches. The gzip parts preserve the original bytes, including its NumPy header. Reassemble it with the command below. The destination must be a new file.

    python -B check_archive.py --trajectory z.npy

[SHA256SUMS](SHA256SUMS) covers the published files in this directory except the manifest itself. [Engine revisions](engine-revisions.txt) lists the original local source commits. [History](history/) contains the source path list, original tree IDs and lossless reverse patches. The checker reconstructs all 36 tracked source trees in a temporary Git index. The research repository has its own commit history.

The simulations use dimensionless units. The six-axis coupling variants and links to physical constants remain research hypotheses. The numerical checks establish reproducibility within each model.
