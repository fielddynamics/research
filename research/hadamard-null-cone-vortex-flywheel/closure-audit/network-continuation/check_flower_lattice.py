"""Extend the Flower-pair stability check to nonzero Bloch wavevectors."""

import json
from itertools import product
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eig, eigh, eigvals


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "flower-pair"))
from solve_flower_pair import (AXIAL_FREQUENCY, AXIAL_GAIN, FILTERED, FULL, WINDING,
                               drive_matrix, flower_blocks, load_geometry, origin_read, port_geometry)


CELLS = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]])
NORM_RATIO = 1.1


def setup(native, weight):
    faces, inversion = port_geometry(native)
    _, plus, minus = flower_blocks(native, faces, inversion, weight, range(4))
    lam, vectors = eigh(plus)
    e = lam[0]
    inv_plus = (vectors[:, 1:] / (lam[1:] - e)) @ vectors[:, 1:].T
    polar_indices = native["O"][1:]
    eye = np.eye(native["d"])
    injections = eye[:, polar_indices]
    polar_r = np.trace(injections.T @ inv_plus @ injections) / 3
    odd_r = np.trace(injections.T @ np.linalg.solve(minus - e * eye, injections)) / 3
    k = odd_r / polar_r
    beta = 1 / (AXIAL_GAIN * np.sqrt(polar_r))
    circular = beta / polar_r * inv_plus @ injections @ WINDING
    occupation = np.vdot(circular, circular).real
    u = np.sqrt((NORM_RATIO - 1) * occupation) * vectors[:, 0] + circular
    bonds = [-face @ weight @ face.T for face in faces[:4]]
    _, chirality = origin_read(u, native["O"])
    return e, u, bonds, chirality, AXIAL_GAIN**2 * (3*k - 1) / (4*k)


def derivative_blocks(native, background, total_axial_cost, local_axial_cost=0.):
    e, wave, bonds, chirality, _ = background
    size, origin = native["d"], native["O"]
    dim = 2 * size + 6
    g, omega = AXIAL_GAIN, AXIAL_FREQUENCY
    b = wave[origin[1:]]
    p_base = g * chirality
    winding_axis = chirality / np.linalg.norm(chirality)
    axial_cost = total_axial_cost / len(bonds)
    shifted = native["H"] - e * np.eye(size)

    onsite_cols, cross_cols = [], [[] for _ in bonds]
    for column in np.eye(dim):
        dw = column[:size] + 1j * column[size:2 * size]
        dr, dp = column[-6:-3], column[-3:]
        db = dw[origin[1:]]
        dc = (-1j * (np.cross(db.conj(), b) + np.cross(b.conj(), db))).real
        radial_dc = np.dot(winding_axis, dc) * winding_axis
        onsite = shifted @ dw
        onsite[origin[1:]] += 1j * (np.cross(total_axial_cost * dc + local_axial_cost * radial_dc, b)
                                     - g * (np.cross(dp, b) + np.cross(p_base, db)))
        dw_dt = -1j * onsite
        onsite_cols.append(np.r_[dw_dt.real, dw_dt.imag, dp - g * dc, -omega**2 * dr])
        for bond, columns in zip(bonds, cross_cols):
            cross = bond @ dw
            cross[origin[1:]] -= 1j * axial_cost * np.cross(dc, b)
            dw_dt = -1j * cross
            columns.append(np.r_[dw_dt.real, dw_dt.imag, np.zeros(6)])
    return np.column_stack(onsite_cols), np.array([np.column_stack(columns) for columns in cross_cols])


def bloch(onsite, bonds, angles):
    # The phase multiplies the real-coordinate derivative block, which keeps
    # the complex wave and its conjugate in the correct Fourier sectors.
    phase = np.exp(1j * (CELLS @ angles))
    forward = np.einsum("i,ijk->jk", phase, bonds)
    backward = np.einsum("i,ijk->jk", phase.conj(), bonds)
    return np.block([[onsite, forward], [backward, onsite]])


