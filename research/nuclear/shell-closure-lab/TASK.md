# Lab task 01 · Make the shell studies reproducible

**Status** — Implemented

**Goal** — A reader can go from a stated hypothesis to the observations, calculations, counterexamples and scope of the conclusion without reading the conversation.

## Acceptance checklist

- [x] Put each test in a numbered directory under the nuclear research folder. Commit each test separately.
- [x] Record the hypothesis, method, observations, findings and summary for each test using the [lab template](TEMPLATE.md).
- [x] Keep the source tables together, describe their provenance and leave links from the original research notes.
- [x] Reproduce the three original studies and independently check the shell order, zinc reference and tin asymmetry.
- [x] Compare the rebuilt numerical files against the archived results and check local links.
- [x] Summarize the newest finding with both sides of tin-132, the limits of the theorem and a follow-up task.

## Recording rules

These records reconstruct work already performed. They are exploratory analyses of evaluated data. Distinguish an identity proved from assumptions, a choice of energy scale, and agreement with measurements. Include adverse results and the exact sample behind each comparison. Keep an untested explanation separate from the observations.

Future tests should record their primary comparison, decision rule and proposed exclusions before calculating the result. Keep a completed test intact when a new hypothesis changes its assumptions.

## Verification

Run **python research/nuclear/shell-closure-lab/run_lab.py --plot** from the repository root. The [lab index](README.md) links the original six tests and the [particle–hole follow-up](PARTICLE_HOLE_TASK.md). The [next task](NEXT_TEST.md) is separate and remains open.
