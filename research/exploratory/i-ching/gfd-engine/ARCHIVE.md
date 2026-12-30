# GFD Field Lab research archive

Start with the [engine guide](README.md) and [Study 31](CORE31.md). Download the folder and open **Hadamard-Field-Lab.html** locally. Under **Experiments → Core lab**, select **Inspect t = 1** to reproduce the single-triangle launch. The [standalone core viewer](GFD-Core-Lab.html) works offline too.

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

The [current evidence](evidence/) includes eight CSV trajectories with 8,001 samples each, six investigation outputs and check logs. The [earlier measurements](measurements/) include release-specific evidence, tests, raw arrays and extra runs. Studies 29 and 30 share the v30 evidence. The older v04–v06 data bundles are unpacked in their respective directories. The Study 20 retained-field arrays are under [additional/hold](measurements/additional/hold/). Some exploratory scripts refer to the original workspace layout. Use the commands in the corresponding study for the maintained reproduction path.

From this directory, run the following on a checkout with unmodified line endings. The archive check requires Python and Git. Numerical tests use the packages in the engine guide.

    python -B check_archive.py
    node core31_test.js
    OPENBLAS_NUM_THREADS=1 python -B window31.py --from-runs evidence

The large [trajectory](measurements/emit/) contains 241 observations × 17 sites × 132 coordinates × 16 launches. The gzip parts preserve the original bytes, including its NumPy header. Reassemble it with the command below. The destination must be a new file.

    python -B check_archive.py --trajectory z.npy

[SHA256SUMS](SHA256SUMS) covers the published files in this directory except the manifest itself. [Engine revisions](engine-revisions.txt) lists the original local source commits. [History](history/) contains the source path list, original tree IDs and lossless reverse patches. The checker reconstructs all 31 tracked source trees in a temporary Git index. The research repository has its own commit history.

The simulations use dimensionless units. The six-axis coupling variants and links to physical constants remain research hypotheses. The numerical checks establish reproducibility within each model.
