# Native observability

Explorations of what port histories reveal about the native H36 cell. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

The native H36 cell comes from the shared fixture in [`conftest.py`](../conftest.py).

```bash
python -m pytest tests/native-observability
```

## [`test_finite_history_can_reconstruct_native_state`](test_native_observability.py#L19)

**Question.** Can a short history of port readings recover a cell's whole state?

**What the model shows.** Full-port readings at four times recover all 36 complex coordinates; a single snapshot does not.

**Open.** Noise and unknown driving are not included.

**Source.** [`research/distributed-vortex-recruitment/research/energy-registration/README.md`](../../research/distributed-vortex-recruitment/research/energy-registration/README.md)

## [`test_two_cell_receiver_history_exposes_link_choice`](test_native_observability.py#L38)

**Question.** Could a receiving cell tell which kind of link it is joined by?

**What the model shows.** Its port history over eight times differs clearly between a full and a filtered link.

**Open.** Which link the field uses.

**Source.** [`research/distributed-vortex-recruitment/research/energy-registration/README.md`](../../research/distributed-vortex-recruitment/research/energy-registration/README.md)

## [`test_cell_read_depends_on_neighbours`](test_native_observability.py#L56)

**Question.** Can a cell be read as if it were alone when its neighbour is active?

**What the model shows.** No: reading it with an isolated model leaves a state error and a residual, so the read depends on the neighbour.

**Open.** This agrees with Proof 26's starting point, that a closure depends on its neighbours and so reads them; how it reads them is open.

**Source.** [`research/distributed-vortex-recruitment/research/energy-registration/README.md`](../../research/distributed-vortex-recruitment/research/energy-registration/README.md)

## [`test_graph_distance_controls_first_nonzero_transfer`](test_native_observability.py#L80)

**Question.** How does a signal first reach a site three links away?

**What the model shows.** Transfer starts at the third order in time, with the amplitude the shortest path predicts.

**Open.** Hopping gives an onset set by distance, not a strict light cone.

**Source.** [`research/distributed-vortex-recruitment/research/energy-registration/README.md`](../../research/distributed-vortex-recruitment/research/energy-registration/README.md)

## [`test_symmetry_breaking_brightens_dark_mode`](test_native_observability.py#L101)

**Question.** Can a dark mode become visible at the ports?

**What the model shows.** A single onsite change breaks its cancellation, and its energy appears in the filtered read.

**Open.** Which physical asymmetry, if any, does this.

**Source.** [`research/distributed-vortex-recruitment/research/energy-registration/README.md`](../../research/distributed-vortex-recruitment/research/energy-registration/README.md)
