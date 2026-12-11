"""Unmodified Stage IX half-space with and without bond compensation."""

import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh, solve
from scipy.optimize import minimize_scalar
from scipy.sparse import bmat, csr_matrix
from scipy.sparse.linalg import eigsh
import sympy as sp


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "flower-pair"))
from solve_flower_pair import FILTERED, FULL, load_geometry, port_geometry


def folded_bonds(faces, weight):
    return [face @ weight @ face.T for face in faces[:4]]


def energy_certificate(native, faces, weight, edges):
    # Full W is -2/9 on the outer-difference sector and positive on its
    # orthogonal complement, so abs(W) has the same rational denominators.
    difference = np.zeros((4, 4))
    difference[:3, :3] = np.eye(3) - np.ones((3, 3)) / 3
    abs_weight = weight + (4 / 9 * difference if np.array_equal(weight, FULL) else 0)
    assert eigh(abs_weight, eigvals_only=True).min() > -1e-15
    H = native["H"]
    bare = H - sum(folded_bonds(faces, weight))
    bound = H - sum(folded_bonds(faces, abs_weight))
    matrices = [sp.Matrix(np.rint(54 * a).astype(int)) / 54 for a in (bare, bound)]
    for exact, numerical in zip(matrices, (bare, bound)):
        np.testing.assert_allclose(np.array(exact, float), numerical, atol=1e-15)
    scalar = sp.zeros(H.shape[0], 5)
    for (face, _), site in native["idx"].items():
        scalar[site, 2 * (face // 4)] = 1
    for face, site in enumerate(native["base"]):
        scalar[site, 2 * (face // 4) + 1] = 1
    scalar[native["O"][0], 4] = 1
    assert (matrices[0] - matrices[1]) * scalar == sp.zeros(H.shape[0], 5)
    reduction = (scalar.T * scalar).inv() * scalar.T * matrices[0] * scalar
    assert matrices[0] * scalar == scalar * reduction
    bracket = [sp.Rational(edge) for edge in edges]
    assert np.sign(float((reduction - bracket[0] * sp.eye(5)).det())) != np.sign(float((reduction - bracket[1] * sp.eye(5)).det()))
    _, first = (matrices[1] - bracket[0] * sp.eye(H.shape[0])).LDLdecomposition(hermitian=False)
    _, second = (matrices[1] - bracket[1] * sp.eye(H.shape[0])).LDLdecomposition(hermitian=False)
    assert all(bool(p > 0) for p in first.diagonal())
    assert sum(bool(p < 0) for p in second.diagonal()) == 1
    values, vectors = eigh(bound)
    u = vectors[:, 0]
    values0 = eigh(bare, eigvals_only=True)
    np.testing.assert_allclose(values0[0], values[0], atol=2e-14)
    assert all(np.vdot(u, bond @ u).real > 0 for bond in folded_bonds(faces, weight))
    return values[0], values[1] - values[0]


def layer_matrices(H, bonds, q):
    in_plane = -sum(phase * port for phase, port in zip(np.exp(1j * np.r_[0, q]), bonds))
    layer = np.block([[H, in_plane], [in_plane.conj().T, H]])
    zero = np.zeros_like(H)
    normal = np.block([[zero, -bonds[3]], [zero, zero]])
    bottom = np.block([[zero, zero], [zero, bonds[3]]])
    top = np.block([[bonds[3], zero], [zero, zero]])
    return layer, normal, bottom, top


def bulk_edge(layer, normal):
    def minimum(k):
        hopping = np.exp(1j * k) * normal
        return eigh(layer + hopping + hopping.conj().T, eigvals_only=True, subset_by_index=(0, 0))[0]

    ks = np.linspace(-np.pi, np.pi, 65)
    values = np.array([minimum(k) for k in ks])
    j = np.argmin(values)
    result = minimize_scalar(minimum, bounds=(ks[max(j-1, 0)], ks[min(j+1, len(ks)-1)]), method="bounded",
                             options={"xatol": 1e-12})
    return float(result.fun)


def finite_slab(layer, normal, bottom, top, depth, compensated):
    layer, normal = [np.real_if_close(x) for x in (layer, normal)]
    blocks = [[None for _ in range(depth)] for _ in range(depth)]
    for i in range(depth):
        diagonal = layer.copy()
        if compensated and i == 0:
            diagonal -= bottom
        if compensated and i == depth-1:
            diagonal -= top
        blocks[i][i] = csr_matrix(diagonal)
        if i < depth-1:
            blocks[i][i+1] = csr_matrix(normal)
            blocks[i+1][i] = csr_matrix(normal.conj().T)
    return bmat(blocks, format="csc")


def half_space_green(layer, normal, correction, energy):
    """Nearest-layer decimation for (H-E)^-1 below the projected edge."""
    interior = layer - energy * np.eye(len(layer))
    surface = interior - correction
    upper, lower = normal.copy(), normal.conj().T.copy()
    for _ in range(80):
        left, right = np.hsplit(solve(interior, np.hstack([lower, upper]), assume_a="her"), 2)
        forward, backward = upper @ left, lower @ right
        surface -= forward
        interior -= forward + backward
        upper, lower = -upper @ right, -lower @ left
        if np.linalg.norm(upper) < 2e-14:
            return solve(surface, np.eye(len(layer)), assume_a="her")
    raise RuntimeError("Surface decimation did not converge")


def run(native, faces, name, weight, edges):
    H, site = native["H"], native["d"]
    origin = np.array(native["O"]) + site  # exposed B at layer zero
    bonds = folded_bonds(faces, weight)
    E0, gap = energy_certificate(native, faces, weight, edges)
    zero_layer, normal, bottom, top = layer_matrices(H, bonds, np.zeros(2))
    slab_data = []
    for q in [np.zeros(2), np.array([0.05, 0]), np.array([0.15, 0.15])]:
        layer, normal, bottom, top = layer_matrices(H, bonds, q)
        edge = bulk_edge(layer, normal)
        for compensated in (False, True):
            for depth in (16, 32, 64, 128):
                slab = finite_slab(layer, normal, bottom, top, depth, compensated)
                # The certified bottom E0 is a safe lower shift for both terminations.
                values, vectors = eigsh(slab, k=4, sigma=E0-1e-6, which="LM", tol=1e-10)
                idx = values.argmin()
                wave = vectors[:, idx]
                weights = np.sum(abs(wave.reshape(depth, -1))**2, axis=1)
                assert values[idx] >= E0 - 1e-9
                slab_data.append({"q": q.tolist(), "depth": depth, "compensated": compensated,
                                  "energy": float(values[idx]), "bulk_projected_edge": edge,
                                  "energy_minus_projected_edge": float(values[idx]-edge),
                                  "edge_two_layer_weight": float(weights[:2].sum()+weights[-2:].sum()),
                                  "layer_ipr": float(np.sum(weights**2)),
                                  "exposed_scalar_weight": float(abs(wave[origin[0]])**2),
                                  "exposed_polar_weight": float(np.linalg.norm(wave[origin[1:]])**2)})

    green_data = []
    tangent = np.array([1., -1., 0.]) / np.sqrt(2)
    for q_size in (0.16, 0.08, 0.04, 0.02, 0.01, 0.005, 0.0025):
        q = np.array([q_size, 0.])
        layer, normal, bottom, _ = layer_matrices(H, bonds, q)
        for compensated in (False, True):
            correction = bottom if compensated else np.zeros_like(bottom)
            G = half_space_green(layer, normal, correction, E0)
            ground_scalar = G[origin[0], origin[0]].real
            polar_block = G[np.ix_(origin[1:], origin[1:])]
            # A single passive drain on the exposed scalar coordinate.
            gamma = 0.1
            passive_g = ground_scalar / (1 - 1j * gamma * ground_scalar)
            green_data.append({"q": q_size, "compensated": compensated,
                               "scalar_green": ground_scalar, "polar_green_trace": float(np.trace(polar_block).real),
                               "scalar_to_polar_norm": float(np.linalg.norm(G[origin[1:], origin[0]])),
                               "example_inplane_read": float(abs(tangent @ G[origin[1:], origin[0]])),
                               "passive_drain_scalar_green_magnitude": float(abs(passive_g))})
    # Check decimation against one finite slab where its opposite face is far away.
    layer, normal, bottom, top = layer_matrices(H, bonds, np.array([0.25, 0.1]))
    test_energy = E0 - 0.03
    half = half_space_green(layer, normal, bottom, test_energy)
    slab = finite_slab(layer, normal, bottom, top, 64, True)
    from scipy.sparse import eye
    from scipy.sparse.linalg import spsolve
    source = np.zeros(slab.shape[0]); source[origin[0]] = 1
    response = spsolve(slab-test_energy*eye(slab.shape[0],format="csc"), source)
    np.testing.assert_allclose(response[:len(layer)], half[:, origin[0]], atol=2e-10)

    print(name, "E0", E0, "positive-form on-site gap", gap, flush=True)
    for q in ([0., 0.], [0.05, 0.], [0.15, 0.15]):
        print(name, [r for r in slab_data if r["q"] == q and r["depth"] in (32, 128)], flush=True)
    print(name, "small q Green", green_data[-4:], flush=True)
    return {"bulk_bottom": E0, "positive_form_onsite_gap": gap, "slabs": slab_data, "surface_green": green_data}


if __name__ == "__main__":
    native = load_geometry(); faces, _ = port_geometry(native)
    models = {"full": (FULL, ["-7.442321", "-7.442320"]),
              "filtered": (FILTERED, ["-7.363073", "-7.363072"])}
    results = {name: run(native, faces, name, *model) for name, model in models.items()}
    Path(__file__).with_name("native_results.json").write_text(json.dumps(results, indent=2) + "\n")
