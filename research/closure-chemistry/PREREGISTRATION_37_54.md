# Pre-registration 3: screening on Z = 37–54, and a forward-tested resonance rule

*Committed before either test was run. The rules, data and pass criteria below are fixed; the evaluation script is written to this specification and may not change them.*

## Disclosure

- The rules were chosen on Z = 1–36 (Section E of the [README](README.md)): depth 6 scored 6.8% and 5.5% there, the one-directional rule 10.5% and 9.4%, Slater's rules 7.1% and 27.0%, the hybrid rule 6.4% and 13.1%.
- The reference values for Z = 37–54 were read from their source while this document was written. No model output has been computed on them.

## Test 1: effective charges for Z = 37–54

**Data.** [`data/atomic_reference_37_54.csv`](data/atomic_reference_37_54.csv): the outer-orbital effective charge (5s for Rb–Cd, 5p for In–Xe) of Clementi, Raimondi and Reinhardt (1967), *J. Chem. Phys.* 47, 1300, as tabulated in the Wikipedia article "Effective nuclear charge" (retrieved 13 December 2026); ground-state configurations from the NIST Atomic Spectra Database. Palladium has no 5s electron and is excluded, leaving 17 elements.

**Rules.** The code of [`compare_with_data.py`](compare_with_data.py) and the harness of [`research/atomic-properties/screening_bound.py`](../atomic-properties/screening_bound.py), unchanged: each Slater group's effective charge and radius $r = n^2a_0/Z_{\rm eff}$ solved self-consistently, electron $j$ screening electron $i$ by $\mu_d(r_i/r_j)$.

- **Primary:** depth 6.
- **Comparators:** Slater's rules; the one-directional law ($d=\infty$); the hybrid rule (bound law within a group, one-directional law between groups).
- Depths 1, 5 and 7 are reported for context and are not tested.

**Metric.** Mean absolute percentage error of the outer effective charge against the reference, over the 17 elements.

**Predictions, each pass or fail.**

| ID | Prediction |
|---|---|
| P1 | Depth 6 has a lower error than Slater's rules. |
| P2 | Depth 6 has a lower error than the one-directional law. |
| P3 | Depth 6 has an error below 10%. |
| P4 | The hybrid rule has a higher error than the one-directional law (it failed this way on Z = 21–36). |
| P5 | Depth 6 ranks the 17 elements with Spearman correlation of at least 0.9 against the reference. |

## Test 2: a resonance rule selected on the d block, tested on the f block

**Rule family.** The tier score of [`research/matter/research/gfd_electron_config.py`](../matter/research/gfd_electron_config.py), imported unchanged. A variant fixes (i) which tiers are active (a nonempty subset of T1, T2, T3), (ii) their order of priority, and (iii) how many electrons may move: one, or one or two. Of the Madelung occupancy and each allowed move, the occupancy on the highest-priority active tier wins; off-resonance ranks last; a tie keeps the Madelung occupancy.

**Selection (d block only).** On the 29 transition metals of Section W (Sc–Zn, Y–Cd, Hf–Hg; a move promotes $s$ electrons to $d$), choose the variant with no false moves (an element that follows Madelung being moved) and the most correct elements. If none has zero false moves, choose by most correct elements, then fewest false moves. Remaining ties: fewest active tiers, then the order T1, T2, T3.

**Test (f block).** Apply the selected variant, frozen, to the 30 elements La–Lu and Ac–Lr. A move transfers $f$ electrons to $d$; the occupancy scored is the $f$ count with capacity 14. Observed $f$ counts are NIST's:

| | La | Ce | Pr | Nd | Pm | Sm | Eu | Gd | Tb | Dy | Ho | Er | Tm | Yb | Lu |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Madelung | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 14 |
| Observed | 0 | 1 | 3 | 4 | 5 | 6 | 7 | 7 | 9 | 10 | 11 | 12 | 13 | 14 | 14 |

| | Ac | Th | Pa | U | Np | Pu | Am | Cm | Bk | Cf | Es | Fm | Md | No | Lr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Madelung | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 14 |
| Observed | 0 | 0 | 2 | 3 | 4 | 6 | 7 | 7 | 9 | 10 | 11 | 12 | 13 | 14 | 14 |

**Prediction.**

| ID | Prediction |
|---|---|
| P6 | The selected variant is right for more of the 30 f-block elements than Madelung (Madelung: 22). |
| P7 | The selected variant makes no false move on the f block. |

## What a result would and would not mean

A pass on Test 1 would show that one fitted integer transfers to a new row; it would not derive the depth. A pass on Test 2 would show that a tier rule chosen on one block works on another; a fail would mean the tiers describe the listed exceptions and not the filling.