def verify_real_space_derivative(native, background, cost, onsite, bonds, local_axial_cost=0.):
    e, wave, links, c_base, _ = background
    g, omega = AXIAL_GAIN, AXIAL_FREQUENCY
    size, origin = native["d"], native["O"]
    shape = (3, 3, 3, 2)
    site_count = np.prod(shape)
    shifts = (2 * np.pi / 3) * np.array([1, 0, -1])
    local_dim = 2 * size + 6
    local_direction = np.exp(0.37j * np.arange(2 * local_dim)).reshape(2, local_dim)
    mode = np.array([(local_direction[site[3]] * np.exp(1j * (shifts @ site[:3]))).real
                     for site in np.ndindex(shape)])
    prediction = (bloch(onsite, bonds, shifts) @ local_direction.ravel()).reshape(2, local_dim)
    predicted = np.array([(prediction[site[3]] * np.exp(1j * (shifts @ site[:3]))).real
                          for site in np.ndindex(shape)])
    axial_cost = cost / 4
    c_norm = np.linalg.norm(c_base)
    h = native["H"] - e * np.eye(size)

    def nonlinear_rhs(eps):
        perturbed = wave[None, :] + eps * (mode[:, :size] + 1j * mode[:, size:2 * size])
        r = eps * mode[:, -6:-3]
        p = g * c_base + eps * mode[:, -3:]
        axial = np.array([origin_read(w, origin)[1] for w in perturbed])
        raw = np.array([h @ w for w in perturbed])
        for index, site in enumerate(np.ndindex(shape)):
            dc = np.zeros(3)
            for offset, link in zip(CELLS, links):
                other_cell = tuple((np.array(site[:3]) + (-1)**site[3] * offset) % 3)
                neighbour = np.ravel_multi_index((*other_cell, 1 - site[3]), shape)
                raw[index] += link @ perturbed[neighbour]
                dc += axial[index] - axial[neighbour]
            radial_shift = (1 - c_norm / np.linalg.norm(axial[index])) * axial[index]
            raw[index, origin[1:]] += 1j * np.cross(axial_cost * dc - g * p[index]
                                                    + local_axial_cost * radial_shift, perturbed[index, origin[1:]])
        dt = -1j * raw
        return np.column_stack([dt.real, dt.imag, p - g * axial, -omega**2 * r]).reshape(site_count, local_dim)

    stationary_residual = np.linalg.norm(nonlinear_rhs(0.))
    assert stationary_residual < 2e-12
    step = 1e-5
    difference = (nonlinear_rhs(step) - nonlinear_rhs(-step)) / (2 * step)
    np.testing.assert_allclose(difference, predicted, atol=2e-8)
    return np.max(np.abs(difference - predicted))


def growth_rate(matrix):
    spectrum = eigvals(matrix, overwrite_a=True, check_finite=False)
    return float(spectrum.real.max())


def winding_phase_test(native, weight, background, blocks):
    e, wave, _, _, threshold = background
    faces, inversion = port_geometry(native)
    _, plus, _ = flower_blocks(native, faces, inversion, weight, range(4))
    values, vectors = eigh(plus)
    scalar = vectors[:, 0] * np.vdot(vectors[:, 0], wave)
    winding = wave - scalar
    phase = np.r_[-winding.imag, winding.real, np.zeros(6)] / np.linalg.norm(winding)
    even_phase = np.tile(phase, 2) / np.sqrt(2)
    pol = vectors[native["O"][1], 1:]
    r, r2, r3 = [np.sum(abs(pol)**2 / (values[1:] - e)**j) for j in (1, 2, 3)]
    # For a pure circular family the occupation is r2/(gain² r³),
    # so its frequency derivative follows from r'=r2 and r2'=2r3.
    occupation_derivative = (2 * r * r3 - 3 * r2**2) / (AXIAL_GAIN**2 * r**4)
    assert occupation_derivative < 0

    wavevector = np.array([1e-3, 0., 0.])
    roots, modes = eig(bloch(*blocks, wavevector))
    index = roots.real.argmax()
    overlap = abs(np.vdot(even_phase, modes[:, index]))**2
    assert overlap > 0.99999
    stronger = derivative_blocks(native, background, 8 * threshold)
    at_stronger_cost = growth_rate(bloch(*stronger, wavevector))
    assert at_stronger_cost > 1e-4
    return {"probe": wavevector.tolist(), "growth_rate": float(roots[index].real),
            "squared_winding_phase_overlap": overlap, "growth_at_eight_times_pair_cost": at_stronger_cost,
            "pure_winding_frequency_derivative_in_occupation": 1 / occupation_derivative}


def onsite_repair_checks(native, weight, background, cost, points):
    # Added energy zeta/2 (|C|-|C0|)^2 leaves the background exact.
    # zeta > gain² makes the reduced local circular potential convex in |C|.
    zeta = 1.05 * AXIAL_GAIN**2
    e, u, _, c0, _ = background
    faces, inversion = port_geometry(native)
    _, plus, _ = flower_blocks(native, faces, inversion, weight, range(4))
    shifted = plus - e * np.eye(native["d"])
    r = 1 / (AXIAL_GAIN**2 * np.linalg.norm(c0))
    b_projector = np.zeros_like(shifted)
    b_indices = native["O"][1:]
    b_projector[b_indices, b_indices] = 1.
    bound_matrix = shifted - b_projector / r
    assert eigh(bound_matrix, eigvals_only=True)[0] > -1e-11
    np.testing.assert_allclose(bound_matrix @ u, 0., atol=3e-13)

    blocks = derivative_blocks(native, background, cost, zeta)
    error = verify_real_space_derivative(native, background, cost, *blocks, local_axial_cost=zeta)
    largest = max(growth_rate(bloch(*blocks, angles)) for angles in points)
    return {"local_winding_cost": zeta, "total_axial_mismatch_cost": cost,
            "largest_sampled_growth": largest, "sample_count": len(points), "real_space_error": error}


