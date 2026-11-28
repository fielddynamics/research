# Sequential reads

Explorations of sequential reads in a live native cell. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

The native H36 cell comes from the shared fixture in [`conftest.py`](../conftest.py).

```bash
python -m pytest tests/read-controller
```

## [`test_time_transport_recovers_common_snapshot_from_asynchronous_reads`](test_read_controller.py#L6)

**Question.** Can reads taken one address at a time give one snapshot at a common time?

**What the model shows.** With the cell's dynamics known, carrying each reading back recovers the initial state exactly; treating the readings as simultaneous does not.

**Open.** How the field keeps its sequential sub-reads on one time.

**Source.** [`research/3 sweep understanding/research_notes/NEXT_PROOF.md`](../../research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md)

## [`test_reversing_asynchronous_order_changes_naive_record`](test_read_controller.py#L26)

**Question.** Does the order of sequential reads matter in a live cell?

**What the model shows.** Yes: the same reads taken forward and backward give different records, although order does not matter for a frozen snapshot.

**Open.** Which order the field uses (faces, then channels, then subchannels).

**Source.** [`research/3 sweep understanding/research_notes/NEXT_PROOF.md`](../../research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md)
