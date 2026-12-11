"""Attach a finite passive Flower cap to the critical circulating half-space."""

import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh, solve
from scipy.optimize import brentq
from scipy.sparse import eye
from scipy.sparse.linalg import eigsh, splu


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "surface-spectrum"))
from critical_surface import (check_surface_green_in_slab, critical_local_hessian,
                              first_positive_threshold, normal_chain_coefficients)
from native_surface import (finite_slab, folded_bonds, half_space_green, layer_matrices,
                            FILTERED, load_geometry, port_geometry)


def active_cross_green(port, spectrum, lhs, rhs, q, energy):
    inverse = 1 / (spectrum - energy)
    phases = np.exp(1j*np.r_[0, q])
    left = -phases * (port[:3] @ (inverse * lhs))
    right = -phases * (port[:3] @ (inverse * rhs))
    gram = (port * (-energy * inverse)) @ port.conj().T
    plane = gram[:3, :3] * (1 + np.outer(phases, phases.conj())) - energy*np.eye(3)
    plane_left, plane_right = solve(plane, np.column_stack([left, right]), assume_a="pos").T
    normal_left = np.vdot(gram[:3, 3], plane_left)
    normal_right = np.vdot(gram[:3, 3], plane_right)
    a, b = normal_chain_coefficients(port, spectrum, q, energy)
    assert a > 2*abs(b)
    response = 2/(a + np.sqrt((a-2*abs(b))*(a+2*abs(b))))
    return np.vdot(lhs, inverse*rhs) + energy*(np.vdot(left, plane_right)
                                              + response*normal_left.conjugate()*normal_right)


def cold_cap(native, faces, q, depth):
    size = native["d"]
    bonds = folded_bonds(faces, FILTERED)
    plus = native["H"] - sum(bonds)
    e0 = eigh(plus, eigvals_only=True, subset_by_index=(0, 0))[0]
    layer, normal, bottom, top = layer_matrices(native["H"], bonds, q)
    slab = finite_slab(layer, normal, bottom, top, depth, True)
    matrix = 2*(slab-e0*eye(slab.shape[0], format="csc"))
    source = np.zeros(matrix.shape[0], complex)
    source[size:2*size] = np.sqrt(2/54)*faces[3]@np.array([1,1,1,6])
    eig = eigsh(matrix, k=1, sigma=0., which="LM", return_eigenvectors=False)[0]
    assert eig > 0

    def green(energy):
        resolvent = splu(matrix - energy*eye(matrix.shape[0], format="csc"))
        solution = resolvent.solve(source)
        return np.vdot(source, solution).real, np.vdot(solution, solution).real

    half = half_space_green(layer, normal, bottom, e0)
    surface_source = source[:2*size]
    half_green = (np.vdot(surface_source, half@surface_source)/2).real
    return eig, green, half_green


def contact_pole(port, spectrum, p, w, q, active_edge, cold_edge, cold_green):
    edge = min(active_edge, cold_edge)
    active = lambda t: active_cross_green(port, spectrum, p, p, q, t).real
    run = lambda t: 1 + active(t) + cold_green(t)[0]
    left, right = 1e-8*edge, 0.999*edge
    if run(right) <= 0:
        return None
    assert run(left) < 0
    root = brentq(run, left, right, xtol=1e-17)
    step = root*1e-4
    active_derivative = (active(root+step)-active(root-step))/(2*step)
    total_derivative = active_derivative + cold_green(root)[1]
    polar = active_cross_green(port, spectrum, w, p, q, root)
    near_zero = 1e-6*edge
    projection_weight = -near_zero*active(near_zero)
    return {"stiffness": root, "active_flat_contact_weight": projection_weight,
            "exposed_polar_weight": abs(polar)**2/total_derivative,
            "fraction_of_norm_in_cap": cold_green(root)[1]/total_derivative,
            "stiffness_over_inplane_q_squared": root/(q@q),
            "stiffness_over_inplane_q_cubed": root/(q@q)**1.5}


