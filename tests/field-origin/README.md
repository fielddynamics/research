# Field Origin response

An exploration of how the Field Origin responds to several ports at once. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

```bash
python -m pytest tests/field-origin
```

## [`test_nonlinear_port_mixing_has_quadratic_leading_residual`](test_field_origin.py#L39)

**Question.** Does the Field Origin respond to two ports at once as the sum of each alone?

**What the model shows.** No: the mixed response departs from the sum, and the departure shrinks quadratically as the drive is halved, beyond what a frozen gain gives.

**Open.** This uses the inherited stationary gain; the vertex's own dynamics are not derived here.

**Source.** [`research/distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/README.md`](../../research/distributed-vortex-recruitment/research/gfd-orbital-throat-bridge/README.md)
