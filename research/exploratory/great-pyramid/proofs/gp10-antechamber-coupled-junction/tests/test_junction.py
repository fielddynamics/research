import itertools
import math

import numpy as np
import pytest

import model as m


@pytest.mark.parametrize("seed", range(6))
def test_reduced_singular_at_global_eigenvalues(seed):
    d = m.ThreeDomains(seed)
    for lam in d.global_eigs[1:6]:
        sv = np.linalg.svd(d.reduced(lam), compute_uv=False)
        assert sv[-1] / sv[0] < 1e-6


@pytest.mark.parametrize("seed", range(4))
def test_maps_symmetric_and_foster(seed):
    d = m.ThreeDomains(seed)
    for lam in (0.05, 0.2):
        for s in d.maps(lam):
            np.testing.assert_allclose(s, s.T, atol=1e-11)
        h = 1e-6
        ds = (d.maps(lam + h)[1] - d.maps(lam - h)[1]) / (2 * h)
        assert np.max(np.linalg.eigvalsh(0.5 * (ds + ds.T))) < 0


@pytest.mark.parametrize("n", [(1, 0, 0), (2, 2, 1), (4, 1, 3), (3, 1, 2), (0, 2, 1)])
def test_overlap_against_quadrature(n):
    x = np.linspace(m.DOOR_X1, m.DOOR_X2, 2001)
    z = np.linspace(0.0, m.DOOR_Z2, 2001)
    gx = np.trapezoid(np.cos(n[0] * math.pi * x / m.L_KC), x)
    gz = np.trapezoid(np.cos(n[2] * math.pi * z / m.H_KC), z)
    assert m.overlap(n) == pytest.approx(m.kc_norm(n) * gx * gz, rel=1e-6, abs=1e-12)


@pytest.mark.parametrize("k", range(6))
def test_doublet_degenerate_and_ratio(k):
    assert m.kc_freq((2, 2, k)) == pytest.approx(m.kc_freq((4, 1, k)), abs=1e-12)
    ga, gb = m.overlap((2, 2, k)), m.overlap((4, 1, k))
    assert abs(ga / gb) == pytest.approx(
        abs(m.cos_integral(2, m.DOOR_X1, m.DOOR_X2, m.L_KC) / m.cos_integral(4, m.DOOR_X1, m.DOOR_X2, m.L_KC)))


@pytest.mark.parametrize("off", [0.0, 0.3, 1.1, 2.0])
def test_dark_state_has_zero_flux(off):
    x1, x2 = off, off + m.W_P2
    g = np.array([m.overlap((2, 2, 1), x1, x2), m.overlap((4, 1, 1), x1, x2)])
    dark = np.array([g[1], -g[0]]) / np.linalg.norm(g)
    assert abs(g @ dark) < 1e-15


def test_kc_mode_count_below_120():
    n = sum(1 for q in itertools.product(range(15), range(8), range(9))
            if q != (0, 0, 0) and m.kc_freq(q) < 120.0)
    assert n == 89


def test_tolerance_split_is_small():
    assert max(m.doublet_split_bound(k) for k in range(4)) < 0.04
