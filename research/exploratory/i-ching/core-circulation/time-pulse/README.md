# Does a real TIME-face pulse generate rotation?

The physical TIME face is f=0. A012 is its tile at c=1,u=2 in chamber A. Launch one real unit here with all other samples zero. Every initial bond current is zero. This selects a position that breaks mirror symmetry. It supplies no prescribed phase ramp or subsequent driving. Compare A013 under reflection, the uniform TIME face, or the R-invariant TIME gate used in the earlier viewer. These are different initial conditions.

## Measurements

The embedded Study 31 corner cell evolves 64 tiles per tetrahedron and six core amplitudes. The isolated-cell contact barrier strength is one unless explicitly changed. No additional hybrid, cubic or quartic terms were introduced. The high resolution verification uses DOP853 on an independently reconstructed sparse matrix. The original Node solver and independent run agree at their common time samples to within 4e-11 in the six amplitudes.

For core order +X, −Z, +Y, −X, +Z, −Y the signed forward current at step s is Im(conj(q[j]) q[j+s]) for s=1,2. Step one is the skew hexagon. Step two goes around the two parallel triangles. Positive circulation is counterclockwise looking from [111]. The total projected current moment equals the sum of all 12 forward currents divided by √3. Its sign alone does not establish complete circulation.

A stringent discrete vortex test requires all 12 forward currents to share a sign and exceed 1e-9 in magnitude, each site power to exceed 1e-7, and a sum of principal phase differences of ±2π around the hexagon and each of its two triangles with the same orientation. This is an operational test chosen here. Graph winding by itself does not give the density profile or streamlines of a continuous fluid. Only the high-resolution check in verify.py uses the full criterion. The coflow fields in the coarse scan refer to the perimeter alone.

The time samples satisfying the full criterion were 53.025 through 53.0925 and 76.1575 through 76.1975, spaced by 0.0025. Both windows have instantaneous inflow from A and outflow to B. These rates sum all surface-to-core links. The core can store power and release it. At 53.05 the net change in stored core power is about −0.02858. The linear control also aligns briefly at shifted times. The movie uses three frames per time sample, from 52.96 to 53.16. Arrow direction is measured and width increases with current magnitude. Moving dots indicate direction only. No particles, continuous streamlines or synthetic spiral paths are in the solver.

## TIME-face selection

Over the first 10 simulation time units, only A012, A023, A031 and their mirrors A013, A032, A021 show an axial response above 1e-12 among the 16 single-tile inputs. For this launch family the measured axial responses equal the A012 curve multiplied by minus the engine's Pascal sign. The sign is the permutation parity of (c,u,c XOR u XOR f,f), set to zero for repeats. This pattern follows from cyclic rotation and reflection symmetry. With f=0, distinct nonzero c,u define an ordered pair and the six possibilities split into two orientations. Each other single tile retains a reflection that reverses axial moment. The sign is a label of the initial geometry, not an extra force. Superposed inputs need separate tests. Equal excitation of both mirror tiles, the three tiles in one cyclic family, or all 16 tiles gives zero total axial moment to numerical precision. This differs from the earlier claim that the quartic alone would choose a handedness.

## Reproduce from the core-circulation directory

Use Node, Python 3.10+, NumPy and SciPy. The optional film uses Pillow, DejaVu Sans and FFmpeg.

```sh
export PYTHONPATH="$PWD/../gfd-engine"
export OPENBLAS_NUM_THREADS=1
node time-pulse/launch.js > pulse.json
python time-pulse/analyze.py pulse.json
python time-pulse/verify.py
python time-pulse/waist.py
python time-pulse/film.py
```

The companion ZIP includes its own engine dependencies. In this checkout the scripts use the adjacent gfd-engine directory. The earlier viewer only ran to time 10, and its prepared rotating TIME companion differs from A012.

### Flow across the waist

[The 45 passing samples](waist.csv) contain the three windings, the twelve signed bond currents and the rates used in Figures 3.5 and 3.6. To rebuild just this table from the stored amplitudes run `python time-pulse/waist.py` from the parent directory. Even sites form the upper triangle. Forward steps starting at odd sites rise. Subtract the sum of the three falling currents from the sum of the three rising currents. This quantity is positive throughout the first episode and negative throughout the second. The chamber columns use positive signs for A into the core and the core into B. The raw NPZ rates both point into the core.
