# Port communication

Explorations of transfer between two native cells and of loop phase. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

The native H36 cell comes from the shared fixture in [`conftest.py`](../conftest.py).

```bash
python -m pytest tests/port-communication
```

## [`test_lateral_impulse_distinguishes_transfer_orders`](test_port_communication.py#L17)

**Question.** How quickly does a lateral contrast cross a full link compared with a filtered one?

**What the model shows.** Through a full link the receiver's probability grows as (4/81)t²; through a filtered link it starts at a higher order in t.

**Open.** Which link the field uses; this gives a short-time signature that would tell them apart.

**Source.** [`research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py`](../../research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py)

## [`test_loop_flux_not_removable_by_local_phase`](test_port_communication.py#L38)

**Question.** Is the phase carried around a closed loop of cells a real quantity, or an artefact of local phase choices?

**What the model shows.** Local phase changes alter every edge but leave the loop product exp(iφ) and the cosine spectrum unchanged.

**Vortex reading.** Circulation around a closed loop is a property of the loop (Kelvin), not of any one edge.

**Open.** Shown on a six-site ring, not yet on a six-cell H36 network.

**Source.** [`research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py`](../../research/distributed-vortex-recruitment/research/gfd-causal-workload-research/native_cell.py)
