# Proof 36 · Lean audit

[Source](lean/FrobeniusClosureCost.lean) · [Workflow](../../.github/workflows/lean-frobenius-closure-cost.yml) · [Passing run 50662870046](https://github.com/fielddynamics/research/actions/runs/50662870046)

GitHub Actions checked revision [3ff4ec1](https://github.com/fielddynamics/research/commit/3ff4ec1a24d2f2ceebb38394bdeb4d589616a958) with Lean 4.36.0 and Std. The workflow built the Lake project and checked 15 axiom reports. It accepts only the standard axioms `propext`, `Classical.choice` and `Quot.sound`, or no dependencies. It rejects warnings, errors, missing reports and `sorryAx`.

## Scope

| Manuscript | Checked statements | Boundary |
|---|---|---|
| Theorem 1 | `expandResidual`, `closure`, `squareNonneg`, `residualNonneg`, `residualZero`, `sharpMinimum` | For 28 integer loads of sum S and cost E, 28E ≥ S² with equality precisely when each load times 28 equals S. A common denominator gives the rational interpretation. The manuscript supplies the general real argument. |
| Theorem 2 | `rowEnergy`, `splitGram` | The four-entry sum of squares and all 784 ordered coefficients of the scaled decomposition. Extension by bilinearity is in the text. |
| Field grouping | `reflectionClocks`, `normGroups`, `orbitCounts` | Exponents modulo 63. Each norm class has one fixed element and four two-element orbits. The field interpretation uses [Proof 35](../hadamard-gravity/LEAN_AUDIT.md). The packages build independently. |
| Proposition 4 | `comparisonShift`, `permutations` | Checks the stated permutations and the contrast coefficients on all basis columns. |
| Theorem 5 | `reach`, `equalWeights` | The two orbits starting at zero and its inverse exhaust the slots. Any assignment constant along both moves is constant on the 28 slots. Invariance of a diagonal cost implies this hypothesis by testing unit vectors, as in the manuscript. |

The independent quadratic model, physical routing, spring interpretation and electromagnetic calibration remain assumptions or applications. The [28 JavaScript checks](verification.txt) have separate coverage, including the marked cube and numerical comparison. They count once in the graph. Axiom reports do not add to that count.

## Reproduce from this folder

```sh
node verify_closure.js
cd lean
lake build
lake env lean FrobeniusClosureCost.lean
```
