# Shared settlement

Explorations of shared settlement across the faces and of the read's determinant. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

The native H36 cell comes from the shared fixture in [`conftest.py`](../conftest.py).

```bash
python -m pytest tests/gravitational-settlement
```

## [`test_projected_face_local_saturation_breaks_isotropy`](test_gravitational_settlement.py#L8)

**Question.** Does it matter whether the four faces saturate separately or share one vacancy?

**What the model shows.** For two equal-norm face drives, separate saturation gives unequal responses; a shared vacancy (Proof 27) gives equal ones.

**Open.** How the faces share vacancy in the native dynamics.

**Source.** [`proofs/collective-tetrad-settlement/PROOF.md`](../../proofs/collective-tetrad-settlement/PROOF.md)
