# Circulation in the octahedral core

[Book](../GFD-Circulation-in-the-Octahedral-Core.pdf) · [With proofs · 55 pages](../GFD-Circulation-in-the-Octahedral-Core-With-Proofs.pdf) · [Diagrams and LaTeX](companion/README.md) · [Pulse film](time-pulse/TIME-pulse.mp4) · [Download the pulse experiment](companion/GFD-Companion-Data.zip) · [DDEE research index](../DDEE/README.md)

## What happens after a single pulse?

Start with a real amplitude of one on A012 and zero everywhere else. Every bond current starts at zero. The position of the pulse breaks reflection symmetry. Its mirror A013 reverses the axial moment and keeps the chamber rates unchanged through the comparison at time 54.

[![The six coloured launch sites form two sets of three with opposite responses](companion/art/map.png)](companion/art/map.pdf)

Six of sixteen single-tile launches give a measurable axial moment in the ten-unit survey. The positions agree with the signed Pascal shell. A large moment alone can hide backwards currents. At time 0.58 three of the six perimeter currents point backwards. At 53.05 all twelve arrows advance together.

### Two episodes pass the full test

The six sites have enough power to read their phases, each bond current has the same orientation, and the hexagon and both triangles each wind once in that direction. See [thresholds and conventions](time-pulse/README.md). Times are dimensionless. The endpoints below are sample times, spaced by 0.0025.

| First to last passing sample | Samples | Example time | A into core | Core into B | Net lower to upper |
|---|---:|---:|---:|---:|---:|
| 53.0250–53.0925 | 28 | 53.05 | 0.016852 | 0.045430 | +0.007180 |
| 76.1575–76.1975 | 17 | 76.18 | 0.012168 | 0.008466 | −0.000114 |

[![The two triangles exchange power in opposite directions at the two sample times](companion/art/exchange.png)](time-pulse/waist.csv)

Both episodes turn the same way. The flow between the triangles reverses. The chamber rates can differ because the core stores and releases power. A second integration agrees within 3.54 × 10⁻¹¹ at shared sample times. The linear control also gives 36 passing samples. These observations establish brief circulation on the six-site graph. A sustained spatial hourglass, a universal clock slowdown and gravity remain open.

[All 45 samples](time-pulse/waist.csv) · [Launch survey](time-pulse/summary.csv) · [Coarse trajectories](time-pulse/trajectory.csv) · [32,001 high-resolution samples](time-pulse/highres.npz) · [Solver checks](time-pulse/verified.txt)

## Which experiment should I open?

| Question | Record |
|---|---|
| Does a real TIME pulse turn? | [Pulse experiment](time-pulse/README.md) · [Current movie](time-pulse/TIME-pulse.mp4) |
| How do the six trigrams relate to the six core sites? | [Hexagon algebra and 23 launches](hex-check/README.md) · [Readings](hex-check/measurements.csv) |
| How far does a prepared chiral release travel? | [Hourglass controls](hourglass-check/README.md) · [Spatial winding in 41 and 83 cells](drain-audit/README.md) |
| Does repulsion select a handed state? | [Chirality audit](chirality-audit/README.md) · [Instability spectrum](tank-spectrum/README.md) |
| What happens on a loaded Pascal background? | [Long runs](tank/README.md) · [Independent replication](tank-replication/README.md) · [Reproduction](tank/reproduce.md) |
| Can neighbours cause a flow or can beating mimic one? | [Interface orientation](tank-interfaces/README.md) · [Two-frequency control](tank-referee/README.md) |
| Can the two TIME populations serve as charge and mass? | [Conservation test](source-audit/README.md) · [Action and wave tests](action-check/README.md) |
| Does the clock give a static exterior source? | [AQUAL comparison](../gfd-engine/AQUAL35.md) · [Three neighbours](../gfd-engine/TRIAD35.md) |

The pulse and the prepared background use different initial conditions and tests. Compare their signed currents before comparing event counts. The six-site model uses 128 surface amplitudes plus six core amplitudes. The proposed 128-component action has its own test.

## Viewer and reproduction

Download the [offline viewer](GFD-Stellated-Core.html) or [mobile copy](GFD-Core-Mobile.html) and open it locally. It starts with a prepared rotating TIME companion. Its optional spiral illustrates a hypothesis. Use the [A012 film](time-pulse/TIME-pulse.mp4) to see the measured pulse. [Viewer demo](GFD-Core-Mobile.mp4) · [Quick view](GFD-Quick-View.gif) · [Phone still](GFD-Phone.png) · [Guide on](GFD-Guide.png) · [Preview](GFD-Core-Preview.png)

These follow-up experiments use [Field Lab v36](../gfd-engine/README.md), engine revision `c62b0f7`. To check the two intervals from this directory with Python and NumPy, run `python -B time-pulse/waist.py`. To repeat the integrations, follow the [pulse instructions](time-pulse/README.md). Work in a copy to preserve the original tables. The ZIP contains the pulse experiment and its dependencies. The other research folders use the adjacent engine in the repository.
