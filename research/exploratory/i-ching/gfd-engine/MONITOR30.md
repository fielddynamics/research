# What actually circulates inside a GFD cell?

**One real triangle launch generates local winding in both directions. The two TIME loop readings can stay zero throughout.** A second launch, one child away, generates a measurable internal rotation of the Origin vector. These are solutions of the existing GFD simulation. A continuous fluid vortex, an obligatory TIME throat and gravity require further evidence.

Open **GFD-Monitor.html**. It starts with one triangle, real amplitude $\sqrt6$ on A000 and zero elsewhere. The solver advances the same field at each step. Choose **Inspect 3.28** for a reproducible pause and **Run** to continue. The six outlined tiles surround a surface vertex. Choose A001 to see a different Origin response. Choose **Linked pair** to connect a second resolved cell. The viewer measures the first cell and reports how much power reaches the second. Values are in model units.

## Three simultaneous measurements

1. [Local winding](TRI30.md). Scan the 68 polygons around vertices of the two surface meshes. Count a polygon when all its currents point the same way above threshold and it has a reliable nonzero discrete winding. The signs in the viewer count winding. At 3.28 the central launch produces three loops at +2 and three at −2. One loop has six positive currents with minimum 0.017562. The TIME loop sums are below $10^{-14}$.
2. [Through-flow](THROAT30.md). Record each chamber's current into or out of the shared Origin, then separate the two TIME contributions. The isolated TIME pair and Origin can transmit power. The resolved engine also permits bypasses. At time 1 the A000 launch has 2.240141 power in B, including 0.203313 on B TIME. With only the two TIME faces and Origin connected, B TIME receives 0.201623. A different launch A111 still sends 1.768142 to B when both TIME faces and the Origin are isolated.
3. [Internal rotation](ORIGIN30.md). For each complex vector $v$, read $L(v)=2\operatorname{Re}v\times\operatorname{Im}v$. This is the oriented polarization of its real and imaginary components. It survives a common phase shift and changes sign on conjugation. At time 1 the Origin has $|L|$ numerically zero for A000 and 0.062872 for A001. The octahedral symmetry explains the distinction. Both start with equal power but their energies differ, 18 and 6.

For every four-child parent, take the three-vector $v=\sum_{u=0}^3 T_u z_u/2$ from its Hadamard read. The monitor sums $|L(v)|$ over the 32 parents of a cell. The TIME subtotal covers eight parents. Because $|L(v)|\le\|v\|^2$, this measure is bounded by the cell power. It uses relative phases within a group, even between children without a direct bond. It measures polarization in the space of subchannel contrasts. Inferring physical angular momentum or a material flow would require a map into physical space and a constitutive law. The Origin vector is measured separately. See the [closure derivation](CLOSURE29.md) for the full recursive read.

## Continuous runs and independent checks

Both preparations have unit contact strength, zero depth penalty and one cell. The counts below use 2,000 instants per window, spaced by 0.01, including the left endpoint. The CSV includes an additional endpoint at 80.

| Launch | 0 to 20 | 20 to 40 | 40 to 60 | 60 to 80 | Any directed winding |
|---|---:|---:|---:|---:|---:|
| A000 | 602 | 922 | 360 | 721 | 2,605 of 8,000 |
| A001 | 1,893 | 1,949 | 1,924 | 1,980 | 7,746 of 8,000 |

No imbalance in the counts of positive and negative windings appeared for either launch. These are counts of sampled instants with at least one directed loop. They do not measure a single vortex's lifetime. The largest absolute TIME loop sum was below $4.5\times10^{-14}$, while the A001 Origin polarization reached 0.195716. The full shape keeps changing. This is compatible with the [stationary shape criterion](CLOSURE29.md), which permits circulating solutions and does not require circulating states to be stationary.

We repeated both runs with two steps of 0.005 per observation. The positive and negative counts matched at all 16,002 paired instants. The largest difference in a complex coordinate was $2.73\times10^{-11}$ or less for A000 and $2.08\times10^{-8}$ or less for A001. Across the original runs the largest absolute drift in power was below $1.2\times10^{-13}$ and in energy below $3.6\times10^{-8}$. A separate continuity test differentiated Origin power and checked the net measured current. Nine link controls, loop orientation, phase cuts, conjugation and both linear and nonlinear preparations are covered by the test scripts.

## What remains unresolved

The 132-coordinate engine represents the octahedron through its symmetry, the surface geometry and four colocated Origin amplitudes. The 15-coordinate return model explicitly evolves six axial vertices and twelve core edges. These are separate models. The resolved model contains no time-ordered six-vertex path. A TIME-to-Origin connection exists for both chambers, with the same algebra for the other three face pairs. The two TIME faces have no direct bond to each other.

The next discriminating test is to drive each of the four independent base combinations separately and compare the returning field at several frequencies. A six-vertex realization must reproduce those complex transfer amplitudes and the power budget, including a held-out pulse. An additional pair of internal modes is physically relevant to the resolved model only if those modes affect an observable. A hypothesis that the TIME pair is essential to a particular vortex needs a stationary vortex, a selective cut and matched controls on the other faces. The bypass test used a localized pulse.

## Reproduce and extend

    node observe30.js base 8000 .01 > base.csv
    node observe30.js off 8000 .01 > off.csv
    node observe30.js 70 400 .01 2 1 > linked.csv
    node observe30_test.js
    node window30.js
    python -B bundle.py
    python -B observe30_browser_test.py

The command arguments are launch, number of intervals, spacing, cell count and contact strength. Numeric tile indices 0 through 127 use amplitude 0.75 for uniform admissibility. The special base and off launches use the specified power six on unpaired tiles. Other seeds use the engine defaults for that preparation. The CSV columns report total power, energy and shape speed for the entire system. The polarization, winding, Origin and loop measurements refer to the first cell. Outside is power in the other cells. A blank winding indicates that the amplitude or phase cut prevents a reliable measurement. Zero weakest flow means that the selected edges fail to carry a common directed flow.

Agents can call read(e) from observe30.js on an evolving resolved Engine at zero depth penalty. The call leaves the field unchanged. To collect an advancing time series, iterate watch(e, steps, dt). The browser keeps a rolling 10,001-sample buffer. The command line streams every sample. Saved snapshots resume in the Field Lab. The monitor runs while the page is visible and running. No background service is installed.
