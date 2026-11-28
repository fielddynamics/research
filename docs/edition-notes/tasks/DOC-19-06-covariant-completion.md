# DOC-19 — Covariant Completion
**Original:** `docs/02-gravitation/06-covariant-completion.md`
**Output:** [Visual edition](../../02-gravitation/06-covariant-completion.md)
**Diagram:** [SVG](../../diagrams/02-gravitation/06-covariant-completion.svg)

## Acceptance checklist

- [x] Inspect pinned source and identify the original argument.
- [x] Draft page-specific explanatory prose and preserve notation.
- [x] Add an explanatory vector diagram and status qualifications.
- [x] Connect research topic: Variational action; continuum tensor modes.
- [x] Assemble exact original snapshot using the pinned source checkout.
- [ ] Review final combined page and run any physical or API tests required by its claims.

## Editorial work completed

## Separate the action from the verified static sector

The task does not claim fresh empirical validation or a complete line-by-line rewrite of every historical paragraph.

## Formal-proof alignment

- [x] Cross-reference current proof catalogue at `e6b09c656085b71f6f4e695956d36450f2e2c18e`.
- [x] Add page-specific theorem statements, scope and recorded verification counts.
- [ ] Independent rerun of linked proof verifiers and Lean audits (not performed in this editorial pass).

The SST proof chain already contains explicit reductions: the covariant time-leg scalar $y=c^4a_\mu a^\mu/a_0^2$, the static lapse gradient identity, the quasi-static AQUAL equation under Lemma 1, and the khronon stability conditions. The mountain-scale proof implements NET Field ownership in the action. The collective theorem independently eliminates $p$ from $E=\|x\|^2/2-x\cdot p-\|p\|-\ln(1-\|p\|)$ to obtain the same normalized AQUAL energy. A complete causal microscopic tensor action is a distinct next milestone.
