"""Reproduce the isolated Stage IX origin calculation and disk identities."""

from pathlib import Path

import numpy as np
import sympy as sp


def upstream_geometry():
    path = Path(__file__).resolve().parents[2] / "verify_coupled_origins.py"
    namespace = {"__file__": str(path)}
    prefix, _ = path.read_text().split("ck('33 original geometric positions;", maxsplit=1)
    exec(compile(prefix, str(path), "exec"), namespace)
    return namespace


def origin_blocks(native):
    H = sp.Matrix(native["H"])
    origin = native["O"]
    scalar = sp.zeros(H.rows, 3)
    for site in native["outer"]:
        scalar[site, 0] = 1
    for site in native["base"]:
        scalar[site, 1] = 1
    scalar[origin[0], 2] = 1

    polar = []
    for axis in range(3):
        basis = sp.zeros(H.rows, 4)
        for (i, j), site in native["idx"].items():
            basis[site, 0] = native["S"][i, axis]
            basis[site, 1] = native["S"][j, axis]
        for i, site in enumerate(native["base"]):
            basis[site, 2] = native["S"][i, axis]
        basis[origin[axis + 1], 3] = 1
        polar.append(basis)

    bases = [scalar, *polar]
    matrices = []
    for index, basis in enumerate(bases):
        reduced = (basis.T * basis).inv() * basis.T * H * basis
        assert H * basis == basis * reduced
        for prior in bases[:index]:
            assert prior.T * basis == sp.zeros(prior.cols, basis.cols)
        matrices.append(reduced)
    assert all(matrix == matrices[1] for matrix in matrices[2:])
    return matrices[0], matrices[1]


def exact_analysis(scalar, polar):
    lam, drive = sp.symbols("lambda R", real=True)
    blocks = [lam * sp.eye(matrix.rows) - matrix for matrix in (scalar, polar)]
    (ds, dp), (ns, np_) = ([block.det().expand() for block in chosen]
                           for chosen in (blocks, [block[:-1, :-1] for block in blocks]))
    joint = sp.diag(*blocks)
    joint[2, 6] = joint[6, 2] = drive
    characteristic = ds * dp - drive**2 * ns * np_
    assert sp.simplify(joint.det(method="domain-ge") - characteristic) == 0
    assert sp.gcd(ds, dp) == 1
    assert sp.gcd(dp, ns * np_) == 1
    assert sp.gcd(ds, ns) == 1

    print("Scalar origin resolvent:", ns / ds)
    print("Polar origin resolvent:", np_ / dp)
    print("Exact scalar/polar polynomials have disjoint roots.")
    print("For R > 0, the longitudinal block shares no eigenvalue with either transverse block.")
    for root in sp.nroots(dp):
        residue = (np_ / sp.diff(dp, lam)).subs(lam, root)
        response = (-2 * (ns / ds).subs(lam, root) * residue).evalf(10)
        print(f"Longitudinal response at lambda={float(root):.9f}: P/R -> {float(response):.9f}")
    return lam, drive, characteristic, dp


def polar_read(state, origin):
    a, *b = state[origin]
    b = np.array(b)
    return 2 * np.real(a.conjugate() * b), (-1j * np.cross(b.conjugate(), b)).real


def check_full_eigenspaces(native, algebra):
    lam, drive, characteristic, dp = algebra
    H = native["H"]
    origin = native["O"]
    generator = np.random.default_rng(2026)
    largest_product = 0.
    for direction in [np.eye(3)[0], np.array([1, 2, -3]) / np.sqrt(14)]:
        for radius in [0., 0.03, 0.2, 0.7]:
            matrix = H.astype(float)
            matrix[origin[0], origin[1:]] -= radius * direction
            matrix[origin[1:], origin[0]] -= radius * direction
            values, vectors = np.linalg.eigh(matrix)
            for polynomial in (characteristic.subs(drive, radius), dp):
                roots = np.roots(np.asarray(sp.Poly(polynomial, lam).all_coeffs(), float))
                assert np.max(abs(roots.imag)) < 1e-8
                assert all(np.min(abs(values - root.real)) < 1e-9 for root in roots)
            boundaries = np.r_[0, np.where(np.diff(values) > 1e-9)[0] + 1, len(values)]
            for start, end in zip(boundaries[:-1], boundaries[1:]):
                size = end - start
                coefficient = generator.normal(size=size) + 1j * generator.normal(size=size)
                state = vectors[:, start:end] @ (coefficient / np.linalg.norm(coefficient))
                p, c = polar_read(state, origin)
                largest_product = max(np.linalg.norm(p) * np.linalg.norm(c), largest_product)
    assert largest_product < 1e-10
    print(f"Full H36 stationary eigenspaces: max |P||C| = {largest_product:.3g}")


def check_disk_identities():
    r, G, M, a0, v_flat = sp.symbols("r G M a_0 v_flat", positive=True)
    speed = sp.Function("v")(r)
    circulation = 2 * sp.pi * r * speed
    vorticity = sp.diff(r * speed, r) / r
    assert sp.simplify(sp.diff(circulation, r) - 2 * sp.pi * r * vorticity) == 0
    assert vorticity.subs(speed, v_flat).doit() == v_flat / r
    assert sp.simplify(vorticity.subs(speed, v_flat / r).doit()) == 0
    g, g_source = speed**2 / r, G * M / r**2
    decoded_strength = sp.cancel(g * (g - g_source) / g_source)
    assert sp.simplify(decoded_strength - (speed**4 / (G * M) - speed**2 / r)) == 0
    assert sp.limit(decoded_strength.subs(speed, v_flat), r, sp.oo) == v_flat**4 / (G * M)
    g_quiet = (g_source + sp.sqrt(g_source**2 + 4 * a0 * g_source)) / 2
    assert sp.simplify(g_quiet**2 / (g_quiet + a0) - g_source) == 0
    assert sp.limit(r * g_quiet, r, sp.oo) == sp.sqrt(G * M * a0)
    print("Disk circulation, vorticity and mass-decoder identities checked symbolically.")


if __name__ == "__main__":
    geometry = upstream_geometry()
    check_full_eigenspaces(geometry, exact_analysis(*origin_blocks(geometry)))
    check_disk_identities()
