# TetB chamber research plan · Tests 21–25

**Status · All five tasks complete. Test 25 used the planned scale-free branch.** The central question is whether the twelve interior junctions change a measurable prediction beyond what shell distance and the exterior already explain.

[Test 20](test-20-tetb-chamber/) found that every 64-cell address touches the exterior, yet twelve contacts occur inside TetB. The first octahedral gap coincides with the TetA–TetB intersection. Continuing the recursion to depth three is a resonance hypothesis beyond the existing spatial lattice. Both contact rules reproduce the three exposed links of a filled 16-cell corner, so that example cannot decide between them.

| Task | First question | Result needed |
|---|---|---|
| [21 · Junction strength](test-21-junction-strength/TASK.md) | Does recursive filling survive unequal contact weights? | Exact interval of strengths and first competing configurations |
| [22 · Boundary response](test-22-boundary-response/TASK.md) | Can a face read distinguish the four sensitive directions? | A distinguishing response or a certificate of invisibility |
| [23 · Species packing](test-23-species-packing/TASK.md) | Can two species give a signal at fixed total count? | An assignment rule with a measurable contrast or bounds on ambiguity |
| [24 · Alpha thresholds](test-24-alpha-thresholds/TASK.md) | What changes the sign between beryllium and oxygen? | One scale and a threshold table, or a scale-free obstruction |
| [25 · Transfer](test-25-chamber-transfer/TASK.md) | Does any gain persist across elements? | Matched comparisons by parity and proton range |

## Findings

[One-page report](shell-lab-21-25.pdf) · [Frozen analysis](test-25-chamber-transfer/PROTOCOL.md)

1. [Junction strength](test-21-junction-strength/) — At six and seven occupied cells, competing costs force opposite inequalities. Equal strengths satisfy both and preserve the recursive optimum for every count.
2. [Boundary response](test-22-boundary-response/) — Opposing faces detect the interior immediately. The two tested drives together span one of four invariant directions. A physical conversion to MeV remains open.
3. [Species packing](test-23-species-packing/) — Geometry alone leaves 2,062 of 2,145 inventories ambiguous. Uniform mixing reduces the mean to a quadratic function at each mass number.
4. [Alpha thresholds](test-24-alpha-thresholds/) — With the frozen Test 02 baseline and uniform penalty, any unbound Be-8 forces the O-16 threshold below 5.899 MeV. AME2020 gives 14.437 MeV.
5. [Transfer limits](test-25-chamber-transfer/) — The single sector covers 472 nuclei. The Fe-62 and Ni-62 six-mass residuals have opposite signs, contradicting the exact quadratic correction. We cannot assign a global prediction error.

**Next discriminating test.** Derive a rule for which species occupy adjacent sites from the interaction law. Before fitting any energies, calculate whether it permits the opposite signs at mass 62. Treat those signs as a known constraint and reserve other measurements for validation.

## Execution order

- [x] **21** Start the exact packing calculation. No mass data are needed.
- [x] **22** Start with equal weights and the exterior control. Revisit the result over the interval from 21.
- [x] **23** Start with the same two controls. Use 22 to identify which modes can be read and 21 to test robustness.
- [x] **24** Reproduce the alpha thresholds and contact-count obstruction immediately. Use 22–23 for a candidate energy contribution only if its inputs are defined.
- [x] **25** Prepare the reference comparisons independently. Freeze one candidate before scoring. If the physical bridge remains open, finish the mathematical diagnostics and record the missing input.

## Lab rules

Each task has its own work order. Keep the hypothesis, assumptions, calculation, observations, counterexamples and verdict together in the numbered folder. Commit each completed experiment separately and add it to the lab runner when its verification script and reference outputs exist. Preserve negative findings. Keep the previous binding rule as the control. The planned tests do not change it.
