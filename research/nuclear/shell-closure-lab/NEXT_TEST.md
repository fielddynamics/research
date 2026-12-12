# Research task 02 · Can a shell response distinguish particles from holes?

**Status** — Planned. Calculations have not started.

**Starting evidence** — [Test 06](test-06-tin-asymmetry/) finds a difference of 0.85624 MeV between the two extra heights required at tin-132. The existing shared term predicts the opposite ordering. The two heights have already been examined and serve as a diagnostic.

## Hypothesis

A response that retains which boundary is nearer can distinguish the last hole below closure from the first particle above it. A phase-based explanation must supply a rule for that distinction and an energy scale before any numerical claim.

## Implementation checklist

- [ ] Specify a signed particle–hole variable and its behavior at the two shell boundaries. Show how the new coupling follows from the assumed dynamics, identifying any extra assumptions.
- [ ] Freeze the Test 02 baseline and Test 03 shell endpoints. State any fitted parameters, selection criteria, exclusion rules and treatment of odd counts before scoring.
- [ ] Reproduce the nine-mass tin calculation. Report both signed residuals and their mean absolute error against the 0.42812 MeV conditional bound. Explain which assumption of the bound changes.
- [ ] Compare with the direction-blind response, its sign reversal and the conventional mass controls on identical coverage. Report adverse cases and performance away from equal counts.
- [ ] Reserve an evaluation set independent of model selection where possible. Label all reused data exploratory. Quantify uncertainty from the shared masses before claiming significance.
- [ ] File the code, row-level data, observations and verdict under a new numbered folder using the [template](TEMPLATE.md). Register it with [the runner](run_lab.py).

## Decision rule

Reproducing only the cadmium side is insufficient. A candidate must obtain the observed ordering and reduce the two-sided error. Evidence for a general improvement also requires performance beyond the tin comparison. Record a negative result if those tests fail.