def two_contact_poles(port, spectrum, contacts, w, q, active_edge, cold_edge, cold_green):
    """Both contacts present, with one copy of the same cap per contact."""
    edge = min(active_edge, cold_edge)

    def active(energy):
        diagonal = [active_cross_green(port,spectrum,p,p,q,energy).real for p in contacts]
        cross = active_cross_green(port,spectrum,*contacts,q,energy)
        return np.array([[diagonal[0],cross],[cross.conjugate(),diagonal[1]]])

    def matrix(energy):
        return active(energy) + (1+cold_green(energy)[0])*np.eye(2)

    roots = []
    left, right = 1e-8*edge, 0.999*edge
    for index in range(2):
        eigenvalue = lambda energy: eigh(matrix(energy), eigvals_only=True)[index]
        if not eigenvalue(left) < 0 < eigenvalue(right):
            continue
        root = brentq(eigenvalue,left,right,xtol=1e-17)
        _, v = eigh(matrix(root)); null_vector = v[:,index]
        step = root*1e-4
        derivative = (active(root+step)-active(root-step))/(2*step) + cold_green(root)[1]*np.eye(2)
        response = np.array([active_cross_green(port,spectrum,w,p,q,root) for p in contacts])
        read_weight = abs(response@null_vector)**2/np.vdot(null_vector,derivative@null_vector).real
        roots.append({"stiffness": root, "stiffness_over_q_squared": root/(q@q), "polar_weight": read_weight})
    return sorted(roots, key=lambda row: row["stiffness"])


def trace_capacity(native, two_modes, trace_map, reference, contacts):
    """One imposed complex trace and one inventory leave a circle of amplitudes."""
    origin = native["O"]
    scalar_origin = abs(two_modes[origin[0],0])
    circular_origin = np.linalg.norm(two_modes[origin[1:],1])
    norm = np.vdot(reference,reference).real
    geometry = {}
    for (name, contact), (s, b) in zip(contacts.items(), trace_map):
        norm_of_row = abs(s)**2 + abs(b)**2
        # At this trace, a purely circular unit-occupation state is feasible.
        critical_trace = b
        circle_radius = abs(s*b)/norm_of_row
        center = s.conjugate()*critical_trace/norm_of_row
        particular = np.array([s.conjugate(),b.conjugate()])*critical_trace/norm_of_row
        tangent = np.array([-b,s])/np.sqrt(norm_of_row)
        angular_radius = np.sqrt(1-abs(critical_trace)**2/norm_of_row)
        zero_scalar_phase = -center/(angular_radius*tangent[0])
        np.testing.assert_allclose(abs(zero_scalar_phase), 1., atol=2e-14)
        slope = scalar_origin*circular_origin*np.sqrt(2)*circle_radius
        angle = 1e-5
        mode = particular+angular_radius*zero_scalar_phase*np.exp(1j*angle)*tangent
        state = two_modes @ mode
        a = abs(state[origin[0]]); bnorm = np.linalg.norm(state[origin[1:]])
        maximum_polar = a*np.sqrt(a*a+2*bnorm*bnorm)
        np.testing.assert_allclose(maximum_polar/angle, slope, rtol=1e-8)
        actual_trace = abs(np.vdot(contact,reference))
        at_actual_triangle_center = abs(s)*actual_trace/norm_of_row
        at_actual_circle_radius = abs(b)/np.sqrt(norm_of_row)*np.sqrt(norm-actual_trace**2/norm_of_row)
        geometry[name] = {
            "reference_trace_over_pure_circular_trace_at_same_occupation": actual_trace/(abs(b)*np.sqrt(norm)),
            "minimum_scalar_modal_amplitude_at_reference_trace": abs(at_actual_triangle_center-at_actual_circle_radius),
            "minimum_scalar_modal_amplitude_at_pure_circular_trace": abs(abs(center)-circle_radius),
            "unit_occupation_threshold_density_at_zero_for_uniform_compatible_phase": 1/(np.pi*slope),
        }
    return geometry


