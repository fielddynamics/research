"""Algebra and response of the native Flower pair and its axial extension."""

import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
import sympy as sp


FULL = np.array([[0, 2, 2, 1], [2, 0, 2, 1], [2, 2, 0, 1], [1, 1, 1, 6]]) / 9
FILTERED = np.outer([1, 1, 1, 6], [1, 1, 1, 6]) / 54
WINDING = np.array([1, 1j, 0]) / np.sqrt(2)
AXIAL_GAIN = 0.7  # The illustrative value in Coupled Field Origins.
AXIAL_FREQUENCY = 1.3


def load_geometry():
    path = Path(__file__).resolve().parents[2] / "verify_coupled_origins.py"
    namespace = {"__file__": str(path)}
    prefix, _ = path.read_text().split("ck('33 original geometric positions;", maxsplit=1)
    exec(compile(prefix, str(path), "exec"), namespace)
    return namespace


def port_geometry(native):
    size, origin = native["d"], native["O"]
    eye = np.eye(size)
    faces = []
    for face in range(8):
        chamber = range(4 * (face // 4), 4 * (face // 4 + 1))
        indices = [native["idx"][face, other] for other in chamber if other != face]
        faces.append(eye[:, indices + [native["base"][face]]])
    inversion = eye.copy()
    inversion[np.ix_(origin[1:], origin[1:])] *= -1
    for i in range(4):
        inversion -= faces[i] @ faces[i].T + faces[i + 4] @ faces[i + 4].T
        inversion += faces[i] @ faces[i + 4].T + faces[i + 4] @ faces[i].T
    np.testing.assert_array_equal(inversion @ inversion, eye)
    np.testing.assert_array_equal(inversion @ native["H"], native["H"] @ inversion)
    return faces, inversion


def flower_blocks(native, faces, inversion, weight, bonds):
    H = native["H"].astype(float)
    intercell = -sum(faces[i] @ weight @ faces[i + 4].T for i in bonds)
    local = -intercell @ inversion
    np.testing.assert_allclose(local, local.T, atol=1e-15)
    pair = np.block([[H, intercell], [intercell.T, H]])
    return pair, H - local, H + local


def origin_read(state, origin):
    a, b = state[origin[0]], state[origin[1:]]
    return 2 * np.real(a.conjugate() * b), (-1j * np.cross(b.conj(), b)).real


def drive_matrix(direction, size, origin):
    drive = np.zeros((size, size))
    drive[origin[0], origin[1:]] = direction
    drive[origin[1:], origin[0]] = direction
    return drive


def real_block(matrix):
    return np.block([[matrix.real, -matrix.imag], [matrix.imag, matrix.real]])


def exact_phase_energy():
    m, w, v, qi, relative = sp.symbols("m w v qi delta", real=True)
    full = sp.Matrix((9 * FULL).round().astype(int)) / 9
    filtered = sp.Matrix(np.outer([1, 1, 1, 6], [1, 1, 1, 6])) / 54
    common = sp.Matrix([m, m, m, w])
    difference = sp.Matrix([1, -1, 0, 0])
    assert full * difference == -sp.Rational(2, 9) * difference
    assert filtered * difference == sp.zeros(4, 1)
    full_q = sp.expand(qi**2 * (common.T * full * common)[0]
                       - sp.Rational(2, 9) * v**2 * (4 - sp.Rational(4, 3) * qi**2))
    filtered_q = sp.factor(qi**2 * (common.T * filtered * common)[0])
    full_axis = sp.factor(2 * full_q.subs(qi, 0) * sp.cos(relative))
    assert full_axis == -sp.Rational(16, 9) * v**2 * sp.cos(relative)
    assert filtered_q.subs(qi, 0) == 0
    print("Exact projected phase term, spin along bond:", full_axis, "(full), 0 (filtered)")
    return {"full_quadratic_port_weight": str(full_q), "filtered_quadratic_port_weight": str(filtered_q)}


def exact_origin_tangent():
    """Invert the three-complex-coordinate tangent in the circular basis."""
    k = sp.symbols("k", real=True)
    b = sp.Matrix([1, sp.I, 0]) / sp.sqrt(2)
    spin = sp.Matrix([0, 0, 1])
    columns, read_columns = [], []
    for phase in (1, sp.I):
        for direction in sp.eye(3).columnspace():
            v = phase * direction
            dc = -sp.I * (v.conjugate().cross(b) + b.conjugate().cross(v))
            w = sp.simplify(v - sp.I * k * (spin.cross(v) + dc.cross(b)))
            columns.append(sp.re(w).col_join(sp.im(w)))
            read_columns.append(sp.simplify(dc))
    operator = sp.Matrix.hstack(*columns)
    diagonal = sp.Matrix([(1 - k) / ((1 + k) * (1 - 3 * k)), 1 / (1 - k**2), 1 / (1 - k)])
    assert sp.simplify(operator.inv()[:3, :3] - sp.diag(*diagonal)) == sp.zeros(3)
    determinant = sp.factor(operator.det())
    assert sp.simplify(determinant - (k - 1)**3 * (k + 1)**2 * (3 * k - 1)) == 0
    assert operator.eigenvals() == {1 - 3*k: 1, 1 + k: 2, 1 - k: 3}
    chirality_read = sp.Matrix.hstack(*read_columns)
    penalty = chirality_read.T * chirality_read
    negative_axis = sp.Matrix([1, 0, 0, 0, 1, 0]) / sp.sqrt(2)
    assert penalty * negative_axis == 4 * negative_axis
    assert sp.simplify(operator * negative_axis - (1 - 3*k) * negative_axis) == sp.zeros(6, 1)
    print("Exact reduced odd-origin determinant:", determinant)
    return sp.lambdify(k, diagonal, "numpy")


def bare_response(native, blocks, inversion, periodic):
    pair, plus, minus = blocks
    size, origin = native["d"], native["O"]
    values, vectors = eigh(plus)
    lam, local = values[0], vectors[:, 0]
    if local[origin[0]] < 0:
        local = -local
    gap = min(values[1], eigh(minus, eigvals_only=True)[0]) - lam
    assert gap > 0
    pair_vector = np.r_[local, inversion @ local] / np.sqrt(2)
    np.testing.assert_allclose(pair @ pair_vector, lam * pair_vector, atol=2e-14)
    operators = [drive_matrix(axis, size, origin) for axis in np.eye(3)]
    source = np.column_stack([operator @ local for operator in operators])
    susceptibility = 2 * source.T @ np.linalg.solve(minus - lam * np.eye(size), source)
    assert np.linalg.eigvalsh(susceptibility)[0] > 0

    p, _ = origin_read(pair_vector[:size], origin)
    other_p, _ = origin_read(pair_vector[size:], origin)
    np.testing.assert_allclose(p + other_p, 0., atol=1e-15)
    if periodic:
        np.testing.assert_allclose(susceptibility, np.trace(susceptibility) / 3 * np.eye(3), atol=1e-13)
    else:
        bond_axis = native["S"][0] / np.sqrt(3)
        longitudinal = bond_axis @ susceptibility @ bond_axis
        transverse = (np.trace(susceptibility) - longitudinal) / 2
        np.testing.assert_allclose(susceptibility, transverse * np.eye(3)
                                   + (longitudinal - transverse) * np.outer(bond_axis, bond_axis), atol=1e-13)

    step = 1e-3
    e_zero = eigh(pair, eigvals_only=True)[0]
    for direction in [*np.eye(3), np.array([1, -2, 3]) / np.sqrt(14)]:
        drive = drive_matrix(direction, size, origin)
        pair_drive = np.kron(np.eye(2), drive)
        e_plus = eigh(pair - step * pair_drive, eigvals_only=True)[0]
        e_minus = eigh(pair + step * pair_drive, eigvals_only=True)[0]
        np.testing.assert_allclose((e_plus + e_minus - 2 * e_zero) / step**2,
                                   -direction @ susceptibility @ direction, atol=2e-7)
    return {"frequency": lam, "spectral_gap": gap, "one_origin_polar_read_norm": np.linalg.norm(p),
            "susceptibility_eigenvalues": np.linalg.eigvalsh(susceptibility).tolist()}


def certify_resolvent_ratio(native, blocks, lower, upper):
    """Use rational endpoints and exact inertia to certify the observed instability range."""
    _, plus, minus = blocks
    size, origin = native["d"], native["O"]
    # 54 clears every denominator of the published two kernels.
    matrices = [sp.Matrix(np.rint(54 * matrix).astype(int)) / 54 for matrix in (plus, minus)]
    for numerical, rational in zip((plus, minus), matrices):
        np.testing.assert_allclose(numerical, np.array(rational, float), atol=1e-15)
    identity = sp.eye(size)
    lambda_bounds = [sp.Rational(lower), sp.Rational(upper)]
    endpoint_resolvents = []
    inertias = []
    for matrix in matrices:
        resolvents, counts = [], []
        for endpoint in lambda_bounds:
            shifted = matrix - endpoint * identity
            _, pivots = shifted.LDLdecomposition(hermitian=False)
            counts.append(sum(bool(p < 0) for p in pivots.diagonal()))
            value = shifted.inv(method="DM")[origin[1], origin[1]]
            resolvents.append(value)
        endpoint_resolvents.append(resolvents)
        inertias.append(counts)
    assert inertias == [[0, 1], [0, 0]]

    # The scalar-block root is the sole H+ pole in the bracket. No polar
    # coordinate projects onto this block, so its resolvent is monotone there.
    scalar = sp.zeros(size, 5)
    for chamber in range(2):
        for (face, _), site in native["idx"].items():
            if face // 4 == chamber:
                scalar[site, 2 * chamber] = 1
        for site in native["base"][4 * chamber:4 * (chamber + 1)]:
            scalar[site, 2 * chamber + 1] = 1
    scalar[origin[0], 4] = 1
    restriction = (scalar.T * scalar).inv() * scalar.T * matrices[0] * scalar
    assert matrices[0] * scalar == scalar * restriction
    determinants = [(restriction - endpoint * sp.eye(5)).det() for endpoint in lambda_bounds]
    assert determinants[0] * determinants[1] < 0
    (plus_low, plus_high), (minus_low, minus_high) = endpoint_resolvents
    bounds = minus_low / plus_high, minus_high / plus_low
    assert sp.Rational(94, 100) < bounds[0] < bounds[1] < sp.Rational(95, 100)
    print("Rational certificate for r/R:", *(float(bound) for bound in bounds))
    return [float(bound) for bound in bounds]


def axial_orbit_matrix(state, origin, gain):
    b = state[origin[1:]]
    _, c = origin_read(state, origin)
    axes = np.eye(len(state))
    tangent = []
    for variation in np.column_stack([axes, 1j * axes]).T:
        db = variation[origin[1:]]
        dc = (-1j * (np.cross(db.conj(), b) + np.cross(b.conj(), db))).real
        column = np.zeros(len(state), complex)
        column[origin[1:]] = -1j * gain**2 * (np.cross(c, db) + np.cross(dc, b))
        tangent.append(np.r_[column.real, column.imag])
    result = np.array(tangent).T
    np.testing.assert_allclose(result, result.T, atol=1e-10)
    return result


def axial_gradient(state, origin, gain):
    _, c = origin_read(state, origin)
    gradient = np.zeros(len(state), complex)
    gradient[origin[1:]] = -1j * gain**2 * np.cross(c, state[origin[1:]])
    return gradient


def dynamic_spectrum(native, blocks, inversion, state, lam, mismatch_cost=0.):
    pair, plus, minus = blocks
    size, origin = native["d"], native["O"]
    gain, frequency = AXIAL_GAIN, AXIAL_FREQUENCY
    b = state[origin[1:]]
    _, c = origin_read(state, origin)
    momentum = gain * c
    wave = np.r_[state, inversion @ state]
    momenta = np.tile(momentum, (2, 1))

    def rhs(wave, receiver_x, receiver_p):
        energy_gradient = (pair - lam * np.eye(2 * size)) @ wave
        chirality = []
        for i in range(2):
            shifted_origin = (size * i + np.array(origin)).tolist()
            polar_indices = shifted_origin[1:]
            _, c = origin_read(wave, shifted_origin)
            chirality.append(c)
            energy_gradient[polar_indices] -= 1j * gain * np.cross(receiver_p[i], wave[polar_indices])
        difference = chirality[0] - chirality[1]
        for i in range(2):
            polar_indices = size * i + np.array(origin[1:])
            energy_gradient[polar_indices] += (-1)**i * 1j * mismatch_cost * np.cross(difference, wave[polar_indices])
        return -1j * energy_gradient, receiver_p - gain * np.array(chirality), -frequency**2 * receiver_x

    growth = []
    for symmetry, block in ((1, plus), (-1, minus)):
        def tangent(variation):
            dw = variation[:size] + 1j * variation[size:2 * size]
            dx, dp = variation[-6:-3], variation[-3:]
            db = dw[origin[1:]]
            dc = (-1j * (np.cross(db.conj(), b) + np.cross(b.conj(), db))).real
            derivative = (block - lam * np.eye(size)) @ dw
            derivative[origin[1:]] -= 1j * gain * (np.cross(momentum, db) + np.cross(dp, b))
            if symmetry == -1:
                derivative[origin[1:]] += 2j * mismatch_cost * np.cross(dc, b)
            dw_dt = -1j * derivative
            return dw_dt, dp - gain * dc, -frequency**2 * dx

        def flatten(derivatives):
            wave_dt, x_dt, p_dt = derivatives
            return np.r_[wave_dt.real, wave_dt.imag, x_dt, p_dt]

        jac = np.column_stack([flatten(tangent(direction)) for direction in np.eye(2 * size + 6)])
        growth.append(max(np.linalg.eigvals(jac).real))
        probe = np.cos(np.arange(2 * size + 6))
        dw = probe[:size] + 1j * probe[size:2 * size]
        dpair = np.r_[dw, symmetry * (inversion @ dw)]
        dx = np.array([probe[-6:-3], symmetry * probe[-6:-3]])
        dp = np.array([probe[-3:], symmetry * probe[-3:]])
        step = 1e-5
        forward = rhs(wave + step * dpair, step * dx, momenta + step * dp)
        backward = rhs(wave - step * dpair, -step * dx, momenta - step * dp)
        diff = [(f - b) / (2 * step) for f, b in zip(forward, backward)]
        np.testing.assert_allclose(flatten((diff[0][:size], diff[1][0], diff[2][0])), jac @ probe, atol=2e-8)
    return growth


def axial_coexistence(native, blocks, inversion, norm_ratio, origin_tangent):
    pair, plus, minus = blocks
    size, origin = native["d"], native["O"]
    values, vectors = eigh(plus)
    lam, scalar = values[0], vectors[:, 0]
    if scalar[origin[0]] < 0:
        scalar = -scalar
    np.testing.assert_allclose(scalar[origin[1:]], 0, atol=1e-14)
    polar_basis = np.eye(size)[:, origin[1:]]
    reduced_inverse = (vectors[:, 1:] / (values[1:] - lam)) @ vectors[:, 1:].T
    image = reduced_inverse @ polar_basis
    R = np.trace(polar_basis.T @ image) / 3
    R2 = np.trace(image.T @ image) / 3
    np.testing.assert_allclose(polar_basis.T @ image, R * np.eye(3), atol=2e-14)
    np.testing.assert_allclose(image.T @ image, R2 * np.eye(3), atol=2e-14)
    assert R > 0

    beta = 1 / (AXIAL_GAIN * np.sqrt(R))
    polar = beta / R * image @ WINDING
    threshold = R2 / (AXIAL_GAIN**2 * R**3)
    np.testing.assert_allclose(np.vdot(polar, polar).real, threshold, rtol=1e-13)
    state = np.sqrt((norm_ratio - 1) * threshold) * scalar + polar
    other = inversion @ state
    local_p, local_c = origin_read(state, origin)
    other_p, other_c = origin_read(other, origin)
    np.testing.assert_allclose(local_p + other_p, 0., atol=1e-13)
    np.testing.assert_allclose(local_c, other_c, atol=1e-13)
    np.testing.assert_allclose(local_c, [0, 0, beta**2], atol=1e-13)
    assert np.linalg.norm(local_p) > 0

    wave = np.r_[state, other]
    nonlinear = np.r_[axial_gradient(state, origin, AXIAL_GAIN),
                      axial_gradient(other, origin, AXIAL_GAIN)]
    residual = np.linalg.norm(pair @ wave + nonlinear - lam * wave)
    assert residual < 1e-11

    current = native["J"](native["H"], state)
    ring_means = [np.mean([current[i, j] for i, j in zip(ring, ring[1:] + ring[:1])])
                  for ring in native["rings"]]
    assert min(abs(np.array(ring_means))) > 1e-5

    # A uniform polar drive is odd under midpoint inversion. Only that sector
    # enters the first-order equations and it preserves the total norm to order one.
    jacobian = real_block(minus - lam * np.eye(size)) + axial_orbit_matrix(state, origin, AXIAL_GAIN)
    sources = np.column_stack([drive_matrix(axis, size, origin) @ state for axis in np.eye(3)])
    real_sources = np.vstack([sources.real, sources.imag])
    response = np.linalg.solve(jacobian, real_sources)
    susceptibility = 4 * real_sources.T @ response
    np.testing.assert_allclose(susceptibility, susceptibility.T, atol=5e-10)

    odd_resolvent = np.linalg.inv(minus - lam * np.eye(size))
    odd_polar = polar_basis.T @ odd_resolvent @ polar_basis
    r = np.trace(odd_polar) / 3
    s = odd_resolvent[origin[0], origin[0]]
    np.testing.assert_allclose(odd_polar, r * np.eye(3), atol=2e-14)
    np.testing.assert_allclose(odd_resolvent[origin[0], origin[1:]], 0., atol=2e-14)
    k = r / R
    assert 1 / 3 < k < 1
    a = state[origin[0]].real
    diagonal = 4 * (a**2 * r * origin_tangent(k).ravel() + s * beta**2 / 2 * np.array([1, 1, 0]))
    np.testing.assert_allclose(susceptibility, np.diag(diagonal), atol=2e-10)
    assert diagonal[1] > diagonal[0] and diagonal[2] > 0

    step = 1e-5
    for axis in range(3):
        variation = response[:size, axis] + 1j * response[size:, axis]
        analytic = response[:, axis]
        eps = step / max(1., np.linalg.norm(analytic))
        plus_state = state + eps * variation
        minus_state = state - eps * variation
        diff = (axial_gradient(plus_state, origin, AXIAL_GAIN)
                - axial_gradient(minus_state, origin, AXIAL_GAIN)) / (2 * eps)
        lhs = (minus - lam * np.eye(size)) @ variation + diff
        np.testing.assert_allclose(lhs, sources[:, axis], atol=3e-7)
        p_plus, _ = origin_read(plus_state, origin)
        p_minus, _ = origin_read(minus_state, origin)
        np.testing.assert_allclose((p_plus - p_minus) / eps, susceptibility[:, axis], atol=3e-7)

    # Fixed-norm scalar-to-circular exchange is a negative curvature direction.
    exchange_curvature = -AXIAL_GAIN**2 * beta**4 / threshold**2
    scalar_subspace = np.zeros((size, 2))
    scalar_subspace[native["outer"], 0] = 1
    scalar_subspace[native["base"], 1] = 1
    positive = scalar_subspace[:, 0].copy()
    positive -= scalar * (positive @ scalar)
    positive /= np.linalg.norm(positive)
    positive_curvature = 2 * positive @ (plus - lam * np.eye(size)) @ positive
    assert positive_curvature > 0
    growth = dynamic_spectrum(native, blocks, inversion, state, lam)
    stabilizing_threshold = AXIAL_GAIN**2 * (3 * k - 1) / (4 * k)
    alternative_growth = dynamic_spectrum(native, blocks, inversion, state, lam, 1.05 * stabilizing_threshold)
    assert alternative_growth[1] < 1e-10

    return {"frequency": lam, "resolvent": R, "resolvent_squared": R2, "norm_ratio": norm_ratio,
            "odd_to_even_polar_resolvent_ratio": k, "scalar_odd_resolvent": s,
            "per_cell_norm_threshold": threshold, "one_origin_polar_read_norm": np.linalg.norm(local_p),
            "one_origin_axial_read_norm": np.linalg.norm(local_c),
            "smallest_absolute_ring_mean": min(abs(np.array(ring_means))), "stationary_residual": residual,
            "susceptibility": susceptibility.tolist(), "susceptibility_eigenvalues": np.linalg.eigvalsh(susceptibility).tolist(),
            "response_per_total_norm_eigenvalues": (np.linalg.eigvalsh(susceptibility) / (2 * norm_ratio * threshold)).tolist(),
            "smallest_absolute_odd_hessian_eigenvalue": min(abs(np.linalg.eigvalsh(jacobian))),
            "scalar_to_vortex_exchange_curvature_per_cell": exchange_curvature,
            "scalar_tangent_curvature_per_cell": positive_curvature,
            "max_growth_even_and_odd": growth,
            "optional_axial_mismatch_cost_threshold": stabilizing_threshold,
            "optional_axial_mismatch_cost_max_growth_odd": alternative_growth[1]}


if __name__ == "__main__":
    results = {"phase": exact_phase_energy()}
    origin_tangent = exact_origin_tangent()
    native = load_geometry()
    faces, inversion = port_geometry(native)
    for label, weight in (("full", FULL), ("filtered", FILTERED)):
        dimer = flower_blocks(native, faces, inversion, weight, [0])
        periodic = flower_blocks(native, faces, inversion, weight, range(4))
        results[label] = {"bare_dimer": bare_response(native, dimer, inversion, False),
                          "bare_four_bond_cell": bare_response(native, periodic, inversion, True),
                          "axial_four_bond_cell": [axial_coexistence(native, periodic, inversion, ratio, origin_tangent)
                                                   for ratio in (1.01, 1.1, 1.5, 2.)]}
        endpoints = ("-7.442321", "-7.442320") if label == "full" else ("-7.363073", "-7.363072")
        results[label]["resolvent_ratio_certificate"] = certify_resolvent_ratio(native, periodic, *endpoints)
        print(label, "bare dimer", results[label]["bare_dimer"])
        print(label, "bare four-bond cell", results[label]["bare_four_bond_cell"])
        for row in results[label]["axial_four_bond_cell"]:
            print(label, "axial", {key: row[key] for key in (
                "norm_ratio", "per_cell_norm_threshold", "susceptibility_eigenvalues", "stationary_residual",
                "max_growth_even_and_odd", "optional_axial_mismatch_cost_threshold",
                "optional_axial_mismatch_cost_max_growth_odd")})
    Path(__file__).with_name("results.json").write_text(json.dumps(results, indent=2) + "\n")
