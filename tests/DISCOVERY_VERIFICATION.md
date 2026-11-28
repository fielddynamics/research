# Discovery verification — final quality edition

**173 passed · 58 test functions · eight suites.** The original 250 cases were reviewed, and repetitive case counts were reduced. The final nine deliberate defects were each detected by their targeted test. See [audit](DISCOVERY_AUDIT.md), [actual execution log](discovery-pytest.log), [case results](discovery-case-results.csv) and [defect results](discovery-mutation-results.csv).

```bash
OPENBLAS_NUM_THREADS=1 python -m pytest -v --color=no -p no:cacheprovider tests
```

```text
============================= 173 passed in 0.65s ==============================
```

| Suite | Functions | Cases passed |
|---|---:|---:|
| collective-vortex | 8 | 20 |
| continuum-physics | 8 | 24 |
| field-origin | 6 | 12 |
| gravitational-settlement | 8 | 31 |
| inventory-registration | 6 | 21 |
| port-communication | 8 | 32 |
| recursive-closure | 8 | 22 |
| three-sweep-dynamics | 6 | 11 |

Only the new overlay was run; historical DFP, full repository, Lean and external empirical validation were not executed.