def run():
    native = load_geometry()
    faces, inversion = port_geometry(native)
    reference, spectrum, basis, ports = critical_local_hessian(native, faces, inversion)
    # These directions belong to the exact circular/scalar nullspace.
    spectrum[:3] = 0.
    port = ports @ basis
    h = np.sqrt(2/54)*np.array([1,1,1,6])
    # Matched is the cut bond. Return uses an inactive opposite-chamber face.
    # Both employ the actual filtered overlap row, with no fitted surface stiffness.
    contacts = {"matched": faces[3]@h, "opposite_chamber_return": faces[4]@h}
    native_origin = native["O"]
    physical_polar = np.zeros(len(reference), complex)
    physical_polar[native_origin[0]] = reference[native_origin[1]]
    physical_polar[native_origin[1]] = reference[native_origin[0]]
    w = basis.conj().T @ physical_polar
    contact_coordinates = {name: basis.conj().T@contact for name,contact in contacts.items()}

    # A finite layer at q=0 matches an arbitrary incident uniform read by
    # choosing one scalar amplitude. Thus matching alone does not pin occupation.
    bonds = folded_bonds(faces, FILTERED)
    _, states = eigh(native["H"] - sum(bonds))
    scalar = states[:, 0]
    cold_port = contacts["matched"]
    uniform = {name: abs(np.vdot(contact, reference) / np.vdot(cold_port, scalar))**2
               for name, contact in contacts.items()}
    circulating = reference-scalar*np.vdot(scalar, reference)
    two_modes = np.column_stack([scalar, circulating/np.linalg.norm(circulating)])
    trace_map = np.array(list(contacts.values())).conj() @ two_modes
    assert abs(np.linalg.det(trace_map)) > 1e-4
    selection = trace_capacity(native,two_modes,trace_map,reference,contacts)

    records = []
    for direction in (np.array([1., 0.]), np.ones(2)/np.sqrt(2)):
        for radius in (0.0025, 0.005, 0.01, 0.02):
            q = radius*direction
            active_edge = first_positive_threshold(port, spectrum, q)
            for depth in (1, 2, 4, 8):
                cold_edge, finite_green, half_green = cold_cap(native, faces, q, depth)
                row = {"q": q.tolist(), "depth": depth,
                       "cap_static_stiffness": 1/(1+finite_green(0.)[0]),
                       "half_space_static_stiffness": 1/(1+half_green),
                       "active_positive_edge": active_edge, "cap_positive_edge": cold_edge}
                for name, contact in contact_coordinates.items():
                    row[name] = contact_pole(port, spectrum, contact, w, q,
                                             active_edge, cold_edge, finite_green)
                if depth == 1:
                    row["both_contacts"] = two_contact_poles(port,spectrum,list(contact_coordinates.values()),
                                                             w,q,active_edge,cold_edge,finite_green)
                records.append(row)

    small = [r for r in records if r["depth"] == 1 and r["q"][1] == 0.][:3]
    for name in contacts:
        assert all(x[name] is not None for x in small)
    exponents = {}
    q = np.log([r["q"][0] for r in small])
    for label in ["cap_static_stiffness","half_space_static_stiffness"]:
        exponents[label] = np.polyfit(q, np.log([r[label] for r in small]), 1)[0]
    for name in contacts:
        exponents[name] = {k: np.polyfit(q, np.log([r[name][k] for r in small]), 1)[0]
                           for k in ("stiffness", "active_flat_contact_weight", "exposed_polar_weight")}
    validation_q = np.array([0.25, 0.1])
    validation_energy = 0.2*first_positive_threshold(port, spectrum, validation_q)
    green_errors = {}
    for name, contact in contacts.items():
        p = contact_coordinates[name]
        expected = active_cross_green(port, spectrum, p,p,validation_q,validation_energy).real
        green_errors[name] = check_surface_green_in_slab(spectrum,basis,ports,contact,
                                                            validation_q,validation_energy,expected)

    print("Thin/half-space and contact exponents:", exponents, flush=True)
    print("One-trace occupation geometry:", selection, "two-contact determinant:", abs(np.linalg.det(trace_map)), flush=True)
    for r in records:
        if r["q"] in ([0.0025,0], [0.01,0]) and r["depth"] in (1, 4):
            print(r, flush=True)
    Path(__file__).with_name("cap_results.json").write_text(json.dumps({
        "records": records, "small_q_exponents": exponents,
        "contact_green_finite_slab_absolute_errors": green_errors,
        "example_cap_scalar_occupation_per_site": uniform,
        "one_trace_occupation_geometry": selection,
        "two_prescribed_traces_determinant_magnitude": abs(np.linalg.det(trace_map)),
        "rows_from_scalar_and_circular_amplitudes": [
            [[float(v.real), float(v.imag)] for v in row] for row in trace_map]}, indent=2)+"\n")


if __name__ == "__main__":
    run()
