import math

import numpy as np
import pytest

import model as m

FREQS = [3.0, 17.0, 33.0, 50.0, 84.0, 121.0]


def k(f):
    return 2 * math.pi * f / m.C


@pytest.mark.parametrize("f", FREQS)
@pytest.mark.parametrize("model_name", ["segment", "compliance"])
def test_groove_chain_unitary_reciprocal(f, model_name):
    mm, eta = m.grooves(k(f), model_name)
    s = m.scatter(mm, m.A_AC, m.A_AC)
    assert abs(np.linalg.det(mm) - 1) < 1e-12
    np.testing.assert_allclose(s.conj().T @ s, np.eye(2), atol=1e-12)
    assert abs(s[0, 1] - s[1, 0]) < 1e-12
    assert abs(s[0, 0]) ** 2 <= math.tanh(eta) ** 2 + 1e-12
    assert abs(s[1, 0]) ** 2 >= 1 / math.cosh(eta) ** 2 - 1e-12


@pytest.mark.parametrize("seed", range(6))
def test_bound_position_independent(seed):
    rng = np.random.default_rng(seed)
    for _ in range(20):
        f = rng.uniform(2, 130)
        mm, eta = m.grooves(k(f), "segment", pitch=rng.uniform(0.6, 1.5), lead=rng.uniform(0.0, 1.0))
        s = m.scatter(mm, m.A_AC, m.A_AC)
        assert abs(s[0, 0]) ** 2 <= math.tanh(eta) ** 2 + 1e-12


@pytest.mark.parametrize("ratio", [0.3, 0.9, 1.1, 3.0])
@pytest.mark.parametrize("f", [10.0, 60.0])
def test_segment_eta_is_exact_for_one_segment(ratio, f):
    s = m.scatter(m.duct(ratio, 0.7, k(f)), 1.0, 1.0)
    eta = m.eta_segment(ratio, 0.7, k(f), 1.0)
    assert abs(s[0, 0]) ** 2 == pytest.approx(math.tanh(eta) ** 2, abs=1e-12)


@pytest.mark.parametrize("y", [0.01, 0.3, 2.0, 40.0])
def test_shunt_eta_is_exact_for_one_shunt(y):
    s = m.scatter(m.shunt(y), 1.0, 1.0)
    assert abs(s[0, 0]) ** 2 == pytest.approx(math.tanh(m.eta_shunt(y, 1.0)) ** 2, abs=1e-12)


@pytest.mark.parametrize("f", [0.25, 0.5, 1.0])
def test_compliance_misses_series_inertance(f):
    # widened segment = shunt compliance + equal-order reduced series inertance:
    # its low-frequency reflection amplitude is (2A + dA)/(A + dA) times the compliance's
    s1 = m.scatter(m.grooves(k(f), "segment")[0], m.A_AC, m.A_AC)
    s2 = m.scatter(m.grooves(k(f), "compliance")[0], m.A_AC, m.A_AC)
    ratio = (2 * m.A_AC + m.GROOVE_DA) / (m.A_AC + m.GROOVE_DA)
    assert abs(s1[0, 0]) / abs(s2[0, 0]) == pytest.approx(ratio, rel=2e-3)


def test_born_null_transmits():
    f = m.C / (6 * m.GROOVE_PITCH)
    s = m.scatter(m.grooves(k(f), "segment")[0], m.A_AC, m.A_AC)
    assert abs(s[1, 0]) ** 2 > 0.99999


@pytest.mark.parametrize("f", FREQS)
def test_full_chain_lossless(f):
    s = m.full_chain(k(f))
    np.testing.assert_allclose(s.conj().T @ s, np.eye(2), atol=1e-9)
    assert abs(s[0, 1] - s[1, 0]) < 1e-9


@pytest.mark.parametrize("g", [0.01, 0.1, 1.0])
@pytest.mark.parametrize("f", [7.0, 45.0, 110.0])
def test_full_chain_passive_loss(g, f):
    s = m.full_chain(k(f), y_extra=-1j * g * m.A_AC)
    assert np.linalg.norm(s, 2) <= 1 + 1e-12
    assert abs(s[0, 1] - s[1, 0]) < 1e-9


def test_gain_counterexample():
    s = m.scatter(m.shunt(0.2j), 1.0, 1.0)
    assert np.linalg.norm(s, 2) > 1.05


def test_nonreciprocal_counterexample():
    s = m.scatter(np.diag([1.0, 1.5]).astype(complex), 1.0, 1.0)
    assert abs(abs(s[0, 1]) - abs(s[1, 0])) > 0.1


@pytest.mark.parametrize("f", [20.0, 80.0, 130.0])
def test_passage_evanescent_below_cutoff(f):
    assert m.passage_cutoff(m.W_P2, m.H_P2) > f
    assert m.evanescent(f, m.L_P2, m.W_P2, m.H_P2) < math.exp(-1)
