"""Explorations of shared settlement across the faces and of the read's determinant."""
import numpy as np
import pytest
T = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 2


@pytest.mark.parametrize('r', [0.1, 0.5, 2, 8])
def test_projected_face_local_saturation_breaks_isotropy(r):
    """Question: Does it matter whether the four faces saturate separately or share one vacancy?

    What the model shows: For two equal-norm face drives, separate saturation gives
    unequal responses; a shared vacancy (Proof 27) gives equal ones.

    Open: How the faces share vacancy in the native dynamics.
    Source: proofs/collective-tetrad-settlement/PROOF.md
    """
    a = np.array([1, 1, -1, -1]) * r / 2
    b = np.array([3, -1, -1, -1]) * r / np.sqrt(12)
    P0 = T @ T.T
    f = lambda z: P0 @ (z / (1 + abs(z)))
    assert not np.isclose(np.linalg.norm(f(a)), np.linalg.norm(f(b)))
    assert np.isclose(np.linalg.norm(a / (1 + r)), np.linalg.norm(b / (1 + r)))