def isotropic_critical_read(native, weight, background):
    # At zeta = gain², the corrected parallel-amplitude stiffness equals
    # the ordinary phase stiffness, making both transverse read slopes equal.
    e, wave, links, c0, threshold = background
    size, origin = native["d"], native["O"]
    faces, inversion = port_geometry(native)
    _, plus, minus = flower_blocks(native, faces, inversion, weight, range(4))
    _, eigenvectors = eigh(plus)
    scalar = eigenvectors[:, 0]
    winding = wave - scalar * np.vdot(scalar, wave)
    odd_inverse = np.linalg.inv(minus - e * np.eye(size))
    s = odd_inverse[origin[0], origin[0]]
    r = odd_inverse[origin[1], origin[1]]
    beta_squared = np.linalg.norm(c0)
    k = r * AXIAL_GAIN**2 * beta_squared
    a_squared = s * beta_squared * (1 - k**2) / (2 * r * k)
    population = a_squared / scalar[origin[0]]**2
    critical_state = np.sqrt(population) * scalar + winding
    critical = e, critical_state, links, c0, threshold
    onsite, bonds = derivative_blocks(native, critical, 0., AXIAL_GAIN**2)
    derivative_error = verify_real_space_derivative(native, critical, 0., onsite, bonds, AXIAL_GAIN**2)
    odd = onsite - np.sum(bonds, axis=0)
    columns = []
    for axis in np.eye(3):
        local = -1j * drive_matrix(axis, size, origin) @ critical_state
        dw = np.linalg.solve(odd, np.r_[local.real, local.imag, np.zeros(6)])
        variation = dw[:size] + 1j * dw[size:2 * size]
        ap, bp = critical_state[origin[0]], critical_state[origin[1:]]
        da, db = variation[origin[0]], variation[origin[1:]]
        columns.append(4 * np.real(ap.conj() * db + da.conj() * bp))
    response = np.column_stack(columns)
    expected = 4 * a_squared * r / (1 - k)
    np.testing.assert_allclose(response, expected * np.eye(3), atol=2e-12)
    return {"local_winding_cost": AXIAL_GAIN**2, "per_cell_scalar_occupation": population,
            "per_cell_total_occupation": population + np.vdot(winding, winding).real,
            "isotropic_susceptibility": expected, "real_space_error": derivative_error}


def stability_checks(native, weight):
    background = setup(native, weight)
    threshold = background[-1]
    repaired = 1.05 * threshold
    onsite, bonds = derivative_blocks(native, background, repaired)
    error = verify_real_space_derivative(native, background, repaired, onsite, bonds)
    k0 = growth_rate(bloch(onsite, bonds, np.zeros(3)))
    assert k0 < 1e-4
    raw = derivative_blocks(native, background, 0.)
    original_rate = growth_rate(bloch(*raw, np.zeros(3)))
    assert original_rate > 1

    spectrum = []
    points = []
    angles = np.linspace(0, np.pi, 7)
    for direction in product(np.r_[angles, -angles[1:-1]], repeat=3):
        # The conjugate block at -k has the same maximal real part.
        first = next((angle for angle in direction if abs(angle) > 1e-15), 0.)
        if first < 0:
            continue
        points.append(direction)
        spectrum.append({"angles": list(direction), "growth_rate": growth_rate(bloch(onsite, bonds, direction))})
    maximum = max(spectrum, key=lambda row: row["growth_rate"])
    assert maximum["growth_rate"] > 0.5
    witnesses = []
    for direction in [np.array([1, 0, 0]), np.array([1, 1, 0]), np.ones(3)]:
        for radius in [0.001, 0.003, 0.01, 0.03, 0.1, 0.3, 1., np.pi]:
            k = radius * direction
            witnesses.append({"angles": k.tolist(), "growth_rate": growth_rate(bloch(onsite, bonds, k))})

    filtered = np.array_equal(weight, FILTERED)
    repaired_results = onsite_repair_checks(native, weight, background, 0. if filtered else repaired, points)
    print("Local winding cost check:", repaired_results, flush=True)
    critical_read = isotropic_critical_read(native, weight, background)
    print("Isotropic critical read:", critical_read, flush=True)

    return {"occupation_ratio": NORM_RATIO, "total_axial_cost": repaired, "real_space_error": error,
            "unrepaired_zone_center_growth": original_rate, "repaired_zone_center_growth": k0,
            "largest_sampled_growth": maximum, "sample_count": len(spectrum), "ray_probes": witnesses,
            "long_wavelength_winding_phase": winding_phase_test(native, weight, background, (onsite, bonds)),
            "local_winding_cost": repaired_results, "critical_read": critical_read}


if __name__ == "__main__":
    native = load_geometry()
    results = {}
    for label, weight in [("full", FULL), ("filtered", FILTERED)]:
        results[label] = stability_checks(native, weight)
        print(label, {k: v for k, v in results[label].items() if k != "ray_probes"}, flush=True)
    Path(__file__).with_name("bloch_results.json").write_text(json.dumps(results, indent=2)+"\n")
