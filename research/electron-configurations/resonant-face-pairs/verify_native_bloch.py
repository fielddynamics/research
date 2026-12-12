#!/usr/bin/env python3
"""Check native Bloch flat modes, small-wave-vector shifts, and d/f mixing."""

import numpy as np
from scipy.linalg import block_diag, eigh, null_space
import sympy as sp

from verify_face_pairs import TETRAHEDRON
from verify_native_core import verify_core_geometry
from verify_torsion_resonance import flower_face_blocks, stage_ix_model


CONTACT = 2/9
NORMALS = np.array(TETRAHEDRON)
DIRECTIONS = {
    "cube axis": np.array([1., 0., 0.]),
    "face diagonal": np.array([1., 1., 0.])/np.sqrt(2),
    "body diagonal": np.array([1., 1., 1.])/np.sqrt(3),
    "generic": np.array([1., 2., 3.])/np.sqrt(14),
}


def column_read(weights, modes):
    return np.einsum("i,ijp->jp", weights, modes.reshape(4, 4, 5))


def exact_column_checks():
    sample = verify_core_geometry()

    def read(weights):
        return sp.Matrix(4, 16, lambda j, row: weights[row//4] if row % 4 == j else 0)*sample

    for weights, rank in [
        ((1, 1, 1, 1), 0), ((1, 1, 1, sp.I), 2), ((1, 1, -1, -1), 3),
        ((1, 1, -1, sp.I), 3), ((1, -1, sp.I, -sp.I), 3),
    ]:
        for ordering in sp.utilities.iterables.multiset_permutations(weights):
            assert read(ordering).rank() == rank

    direction = sp.Matrix(sp.symbols("nx ny nz", real=True))
    weights = sp.Matrix(TETRAHEDRON)*direction
    column = read(weights)
    for selection in (slice(0, 2), slice(2, 5)):
        modes = sample[:, selection]
        projected = column[:, selection]
        average = sp.trace((modes.T*modes).inv()*projected.T*projected)/modes.cols
        assert sp.expand(average - 4*direction.dot(direction)/3) == 0
    axes = sp.Matrix(TETRAHEDRON)/2
    gram3 = axes.T*column*(sample.T*sample).inv()*column.T*axes
    norm_sq = direction.dot(direction)
    quartic = sum(component**4 for component in direction)
    expected = 2*norm_sq*sp.eye(3) + 4*sp.diag(*(c*c for c in direction))
    expected -= sp.Rational(10, 3)*direction*direction.T
    assert (gram3-expected).applyfunc(sp.expand).is_zero_matrix
    assert sp.expand(sp.trace(gram3**2) - sp.Rational(232, 9)*norm_sq**2
                     + sp.Rational(32, 3)*quartic) == 0
    d, f = sample[:, :2], sample[:, 2:]
    mixed = column[:, :2].T*column[:, 2:]
    cross_norm = sp.trace((d.T*d).inv()*mixed*(f.T*f).inv()*mixed.T)
    assert sp.expand(cross_norm - 8*(norm_sq**2-quartic)) == 0


def intercell(block):
    blank = np.zeros_like(block)
    return np.block([[blank, block], [block.conj().T, blank]])


def bloch(cell, faces, k):
    return block_diag(cell, cell) + intercell(np.einsum("i,ijk->jk", np.exp(1j*NORMALS@k), faces))


def branch_chain():
    # Gauge away the two within-cell pair reversal signs while keeping the
    # intercell endpoints A1 and B2 unchanged.
    return np.array([[0, -1, 0, CONTACT], [-1, 0, 0, 0],
                     [0, 0, 0, -1], [CONTACT, 0, -1, 0]])


def flat_vectors(modes, tau, branch, phases):
    # Subtracting the common phase does not change the column read on D.
    flat = null_space(column_read(phases-phases[0], modes), rcond=1e-12)
    b2 = modes@flat
    a1 = (phases[:, None, None]*b2.reshape(4, 4, -1)).reshape(16, -1)
    transpose = lambda a: modes@tau@modes.T@a
    origin = np.zeros((4, flat.shape[1]), dtype=complex)
    return np.vstack([branch[0]*a1, branch[1]*transpose(a1), origin,
                      branch[2]*transpose(b2), branch[3]*b2, origin])


def check_flat_bands(cell, dark, modes, tau, faces):
    branches, vectors = eigh(branch_chain())
    embed = block_diag(dark, dark)
    filtered_faces = flower_face_blocks(filtered=True)
    rng = np.random.default_rng(3130)
    cases = [(np.zeros(3), 5)]
    cases.extend((0.37*n, 3 if label == "body diagonal" else 2) for label, n in DIRECTIONS.items())
    cases.extend((k, 2) for k in rng.uniform(-np.pi, np.pi, size=(24, 3)))
    for k, expected in cases:
        phases = np.exp(1j*NORMALS@k)
        if np.all(k == 0):
            # Floating-point projection of exact zero needs a scale-independent tolerance.
            assert np.linalg.norm(column_read(phases, modes)) < 1e-14
            continue
        full = bloch(cell, faces, k)
        filtered = bloch(cell, filtered_faces, k)
        np.testing.assert_allclose(filtered@embed, bloch(cell, filtered_faces, np.zeros(3))@embed,
                                   atol=3e-14)
        for shift, vector in zip(branches, vectors.T):
            flat = flat_vectors(modes, tau, vector, phases)
            assert flat.shape == (72, expected)
            np.testing.assert_allclose(flat.conj().T@flat, np.eye(expected), atol=3e-14)
            np.testing.assert_allclose(full@flat, (1+shift)*flat, atol=3e-14)


def check_quadratic_dispersion(cell, dark, modes, tau, faces):
    embed = block_diag(dark, dark)
    base = bloch(cell, faces, np.zeros(3))
    integers = np.rint(9*base.real).astype(int)
    np.testing.assert_allclose(9*base, integers, atol=1e-14)
    exact_polynomial = sp.Matrix(integers).charpoly()
    z = exact_polynomial.gen
    dark_polynomial = sp.Poly((z-9)**4 - 166*(z-9)**2 + 6561, z)
    bright_polynomial, residual = exact_polynomial.div(dark_polynomial**5)
    assert residual.is_zero and sp.gcd(bright_polynomial, dark_polynomial).degree() == 0
    energies, eigvecs = eigh(base)
    branches, branch_vectors = eigh(branch_chain())
    projection = embed@embed.T
    bright_indices = np.sum(abs(embed.T@eigvecs)**2, axis=0) < 0.5
    assert bright_indices.sum() == 52

    # Unit vector in the row-balanced complement, via the column-sum adjoint C*.
    y = NORMALS[:, 0]/2
    carrier = np.array([y[j]+y[i]/3 if i != j else 0
                        for i in range(4) for j in range(4)])*np.sqrt(3/8)
    np.testing.assert_allclose(modes.T@carrier, 0, atol=2e-14)
    np.testing.assert_allclose(np.linalg.norm(carrier), 1, atol=2e-14)
    rng = np.random.default_rng(31)
    rays = list(DIRECTIONS.values())
    for vector in rng.normal(size=(12, 3)):
        rays.append(vector/np.linalg.norm(vector))

    print("zone-centre pole  quadratic coefficient in front of column-read Gram")
    for shift, branch in zip(branches, branch_vectors.T):
        lam = 1 + shift
        complement = np.abs(energies - lam) > 1e-8
        assert np.count_nonzero(~complement) == 5
        cluster = embed@np.vstack([amplitude*(tau if position in (1, 2) else np.eye(5))
                                   for position, amplitude in enumerate(branch)])
        np.testing.assert_allclose(base@cluster, lam*cluster, atol=4e-14)
        response = np.zeros(72)
        response[:16] = branch[3]*carrier
        response[52:68] = -branch[0]*carrier
        projected = eigvecs[:, bright_indices].conj().T@response
        np.testing.assert_allclose(projection@response, 0, atol=2e-14)
        susceptibility = np.sum(abs(projected)**2/(lam-energies[bright_indices]))
        coefficient = 3/8*(-CONTACT*branch[0]*branch[3] + CONTACT**2*susceptibility)
        print(f"{lam:+.9f}          {coefficient:+.9f}")
        for n in rays:
            q = NORMALS@n
            derivative = intercell(np.einsum("i,ijk->jk", 1j*q, faces))
            second_coefficient = intercell(np.einsum("i,ijk->jk", -q*q/2, faces))
            response = eigvecs[:, complement].conj().T@derivative@cluster
            linear = cluster.T@derivative@cluster
            quadratic = (cluster.T@second_coefficient@cluster
                         + response.conj().T@(response/(lam-energies[complement])[:, None]))
            column = column_read(q, modes)
            np.testing.assert_allclose(linear, 0, atol=4e-14)
            np.testing.assert_allclose(quadratic, coefficient*column.T@column, atol=5e-14)

        # Direct finite-momentum eigensolves check the perturbation expansion.
        for label, n in DIRECTIONS.items():
            q = NORMALS@n
            column = column_read(q, modes)
            predicted = eigh(coefficient*column.T@column, eigvals_only=True)
            step = 1e-3
            measured = eigh(bloch(cell, faces, step*n), eigvals_only=True)
            nearest = np.argsort(abs(measured-lam))[:5]
            scaled_shift = np.sort((measured[nearest]-lam)/step**2)
            np.testing.assert_allclose(scaled_shift, predicted, atol=2e-6, rtol=2e-5)
            if shift == branches[0]:
                print(f"  {label:14} shifts per |k|^2: {predicted.round(8)}")


def cluster_coefficients(energies, eigvecs, cluster, lam, faces, n, radius, nodes):
    """Taylor coefficients from contour resolvents, with no dispersion fit."""
    basis = eigvecs.conj().T@cluster
    q = NORMALS@n
    operators = []
    for order, factorial in enumerate((1, 2, 6, 24), start=1):
        derivative = intercell(np.einsum("i,ijk->jk", (1j*q)**order/factorial, faces))
        operators.append(eigvecs.conj().T@derivative@eigvecs)
    metric2, energy2, energy4 = (np.zeros((5, 5), dtype=complex) for _ in range(3))
    for offset in radius*np.exp(2j*np.pi*np.arange(nodes)/nodes):
        inv = 1/(lam+offset-energies)
        resolvent = [inv[:, None]*basis]
        for order in range(1, 5):
            coefficient = sum(operators[j-1]@resolvent[order-j] for j in range(1, order+1))
            resolvent.append(inv[:, None]*coefficient)
        metric2 += offset*(basis.conj().T@resolvent[2])/nodes
        energy2 += offset**2*(basis.conj().T@resolvent[2])/nodes
        energy4 += offset**2*(basis.conj().T@resolvent[4])/nodes
    fourth = energy4 - (metric2@energy2 + energy2@metric2)/2
    return energy2, fourth


def centroid_gap(matrix):
    return float((np.trace(matrix[2:, 2:])/3 - np.trace(matrix[:2, :2])/2).real)


def check_fourth_order_centroids(cell, dark, tau, faces):
    embed = block_diag(dark, dark)
    energies, eigvecs = eigh(bloch(cell, faces, np.zeros(3)))
    branches, vectors = eigh(branch_chain())
    print("zone-centre pole  quartic mean f - mean d along cube axis")
    for shift, vector in zip(branches, vectors.T):
        lam = 1 + shift
        gap = np.min(abs(energies[abs(energies-lam) > 1e-8] - lam))
        cluster = embed@np.vstack([amp*(tau if i in (1, 2) else np.eye(5))
                                  for i, amp in enumerate(vector)])
        axial_coefficient = None
        for label, n in DIRECTIONS.items():
            second, fourth = cluster_coefficients(energies, eigvecs, cluster, lam,
                                                   faces, n, 0.42*gap, 48)
            np.testing.assert_allclose(centroid_gap(second), 0, atol=3e-13)
            measured = centroid_gap(fourth)
            if label == "cube axis":
                axial_coefficient = measured
                print(f"{lam:+.9f}          {measured:+.9f}")
                for fraction, nodes in ((0.3, 56), (0.55, 60)):
                    _, independent = cluster_coefficients(energies, eigvecs, cluster, lam,
                                                             faces, n, fraction*gap, nodes)
                    np.testing.assert_allclose(centroid_gap(independent), measured, atol=3e-12)
            cubic_factor = (3*np.sum(n**4)-1)/2
            np.testing.assert_allclose(measured, cubic_factor*axial_coefficient, atol=3e-12)

            # Independently recover the same centroid from finite-momentum
            # eigenspaces, using the canonical cluster isometry.
            step = 0.02
            values, vectors_k = eigh(bloch(cell, faces, step*n))
            nearest = np.argsort(abs(values-lam))[:5]
            overlap = cluster.conj().T@vectors_k[:, nearest]
            singular, rotation = eigh(overlap@overlap.conj().T)
            whitening = (rotation/np.sqrt(singular))@rotation.conj().T
            rotated = whitening@overlap
            energy = (rotated*(values[nearest]-lam))@rotated.conj().T
            np.testing.assert_allclose(centroid_gap(energy)/step**4, measured,
                                       rtol=4e-3, atol=2e-6)


if __name__ == "__main__":
    exact_column_checks()
    cell, dark, modes, tau = stage_ix_model()
    faces = flower_face_blocks()
    check_flat_bands(cell, dark, modes, tau, faces)
    check_quadratic_dispersion(cell, dark, modes, tau, faces)
    check_fourth_order_centroids(cell, dark, tau, faces)
    print("Flat modes, quadratic shifts, and quartic centroid checks passed.")
