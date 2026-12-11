"""Static surface spectrum in the critical filtered circulating model."""

import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import block_diag, eigh, null_space, solve
from scipy.optimize import brentq
from scipy.sparse import bmat, csr_matrix, eye
from scipy.sparse.linalg import spsolve
import sympy as sp


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "network-continuation"))
from check_flower_lattice import (AXIAL_GAIN, FILTERED, derivative_blocks, flower_blocks,
                                  isotropic_critical_read, load_geometry, port_geometry, setup)
from solve_flower_pair import real_block


def critical_local_hessian(native, faces, inversion):
    weight, size = FILTERED, native["d"]
    background = setup(native, weight)
    threshold = isotropic_critical_read(native, weight, background)
    e, wave, links, chirality, j_star = background
    _, plus, _ = flower_blocks(native, faces, inversion, weight, range(4))
    _, vectors = eigh(plus)
    scalar = vectors[:, 0]
    circular = wave - scalar * np.vdot(scalar, wave)
    u = np.sqrt(threshold["per_cell_scalar_occupation"]) * scalar + circular
    critical = e, u, links, chirality, j_star
    onsite, _ = derivative_blocks(native, critical, 0., AXIAL_GAIN**2)

    canonical = np.zeros_like(onsite)
    canonical[:size, size:2*size] = np.eye(size) / 2
    canonical[size:2*size, :size] = -np.eye(size) / 2
    canonical[-6:-3, -3:] = np.eye(3)
    canonical[-3:, -6:-3] = -np.eye(3)
    hessian = solve(canonical, onsite)
    np.testing.assert_allclose(hessian, hessian.T, atol=2e-13)
    h = hessian[:2*size, :2*size] - hessian[:2*size, 2*size:] @ solve(
        hessian[2*size:, 2*size:], hessian[2*size:, :2*size], assume_a="pos")
    h += 2 * real_block(sum(links))
    complex_h = h[:size, :size] + 1j * h[size:2*size, :size]
    np.testing.assert_allclose(real_block(complex_h), h, atol=2e-13)
    spectrum, eigenvectors = eigh(complex_h)
    assert abs(spectrum[:3]).max() < 1e-11 and spectrum[3] > 1.
    port = np.stack([np.sqrt(2) * face @ np.array([1, 1, 1, 6]) / np.sqrt(54) for face in faces[:4]])
    return u, spectrum, eigenvectors, port


