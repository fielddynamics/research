# Research task 02 · Can a shell response distinguish particles from holes?

**Status** — Completed in [Test 07](test-07-particle-hole/) and [Test 08](test-08-exchange-bound/). The local criteria passed and the transfer criterion failed. [Distinguished-port follow-up](NEXT_TEST.md).

**Starting evidence** — [Test 06](test-06-tin-asymmetry/) finds a difference of 0.85624 MeV between the two extra heights required at tin-132. The existing shared term predicts the opposite ordering. The two heights have already been examined and serve as a diagnostic.

## Hypothesis

A response that retains which boundary is nearer can distinguish the last hole below closure from the first particle above it. A phase-based explanation must supply a rule for that distinction and an energy scale before any numerical claim.

## Implementation checklist

- [x] Specify a signed particle–hole variable and its behavior at the two shell boundaries. Show how the new coupling follows from the assumed dynamics, identifying any extra assumptions.
- [x] Freeze the Test 02 baseline and Test 03 shell endpoints. State any fitted parameters, selection criteria, exclusion rules and treatment of odd counts before scoring.
- [x] Reproduce the nine-mass tin calculation. Report both signed residuals and their mean absolute error against the 0.42812 MeV conditional bound. Explain which assumption of the bound changes.
- [x] Compare with the direction-blind response, its sign reversal and the conventional mass controls on identical coverage. Report adverse cases and performance away from equal counts.
- [x] Exclude all nine development masses from the transfer comparison. No independent evaluation was available. Label all reused data exploratory. Quantify uncertainty from the shared masses before claiming significance.
- [x] File the code, row-level data, observations and verdict under a new numbered folder using the [template](TEMPLATE.md). Register it with [the runner](run_lab.py).

## Decision rule

Reproducing only the cadmium side is insufficient. A candidate must obtain the observed ordering and reduce the two-sided error. Evidence for a general improvement also requires performance beyond the tin comparison. Record a negative result if those tests fail.
