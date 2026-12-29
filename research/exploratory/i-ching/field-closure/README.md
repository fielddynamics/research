# Field closure on 64 addresses

[Read the synthesis](05-closure/GFD-hexagram-closure.pdf) · [Explore the 64 addresses](05-closure/cube/atlas.csv) · [Check the equations and their limits](05-closure/)

The GFD hexagram register has 64 addresses. The aperture model in Studies 21–22 contains 60 complex amplitudes, built from 36 cell coordinates and 24 incident records. One number counts possible words, the other counts variables in a specific model. The [comparison](05-closure/) explains how to write a candidate evolution on all 64 addresses and which parts the cell experiment leaves undetermined.

## Five studies

| Study | Question | Finding |
|---|---|---|
| [1. Pascal weights](01-pascal/) | Where do the largest multiplicities occur? | The 24 extremal words approach 12 contacts in pairs of opposite orientation. |
| [2. TIME face](02-time-face/) | What changes when one face is marked? | The remaining symmetry singles out a line of triangle amplitudes. Exciting it requires a contrast between records. |
| [3. Clock and transmission](03-clock/) | Can timing distinguish the two incidences? | A common clock cancels in the signed comparison. Keeping separate incident data can give a nonzero response. |
| [4. Signed aperture stability](04-stability/) | Can a prepared signed background amplify a perturbation? | Linearization around the rotating orbit gives an unstable sector at the tested parameters. |
| [5. Hexagrams and field closure](05-closure/) | Does the model generate that background and a doubling clock? | The ordinary TetB input cannot approach the pure orbit arbitrarily closely. The logarithmic timing limit depends on the sampling rule. |

## Reproduction

Each directory includes a report, its source, checks and results. With Python 3.11 or later, NumPy, SciPy and SymPy, run the following commands from this directory.

```sh
python -B 01-pascal/run_checks.py
python -B 02-time-face/run_checks.py
python -B 03-clock/check.py
python -B 04-stability/run_checks.py
python -B 05-closure/run_checks.py
```

These exploratory calculations use the [GFD source at c44bf55](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758) and the [Chinese triangle synthesis](../pascal-synthesis/). The clock intervals use model time. A physical time calibration and a unique law for the full register remain open.
