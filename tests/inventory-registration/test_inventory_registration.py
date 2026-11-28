"""Explorations of which reads register the native cell's dark energy."""
import numpy as np
import pytest
from scipy.linalg import null_space


def dark(native, e):
    """Find the simultaneous filtered, origin and eigenvalue nullspace for energy e."""
    H, O, A, S, F, C, base, W = native
    return null_space(np.vstack([H - e * np.eye(36), C, np.eye(36)[O]]))


@pytest.mark.parametrize('i', range(5))
def test_origin_incident_vertex_and_dark_modes(native, i):
    """Question: Does the symmetric vertex on the Field Origin's own bonds register the dark modes?

    What the model shows: This vertex annihilates both dark eigenspaces, so it registers
    none of their energy.

    Open: This is one vertex form; others are not examined.
    Source: research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md
    """
    H, O = native[:2]
    P0 = np.zeros_like(H)
    P0[O, O] = 1
    V = (P0 @ H + H @ P0) / 2
    for e in (0, 2):
        assert np.linalg.norm(V @ dark(native, e)[:, i]) < 1e-10


def test_full_port_read_resolves_entire_filtered_dark_subspace(native):
    """Question: Does a full-port read see the energy that a filtered read misses?

    What the model shows: Over both dark eigenspaces the filtered read is blind, while
    the full read has ten nonzero singular values and recovers every coefficient.

    Open: Whether the field reads its full ports.
    Source: research/distributed-vortex-recruitment/research/gfd-causal-workload-research/README.md
    """
    N = np.column_stack([dark(native,0),dark(native,2)])
    R = np.concatenate(native[4],axis=1).T
    np.testing.assert_allclose(N.T@N,np.eye(10),atol=1e-10)
    assert np.linalg.norm(native[5]@N) < 1e-10
    observed = R@N
    singular = np.linalg.svd(observed,compute_uv=False)
    assert singular[-1] > 0.1
    np.testing.assert_allclose(np.linalg.pinv(observed)@observed,np.eye(10),atol=1e-10)
