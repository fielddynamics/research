# Collective vortex

Explorations of circulation and dark modes in the native H36 cell. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

The native H36 cell comes from the shared fixture in [`conftest.py`](../conftest.py).

```bash
python -m pytest tests/collective-vortex
```

## [`test_phase_controls_circulation_at_fixed_intensity`](test_collective_vortex.py#L13)

**Question.** Does the cell's circulation read follow intensity, or phase?

**What the model shows.** For two equal orthogonal components the axial read is sin θ of their relative phase θ: equal intensity, any circulation.

**Vortex reading.** In a water vortex circulation is set by how the flow winds, not by how much water there is.

**Open.** Which phase winding a settled cell actually carries.

**Source.** [`research/distributed-vortex-recruitment/latest/README.md`](../../research/distributed-vortex-recruitment/latest/README.md)

## [`test_dark_modes_under_filtered_and_full_links`](test_collective_vortex.py#L31)

**Question.** Can a neighbouring cell pick up the cell's dark modes, flow that never shows at its ports?

**What the model shows.** Through a filtered link all five dark modes stay in their cell; through a full link at least one couples across, while the filtered port read stays zero.

**Vortex reading.** Like an eddy enclosed in a basin: whether a neighbouring flow can draw it out depends on the opening between them.

**Open.** Which interface, full or filtered, the field uses between cells.

**Source.** [`research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md`](../../research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md)
