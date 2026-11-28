# Inventory registration

Explorations of which reads register the native cell's dark energy. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

The native H36 cell comes from the shared fixture in [`conftest.py`](../conftest.py).

```bash
python -m pytest tests/inventory-registration
```

## [`test_origin_incident_vertex_and_dark_modes`](test_inventory_registration.py#L14)

**Question.** Does the symmetric vertex on the Field Origin's own bonds register the dark modes?

**What the model shows.** This vertex annihilates both dark eigenspaces, so it registers none of their energy.

**Open.** This is one vertex form; others are not examined.

**Source.** [`research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md`](../../research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md)

## [`test_full_port_read_resolves_entire_filtered_dark_subspace`](test_inventory_registration.py#L31)

**Question.** Does a full-port read see the energy that a filtered read misses?

**What the model shows.** Over both dark eigenspaces the filtered read is blind, while the full read has ten nonzero singular values and recovers every coefficient.

**Open.** Whether the field reads its full ports.

**Source.** [`research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md`](../../research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md)
