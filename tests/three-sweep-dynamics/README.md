# Three-sweep read

Explorations of the three-sweep Walsh read over the 64 addresses. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

The native H36 cell comes from the shared fixture in [`conftest.py`](../conftest.py).

```bash
python -m pytest tests/three-sweep-dynamics
```

## [`test_three_radix_four_sweeps_equal_walsh_on_complete_basis`](test_three_sweep_dynamics.py#L29)

**Question.** Are three four-way sweeps over the 64 addresses the full Walsh read?

**What the model shows.** On all 64 basis impulses the three sweeps reproduce the 64-point Walsh matrix exactly; dropping one sweep or reversing the address labels does not.

**Open.** How the native dynamics carries out the sweeps in time.

**Source.** [`research/3 sweep understanding/sweep_engine.py`](../../research/3%20sweep%20understanding/sweep_engine.py)

## [`test_prefix_projection_innovations_partition_energy`](test_three_sweep_dynamics.py#L52)

**Question.** Do the sequential sub-reads (faces, then channels, then subchannels) divide the snapshot cleanly?

**What the model shows.** Each level adds an orthogonal innovation; together they rebuild the snapshot and share its squared norm exactly.

**Open.** This is an information split, not yet a physical energy law.

**Source.** [`research/3 sweep understanding/sweep_engine.py`](../../research/3%20sweep%20understanding/sweep_engine.py)

## [`test_subchannel_detail_below_coarse_reads`](test_three_sweep_dynamics.py#L69)

**Question.** What does a read that stops at faces or channels leave out?

**What the model shows.** A state with only subchannel detail is invisible at face and channel resolution, though its norm is nonzero.

**Open.** Which depth a closure actually reads to.

**Source.** [`research/3 sweep understanding/sweep_engine.py`](../../research/3%20sweep%20understanding/sweep_engine.py)
