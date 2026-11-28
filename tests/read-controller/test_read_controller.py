"""Explorations of sequential reads in a live native cell."""
import numpy as np
from scipy.linalg import expm


def test_time_transport_recovers_common_snapshot_from_asynchronous_reads(native):
    """Question: Can reads taken one address at a time give one snapshot at a common time?

    What the model shows: With the cell's dynamics known, carrying each reading back
    recovers the initial state exactly; treating the readings as simultaneous does not.

    Open: How the field keeps its sequential sub-reads on one time.
    Source: research/3 sweep understanding/research_notes/NEXT_PROOF.md
    """
    h = native[0]
    rng = np.random.default_rng(11)
    z = rng.normal(size=36) + 1j * rng.normal(size=36)
    z /= np.linalg.norm(z)
    times = np.linspace(0, 0.08, 36)
    r = np.vstack([expm(-1j * h * t)[i] for i, t in enumerate(times)])
    y = r @ z
    assert np.linalg.cond(r) < 2
    np.testing.assert_allclose(np.linalg.solve(r, y), z, atol=1e-12)
    assert np.linalg.norm(y - z) > 0.04

def test_reversing_asynchronous_order_changes_naive_record(native):
    """Question: Does the order of sequential reads matter in a live cell?

    What the model shows: Yes: the same reads taken forward and backward give different
    records, although order does not matter for a frozen snapshot.

    Open: Which order the field uses (faces, then channels, then subchannels).
    Source: research/3 sweep understanding/research_notes/NEXT_PROOF.md
    """
    h = native[0]
    z = np.eye(36)[:, native[6][0]]
    times = np.linspace(0, 0.3, 36)

    def read(ts):
        return np.array([(expm(-1j * h * t) @ z)[i] for i, t in enumerate(ts)])
    assert np.linalg.norm(read(times) - read(times[::-1])) > 0.1
