"""Audit the expanded GFD manifest and verify the spherical response calculation."""

import argparse
import json
import re
from collections import Counter
from graphlib import TopologicalSorter
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def audit_manifest(manifest_path, umbrella_path):
    manifest = json.loads(manifest_path.read_text())
    nodes = {node["id"]: node for node in manifest["nodes"]}
    assert len(nodes) == len(manifest["nodes"])
    edges = {identifier: set(node["depends_on"]) for identifier, node in nodes.items()}
    order = list(TopologicalSorter(edges).static_order())
    ancestors = {}
    for identifier in order:
        node = nodes[identifier]
        deps = edges[identifier]
        assert all(nodes[dep]["tier"] <= node["tier"] for dep in deps)
        assert node["status"] in manifest["status_hierarchy"]
        ancestors[identifier] = deps.union(*(ancestors[dep] for dep in deps))
        if node["status"] in {"T+L", "T", "D"}:
            assert all(nodes[ancestor]["status"] not in {"O", "E"} for ancestor in ancestors[identifier])

    modules = {node["lean_module"]: node for node in nodes.values() if node.get("lean")}
    umbrella = umbrella_path.read_text()
    direct_umbrella_imports = set(re.findall(r"^import (\w+)(?:\..*)?$", umbrella, re.M))
    assert direct_umbrella_imports - {"Mathlib"} == set(modules)
    assert all(
        modules[dep]["id"] in edges[node["id"]]
        for node in modules.values() for dep in node.get("lean_imports", [])
    )

    snapshot_path = Path(__file__).with_name("lean-imports.json")
    snapshot = json.loads(snapshot_path.read_text())
    assert {source["module"] for source in snapshot["sources"]} == set(modules)
    mismatches = {}
    actual_edges = 0
    for source in snapshot["sources"]:
        name = source["module"]
        imported = {mod.split(".")[0] for _, mod in source["imports"]}
        actual = (imported & modules.keys()) - {name}
        declared = set(modules[name]["lean_imports"])
        actual_edges += len(actual)
        if actual != declared:
            mismatches[name] = {
                "direct_imports": sorted(actual),
                "manifest": sorted(declared),
            }
    return {
        "nodes": len(nodes),
        "edges": sum(map(len, edges.values())),
        "tiers": dict(sorted(Counter(node["tier"] for node in nodes.values()).items())),
        "umbrella_modules": len(modules),
        "lean_declarations_in_umbrella": len(re.findall(r"^theorem ", umbrella, re.M)),
        "declared_lean_import_edges": sum(len(node["lean_imports"]) for node in modules.values()),
        "source_lean_import_edges": actual_edges,
        "lean_import_mismatches": mismatches,
        "source_commit": snapshot["commit"],
    }


def assert_equal(actual, expected):
    assert sp.simplify(actual - expected) == 0, (actual, expected)


def verify_bridge_algebra():
    x, r, radius, a0, G, w = sp.symbols("x r R a_0 G w", positive=True)
    b = sp.symbols("b", real=True)
    s = 1 - b
    W = -b - sp.log(s)
    clock = -x**2 * s - 1/s + s - 2*sp.log(s)
    assert_equal(clock, -x**2 * s - 1/s + 2*W + 2 - s)
    assert_equal(clock - (2*W - 2*x*b), -(x*s - b)**2/s)

    mu = x/(1 + x)
    flux = x * mu
    A = sp.diff(flux, x)
    chi_r = sp.diff(mu, x)
    chi_t = mu/x
    assert_equal(mu, 1 - chi_t)
    assert_equal(A, 1 - chi_r)
    assert_equal(chi_r * chi_t**2, (1 + x)**-4)
    assert_equal(A/mu - 1, chi_t)
    assert_equal(radius**2 * a0 * x/G - radius**2 * a0 * flux/G, radius**2 * a0 * mu/G)

    # Radius derivatives along the static spherical vacuum flux r_s^2*x*mu = const.
    dx_dR = sp.factor(-2 * flux/(radius * A))
    dipole_boundary_flux = -A * dx_dR/x
    assert_equal(dipole_boundary_flux, 2 * mu/radius)
    second_derivative_term = sp.diff(radius**2*A*dx_dR, radius)
    second_derivative_term += sp.diff(radius**2*A*dx_dR, x) * dx_dR
    assert_equal(second_derivative_term, 2*mu*x)
    k = sp.symbols("k", positive=True)
    assert_equal(sp.diff(radius * sp.diff(radius**-k, radius), radius), k**2 * radius**(-k - 1))

    t = sp.symbols("t")
    bimetric_polynomial = sp.Poly((1 + w*t) * (1 + t)**3, t)
    potential = 1 + 16*bimetric_polynomial.nth(2) + bimetric_polynomial.nth(4)
    assert_equal(potential, 49 * (1 + w))
    assert_equal(((potential - 98)/49).subs(w, 1 + r), r)
    assert_equal(r * (1 + r) * (r/(1 + r)), r**2)

    coordinate = sp.symbols("u")
    share = sp.Function("mu")(coordinate)
    field = sp.Function("Phi")(coordinate)
    assert_equal(sp.diff((1 - share)*field, coordinate),
                 (1 - share)*sp.diff(field, coordinate) - field*sp.diff(share, coordinate))


def solve_exterior_modes():
    # Normalize the background so x*mu(x)=1/R^2, with R the dimensionless radius.
    radii = np.array([0.001, 0.1, 1.0, 10.0, 1000.0])

    def background(log_radius):
        flux = np.exp(-2*log_radius)
        x = (flux + np.sqrt(flux**2 + 4*flux))/2
        mu = x/(1 + x)
        A = x * (x + 2)/(1 + x)**2
        return x, mu, A

    results = {}
    for degree in (1, 2, 3):
        angular = degree * (degree + 1)

        def slope_rhs(log_radius, slope):
            x, mu, A = background(log_radius)
            derivative_A = 2/(1 + x)**3
            derivative_x = -2*x*mu/A
            log_slope_A = derivative_A * derivative_x/A
            return slope**2 - (1 + log_slope_A)*slope - angular*mu/A

        deep_slope = np.sqrt(angular/2)
        solution = solve_ivp(
            slope_rhs, (np.log(1e6), np.log(radii[0])), [deep_slope],
            t_eval=np.log(radii[::-1]), rtol=2e-10, atol=1e-11,
        )
        assert solution.success, solution.message
        _, mu, A = background(np.log(radii))
        normalized_dtn = (A/mu) * solution.y[0, ::-1]
        if degree == 1:
            np.testing.assert_allclose(normalized_dtn, 2, rtol=3e-8)
        np.testing.assert_allclose(normalized_dtn[0], degree + 1, rtol=1e-5)
        np.testing.assert_allclose(normalized_dtn[-1], 2*deep_slope, rtol=1e-3)
        results[degree] = normalized_dtn.tolist()
    return {"radii_in_transition_units": radii.tolist(), "R_times_DtN_over_mu": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("umbrella", type=Path)
    args = parser.parse_args()
    verify_bridge_algebra()
    output = {"manifest": audit_manifest(args.manifest, args.umbrella), "exterior_modes": solve_exterior_modes()}
    print(json.dumps(output, indent=2))
