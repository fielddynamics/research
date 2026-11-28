# Settlement dynamics

Explorations of Proof 27's optional settlement rate under changing drives. These are explorations: each test asks a question of a model built from GFD's own structures and records what the model shows. None of them sets what the field must do.

The native H36 cell comes from the shared fixture in [`conftest.py`](../conftest.py).

```bash
python -m pytest tests/settlement-dynamics
```

## [`test_rate_jacobian_has_distinct_longitudinal_and_transverse_times`](test_settlement_dynamics.py#L16)

**Question.** Under Proof 27's optional rate, does settlement relax at one rate in every direction?

**What the model shows.** At drive R = 3 it relaxes at rate 4 along the drive and 1 across it.

**Open.** The rate is optional in Proof 27, and its units are dimensionless.

**Source.** [`proofs/collective-tetrad-settlement/PROOF.md`](../../proofs/collective-tetrad-settlement/PROOF.md)

## [`test_rotating_drive_lag`](test_settlement_dynamics.py#L32)

**Question.** What does settlement do when the drive turns?

**What the model shows.** At R = 2 and angular rate 0.7 the response trails the drive by a fixed angle, matched by an independent rotating-frame solution.

**Vortex reading.** A vortex stirred by a turning drive trails it.

**Open.** Whether galaxies show such a lag.

**Source.** [`proofs/collective-tetrad-settlement/PROOF.md`](../../proofs/collective-tetrad-settlement/PROOF.md)

## [`test_small_signal_frequency_response_matches_linearized_settlement`](test_settlement_dynamics.py#L55)

**Question.** How does settlement answer a small oscillating drive?

**What the model shows.** About R = 2 the response has gain 1/[3(3 + iω)], in amplitude and phase.

**Open.** A signature of the optional rate that a native model could be compared with.

**Source.** [`proofs/collective-tetrad-settlement/PROOF.md`](../../proofs/collective-tetrad-settlement/PROOF.md)