def exact_port_ranks():
    signs = sp.Matrix([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    port = sp.ones(4, 1).row_join(signs[:, 0] + sp.I * signs[:, 1]).row_join(signs[:, 2])
    minors = [port[[j for j in range(4) if j != i], :].det() for i in range(4)]
    assert all(minor != 0 for minor in minors)
    [relation] = port.T.nullspace()
    assert all(rel != 0 for rel in relation)
    bottom = port[:3, :].row_join(-port[:3, :]).col_join(port[3, :].row_join(sp.zeros(1, 3)))
    interior = bottom.col_join(sp.zeros(1, 3).row_join(port[3, :]))
    assert bottom.rank() == interior.rank() == 4
    return [str(minor) for minor in minors], [str(rel) for rel in relation]


def polar_variation(base, variation, origin):
    a, b = base[origin[0]], base[origin[1:]]
    da, db = variation[origin[0]], variation[origin[1:]]
    return 2 * np.real(a.conj() * db + da.conj() * b)


def compact_modes(native, base, U, port, q):
    L = port @ U
    in_plane = np.column_stack([L[:3], -np.exp(1j * np.r_[0, q])[:, None] * L[:3]])
    surviving_normal_bond = np.r_[L[3], np.zeros(3)]
    missing_normal_bond = np.r_[np.zeros(3), L[3]]
    surface = np.vstack([in_plane, surviving_normal_bond])
    compact_boundary = null_space(surface, rcond=1e-10)
    compact_interior = null_space(np.vstack([surface, missing_normal_bond]), rcond=1e-10)
    result = {"q": q.tolist(), "surface_complex_nullity": compact_boundary.shape[1],
              "interior_complex_nullity": compact_interior.shape[1]}
    if compact_interior.shape[1] < compact_boundary.shape[1]:
        excess = compact_boundary - compact_interior @ (compact_interior.conj().T @ compact_boundary)
        normals, values, _ = np.linalg.svd(excess, full_matrices=False)
        assert values[0] > 1 - 1e-10 and values[1] < 1e-9
        mode = normals[:, 0]
        np.testing.assert_allclose(surface @ mode, 0., atol=2e-14)
        exposed = U @ mode[3:]
        origin = native["O"]
        polar = np.column_stack([polar_variation(base, phase * exposed, origin) for phase in (1, 1j)])
        result["exposed_wave_weight"] = float(np.vdot(exposed, exposed).real)
        result["boundary_excess_polar_variation_singular_values"] = np.linalg.svd(polar, compute_uv=False).tolist()
        assert np.linalg.norm(polar) > 0.1
    return result


def normal_chain_coefficients(port_eigen, spectrum, q, energy):
    # In bond space eliminate the local gapped sector. E=0 is the continuous
    # extension of this pencil from the positive spectrum.
    weights = np.r_[np.ones(3), -energy / (spectrum[3:] - energy)]
    gram = (port_eigen * weights) @ port_eigen.conj().T
    plane = np.exp(1j * np.r_[0, q])
    plane_block = gram[:3, :3] * (1 + np.outer(plane, plane.conj())) - energy * np.eye(3)
    X = solve(plane_block, gram[:3, 3], assume_a="pos")
    Y = solve(plane_block, plane * gram[:3, 3], assume_a="pos")
    p = gram[:3, 3]
    b = -(np.vdot(p, Y))
    a = (2 * gram[3, 3] - energy - np.vdot(p, X) - np.vdot(plane*p, Y)).real
    return a, b


def first_positive_threshold(port_eigen, spectrum, q, depth=None):
    angle = 1. if depth is None else np.cos(np.pi/depth)

    def lower(energy):
        diag, hop = normal_chain_coefficients(port_eigen, spectrum, q, energy)
        return diag - 2 * abs(hop) * angle

    low_value = lower(0.)
    assert low_value > -1e-10
    if low_value < 1e-12:
        return 0.
    return brentq(lower, 0., 0.03, xtol=1e-13)


def exposed_polar_green(port_eigen, spectrum, w, q, energy):
    # Woodbury in bond space. The source is on the exposed B site, whose
    # three plane bonds are intact and whose normal bond is missing.
    inv = 1 / (spectrum - energy)
    site_response = inv * w
    plane = np.exp(1j*np.r_[0, q])
    projected_source = -plane * (port_eigen[:3] @ site_response)
    weights = -energy * inv
    gram = (port_eigen * weights) @ port_eigen.conj().T
    plane_block = gram[:3, :3] * (1 + np.outer(plane, plane.conj())) - energy * np.eye(3)
    plane_response = solve(plane_block, projected_source, assume_a="pos")
    a, b = normal_chain_coefficients(port_eigen, spectrum, q, energy)
    assert a > 2*abs(b)
    chain_response = 2 / (a + np.sqrt((a - 2*abs(b)) * (a + 2*abs(b))))
    normal_source = np.vdot(gram[:3, 3], plane_response)
    return float((np.vdot(w, site_response) + energy * (
        np.vdot(projected_source, plane_response) + abs(normal_source)**2 * chain_response)).real)


def check_surface_green_in_slab(spectrum, basis, port, w, q, energy, expected):
    depth = 128
    onsite = (basis * spectrum) @ basis.conj().T
    bond = [np.outer(row.conj(), row) for row in port]
    inplane = sum(bond[:3]); plane = np.exp(1j*np.r_[0, q])
    cross = -sum(p * h for p, h in zip(plane, bond[:3]))
    main = np.block([[onsite+inplane+bond[3], cross],
                     [cross.conj().T, onsite+inplane+bond[3]]])
    zero = np.zeros_like(onsite)
    between = np.block([[zero,-bond[3]],[zero,zero]])
    bottom = np.block([[zero,zero],[zero,bond[3]]])
    top = np.block([[bond[3],zero],[zero,zero]])
    blocks = [[None for _ in range(depth)] for _ in range(depth)]
    for i in range(depth):
        blocks[i][i] = csr_matrix(main - (bottom if i == 0 else top if i == depth-1 else 0))
        if i < depth-1:
            blocks[i][i+1] = csr_matrix(between)
            blocks[i+1][i] = csr_matrix(between.conj().T)
    slab = bmat(blocks, format="csc")
    source = np.zeros(slab.shape[0], complex)
    size = len(onsite)
    source[size:2*size] = w
    response = spsolve(slab-energy*eye(slab.shape[0],format="csc"), source)
    actual = np.vdot(source, response).real
    np.testing.assert_allclose(actual, expected, rtol=1e-6)
    return float(abs(actual-expected))


def dispersive_surface_probe(native, base, spectrum, basis, port):
    # Added boundary-only penalty on differences of a complex polar port.
    # Its real quadrature is half the variation of P along the chosen axis.
    eta = 0.0005
    origin = native["O"]
    w = np.zeros(len(base), complex)
    w[origin[0]] = base[origin[1]]
    w[origin[1]] = base[origin[0]]
    weights = basis.conj().T @ w
    modes = []
    for direction in (np.array([1., 0.]), np.array([0., 1.]), np.ones(2)/np.sqrt(2), np.array([1., -1.])/np.sqrt(2)):
        for magnitude in (0.005, 0.01, 0.02, 0.04):
            q = magnitude * direction
            tau = eta * (4 * np.sin(q/2)**2).sum()
            edge = first_positive_threshold(port @ basis, spectrum, q)
            upper = tau * np.vdot(w, w).real
            assert upper < edge / 2
            green = lambda energy: exposed_polar_green(port @ basis, spectrum, weights, q, energy)
            energy = brentq(lambda energy: 1 + tau * green(energy), upper*1e-4, upper, xtol=2e-16)
            dE = energy * 1e-4
            derivative = (green(energy+dE) - green(energy-dE))/(2*dE)
            weight = 1/(tau**2 * derivative)
            assert weight > 0.1
            modes.append({"q": q.tolist(), "surface_energy": energy, "positive_bulk_edge": edge,
                          "energy_over_q_squared": energy/magnitude**2, "exposed_polar_port_weight": weight})
    check_q = np.array([0.15, 0.05]); check_energy = 0.3 * first_positive_threshold(port @ basis, spectrum, check_q)
    expected = exposed_polar_green(port @ basis, spectrum, weights, check_q, check_energy)
    discrepancy = check_surface_green_in_slab(spectrum, basis, port, w, check_q, check_energy, expected)
    small_q = [m for m in modes if np.linalg.norm(m["q"]) < 0.006]
    weighted_density_proxy = [m["exposed_polar_port_weight"] / (4*np.pi*m["energy_over_q_squared"])
                              for m in small_q]
    print("Added boundary term, first entry:", modes[0], "finite slab Green error:", discrepancy, flush=True)
    return {"added_boundary_stiffness": eta, "finite_slab_green_error": discrepancy,
            "weighted_density_proxy_at_q_0p005": weighted_density_proxy, "surface_poles": modes}


if __name__ == "__main__":
    native = load_geometry()
    faces, inversion = port_geometry(native)
    base, spectrum, basis, port = critical_local_hessian(native, faces, inversion)
    minors, relation = exact_port_ranks()
    port_eigen = port @ basis
    exact_zero = normal_chain_coefficients(port_eigen, spectrum, np.zeros(2), 0.)
    np.testing.assert_allclose(exact_zero[0], 2 * abs(exact_zero[1]), atol=2e-14)
    assert abs(exact_zero[1]) > 1e-3
    compact_data = [compact_modes(native, base, basis[:, :3], port, np.array(q))
                    for q in [(0, 0), (0.005, 0), (0, 0.005), (0.1, 0.07), (0.5, 0.15)]]
    assert compact_data[0]["interior_complex_nullity"] == 2
    assert all(d["interior_complex_nullity"] == 1 for d in compact_data[1:])
    data = []
    for q in [(0., 0.), (0.005, 0.), (0.01, 0.), (0.02, 0.), (0.04, 0.)]:
        wavevector = np.array(q)
        bulk = first_positive_threshold(port_eigen, spectrum, wavevector)
        for depth in (16, 32, 64, 128):
            slab = first_positive_threshold(port_eigen, spectrum, wavevector, depth)
            assert slab > bulk
            data.append({"q": list(q), "depth": depth, "bulk_positive_edge": bulk,
                         "slab_positive_edge": slab, "slab_minus_bulk": slab-bulk})
    for row in compact_data:
        print("Compact mode", row)
    for row in data:
        if row["depth"] in (16, 128):
            print("Positive threshold", row)
    results = {"onsite_zero_modes_complex": 3, "onsite_positive_gap": spectrum[3],
               "port_minors_unscaled": minors, "unscaled_port_left_relation": relation,
               "normal_chain_zero_diagonal": exact_zero[0], "normal_chain_zero_hopping_magnitude": abs(exact_zero[1]),
               "compact_modes": compact_data, "positive_thresholds": data,
               "added_boundary_term": dispersive_surface_probe(native, base, spectrum, basis, port)}
    Path(__file__).with_name("critical_results.json").write_text(json.dumps(results, indent=2)+"\n")
