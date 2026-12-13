# Test 90 · Selecting a ground configuration by energy

**Hypothesis.** A radial energy comparison can resolve the row dependence missing from the [83-element counting study](../../../electron-configurations/). Score complete neutral configurations for Z = 1 through 83. Test the earlier target of exceeding 77 correct.

## Method

Begin with the repository's Madelung fill and its allowed s→d transfers of one or two electrons and f→d transfer of one. Candidate 0 denotes no move. There are 47 elements with genuine alternatives. The other 36 have only one option. The reference configurations are used for scoring and for fitting training-period penalties, never to select the allowed moves. All archive labels are reachable. These tests use a restricted candidate list. The 77 ceiling in the earlier study applies only to its specified occupancy-only problem.

[verify.py](verify.py) reconstructs all candidates. Minimize the [Test 89](../test-89-radial-promotion/) radial total for each atom. The veto control accepts a one-electron landmark change only if its energy decreases. The penalty control adds a common cost to any change. The hybrid additionally rewards a move to empty, half or full occupancy of the deciding subshell. For each of periods 4, 5 and 6, learn costs from the two other periods by minimizing mistakes over 0 to 4 eV in 0.05 eV increments. Break ties by smaller total magnitude, then smaller bonus, then candidate order. Elements below period 4 have no moves and never train the costs. This is an exploratory comparison against an already studied archive.

## Observations

| Rule | Correct / 83 | Correct among 47 choices |
|---|---:|---:|
| Madelung | 70 | 34 |
| Original one-electron landmark rule | **76** | **40** |
| Nonrelativistic radial energy | 67 | 31 |
| Scalar relativistic radial energy | 72 | 36 |
| Landmark with radial veto | 75 | 39 |
| Radial plus change penalty | 75 | 39 |
| Radial plus change penalty and landmark bonus | 73 | 37 |

[Per-element answers](choices.csv) · [Candidate energies and labels](candidates.csv) · [Checks](checks.txt)

## A conditional obstruction

Ni and Pt both start at $d^8s^2$. Let $\delta$ be a correction to the energy of $d^9s^1$ relative to that start, depending only on the two valence occupancies. Keeping Ni requires $\delta\ge1.15508892$ eV. Moving Pt requires $\delta\le0.86753041$ eV. The intervals do not meet. In this calculation a successful correction must differ between the two rows by at least **0.28755851 eV** in that direction, up to rounding. The coarser grid gives 0.28732366 eV. The inequalities are necessary even if further candidate states are allowed. They depend on the computed radial energies and the archive's dominant configuration labels. This is not a measured spectroscopic gap.

**Finding.** None of the new rules beats 76. A targeted follow-up should compare term-resolved d–s energy differences on Ni and Pt, including spin–orbit and correlation effects, before changing the occupancy polynomial.

Run **python3 -B verify.py** with NumPy and SciPy. Recompute the underlying energies using Test 89.
