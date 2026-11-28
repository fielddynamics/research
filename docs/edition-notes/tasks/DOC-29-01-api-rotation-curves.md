# DOC-29 — Rotation Curves API
**Original:** `docs/05-api-reference/01-api-rotation-curves.md`
**Output:** [Visual edition](../../05-api-reference/01-api-rotation-curves.md)
**Diagram:** [SVG](../../diagrams/05-api-reference/01-api-rotation-curves.svg)

## Acceptance checklist

- [x] Inspect pinned source and identify the original argument.
- [x] Draft page-specific explanatory prose and preserve notation.
- [x] Add an explanatory vector diagram and status qualifications.
- [x] Connect research topic: Galactic forward and inverse validation.
- [x] Assemble exact original snapshot using the pinned source checkout.
- [ ] Review final combined page and run any physical or API tests required by its claims.

## Editorial work completed

## Contract and data flow

The task does not claim fresh empirical validation or a complete line-by-line rewrite of every historical paragraph.

## Formal-proof alignment

- [x] Cross-reference current proof catalogue at `e6b09c656085b71f6f4e695956d36450f2e2c18e`.
- [x] Add page-specific theorem statements, scope and recorded verification counts.
- [ ] Independent rerun of linked proof verifiers and Lean audits (not performed in this editorial pass).

The mathematical contract behind the GFD response is the exact spherical forward/decoder relation from the quasi-static proof. Use it to construct a local deterministic response oracle; compare API outputs at stated units and radii. The service itself has not been contacted or tested in this editorial pass.
