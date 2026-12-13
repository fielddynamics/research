import math

import numpy as np
import pytest

import model as m


@pytest.mark.parametrize("w1,w2,hw,h", [(1.0, 2.0, 1.0, 3.0), (0.4, 0.9, 0.2, 1.7), (m.W1_AC, m.W2_AC, m.H_W, m.H_AC)])
def test_moments_reduce_to_rectangle_pieces(w1, w2, hw, h):
    a, m1, m2, x2 = m.section_moments(w1, w2, hw, h)
    assert a == pytest.approx(w1 * hw + w2 * (h - hw))
    assert m1 == pytest.approx(w1 * hw ** 2 / 2 + w2 * (h ** 2 - hw ** 2) / 2)
    assert m2 == pytest.approx(w1 * hw ** 3 / 3 + w2 * (h ** 3 - hw ** 3) / 3)
    assert x2 == pytest.approx(w1 ** 3 * hw / 12 + w2 ** 3 * (h - hw) / 12)


@pytest.mark.parametrize("w,h", [(1.0, 2.0), (1.651, 3.79349), (2.0, 0.7)])
def test_rectangle_benchmark(w, h):
    # equal tiers: an exact rectangle with analytic Neumann modes
    lam, vec, perm, mass, _ = m.section_fv(2, w1=w, w2=w, hw_east=0.5 * h, h=h, k=6)
    exact = sorted((p * math.pi / w) ** 2 + (q * math.pi / h) ** 2 for p in range(6) for q in range(6))[:6]
    np.testing.assert_allclose(lam, exact, rtol=2e-2, atol=1e-9)


@pytest.mark.parametrize("r", [1, 2, 3])
def test_zero_mode_and_mass(r):
    lam, vec, perm, mass, _ = m.section_fv(r)
    assert abs(lam[0]) < 1e-9
    assert mass.sum() == pytest.approx(m.A_AC, rel=1e-12)
    v0 = vec[:, 0] / vec[0, 0]
    np.testing.assert_allclose(v0, 1.0, atol=1e-6)


@pytest.mark.parametrize("r", [1, 2, 3])
def test_parity_classes_and_bounds(r):
    lam, vec, perm, mass, _ = m.section_fv(r)
    even, odd, err = m.classify(lam, vec, perm, mass)
    fe, fol, fou = m.band()
    assert err < 1e-10
    assert m.hz(even[0]) <= fe
    assert fol <= m.hz(odd[0]) <= fou


@pytest.mark.parametrize("r", [1, 2, 3])
def test_mass_orthogonality(r):
    lam, vec, perm, mass, _ = m.section_fv(r)
    g = vec.T @ (mass[:, None] * vec)
    np.testing.assert_allclose(g, np.diag(np.diag(g)), atol=1e-9)


@pytest.mark.parametrize("dw", [-0.5, -2.0, -6.0, 3.0])
def test_asymmetric_wainscot_breaks_parity(dw):
    _, v, _, ms, xy = m.section_fv(2, hw_west=m.H_W + dw * m.INCH)
    ov = m.probe_overlaps(v[:, 1:5], ms, xy)
    assert ov.min(axis=1).min() > 1e-5


def test_band_is_monotone_in_upper_width():
    # a wider upper tier lowers the odd lower bound pi/W2
    assert m.band(w2=1.8)[1] < m.band()[1]
