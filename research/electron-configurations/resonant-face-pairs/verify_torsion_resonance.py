#!/usr/bin/env python3
"""Read the signed connection pattern and test unmodified native spectra."""

from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag
import sympy as sp

from verify_face_pairs import TETRAHEDRON
from verify_mediated_exchange import native_cell
from verify_native_core import load_stage_vii, verify_core_geometry, verify_invariant_block


def verify_connection_reader():
    root = Path(__file__).resolve().parents[3]
    source = root / "proofs/orbital-connection-refinement/verify_orbital_connection_refinement.py"
    spec = spec_from_file_location("gfd_refinement", source)
    refinement = module_from_spec(spec)
    spec.loader.exec_module(refinement)

    slots = refinement.SLOTS
    pairs = refinement.PAIRS
    labels = refinement.LABELS
    half = sp.Rational(1, 2)
    lift = refinement.dictionary()*refinement.refine((half, half), (half,)*4)
    torsion = sp.diag(*(int(sector == -1) for sector, *_ in slots))
    read = sp.zeros(16, 64)
    star = sp.zeros(64)
    for col, (sector, i, a, b) in enumerate(slots):
        if sector != -1:
            continue
        c, d = (label for label in labels if label not in (a, b))
        orientation = refinement.sign((a, b, c, d))
        star[slots.index((-1, i, c, d)), col] = orientation
        if i == c:
            read[pairs.index((i, d)), col] = orientation
        elif i == d:
            read[pairs.index((i, c)), col] = -orientation
    off_diagonal = sp.diag(*(int(i != j) for i, j in pairs))
    swap = refinement.permutation_matrix(pairs, lambda pair: (pair[::-1], 1))
    assert star**2 == torsion
    assert read*lift == off_diagonal/2
    pair_operator = read.T*swap*read
    assert lift.T*pair_operator*lift == swap*off_diagonal/4

    angular = refinement.currents()
    t = torsion*lift*angular
    metric = angular.T*angular
    assert pair_operator*t == t*sp.diag(1, 1, -1, -1, -1)
    assert t.T*t == metric/4
    assert t.T*star*t == sp.zeros(5)
    contraction, exterior = refinement.extractors()
    assert (contraction*star*t).is_zero_matrix and (exterior*star*t).is_zero_matrix
    for sign in (-1, 1):
        assert t.T*(torsion + sign*star)*t/2 == metric/8
    for perm in permutations(labels):
        action = refinement.permutation_matrix(
            pairs, lambda pair: (tuple(perm[i] for i in pair), refinement.sign(perm))
        )
        assert action*swap == swap*action


def native_spectral_checks():
    native = load_stage_vii()
    local, read, modes_a = verify_invariant_block(native, verify_core_geometry())
    modes_b = np.zeros_like(modes_a)
    for (side, i, j), row in native.outer.items():
        if side == 1:
            modes_b[row, :] = modes_a[native.outer[0, i, j], :]
    basis = np.column_stack((modes_a, modes_b))
    tau = sp.diag(1, 1, -1, -1, -1)
    g = sp.symbols("g", real=True)
    nu = sp.symbols("nu")
    swap_chambers = sp.BlockMatrix([[sp.zeros(5), sp.eye(5)], [sp.eye(5), sp.zeros(5)]]).as_explicit()
    grade = sp.diag(tau, tau)
    # Exact intertwining of the embedded native V was verified in verify_invariant_block.
    reduced = sp.eye(10) - g*swap_chambers*grade/2
    assert sp.trace(grade*(reduced - sp.eye(10))) == 0
    assert sp.trace(grade*swap_chambers*reduced)/10 == -g/2
    for sigma in (1, -1):
        pair = sp.Matrix([[1, -g*sigma/2], [-g*sigma/2, 1]])
        expected = ((nu-1)*sp.eye(2) - g*sigma*sp.Matrix([[0, 1], [1, 0]])/2)
        assert ((nu*sp.eye(2) - pair)*expected
                - ((nu-1)**2-g**2/4)*sp.eye(2)).applyfunc(sp.simplify).is_zero_matrix

    # Check the full native vector field and its rotating-frame Jacobian.
    orientations = [
        [1, 1j, 0],
        np.array([1, -1, 0])/np.sqrt(2) + 1j*np.array([1, 1, -2])/np.sqrt(6),
    ]
    parity = np.array([1, 1, -1, -1, -1])
    even = (modes_a + modes_b)/np.sqrt(2)
    odd = (modes_a - modes_b)/np.sqrt(2)
    np.testing.assert_allclose(basis.conj().T@basis, np.eye(10), atol=2e-14)
    peak_error = 0
    print("Stage VII rotating model units   d poles                f poles")
    for gain in (0.5, 0.75, 1.0, 1.25, 1.5):
        branch = native.branch(gain)
        omega = branch["omega"]
        model = np.array(local + gain*read, dtype=float)
        predicted = np.array(reduced.subs(g, gain), dtype=float)
        np.testing.assert_allclose(model@basis, basis@predicted, atol=2e-14)
        lower_upper = sorted([1-omega-gain/2, 1-omega+gain/2])
        for modes in (np.array([0, 1, 5, 6]), np.array([2, 3, 4, 7, 8, 9])):
            poles = np.linalg.eigvalsh(predicted[np.ix_(modes, modes)] - omega*np.eye(len(modes)))
            np.testing.assert_allclose(poles, np.repeat(lower_upper, len(modes)//2), atol=2e-14)
        for probe in (0.2+0.35j, 1.3+0.17j):
            resolvent = np.linalg.solve(probe*np.eye(33) - model, modes_a)
            denominator = (probe-1)**2 - gain**2/4
            np.testing.assert_allclose(modes_a.conj().T@resolvent,
                                       (probe-1)/denominator*np.eye(5), atol=2e-13)
            np.testing.assert_allclose(modes_b.conj().T@resolvent,
                                       -gain*np.diag(parity)/(2*denominator), atol=2e-13)
        for direction in orientations:
            pump = np.sqrt(branch["n"])*native.embed(np.asarray(direction)/np.sqrt(2))@branch["x"]
            np.testing.assert_allclose(native.rhs(pump), -1j*omega*pump, atol=3e-14)
            np.testing.assert_allclose(basis.conj().T@native.V@pump, 0, atol=3e-14)
            for chamber_sign, vectors in ((1, even), (-1, odd)):
                frequencies = 1-omega-chamber_sign*parity*gain/2
                for index, v in enumerate(vectors.T):
                    # Complex perturbation checks both quadratures of the real-linear Jacobian.
                    for phase in (1, 1j):
                        step = 2e-5*phase*v
                        difference = (native.rhs(pump+step) - native.rhs(pump-step))/(4e-5)
                        measured = difference + 1j*omega*phase*v
                        target = -1j*frequencies[index]*phase*v
                        peak_error = max(peak_error, np.max(abs(measured-target)))
                        np.testing.assert_allclose(measured, target, atol=2e-9)
        shown = f"({lower_upper[0]: .6f}, {lower_upper[1]: .6f})"
        print(f"gain {gain:5.2f}                      {shown}      {shown}")
    print(f"Full-vector-field finite-difference maximum error: {peak_error:.2e}.")
    finite_probe_symmetry(native, modes_a, modes_b)


def finite_probe_symmetry(native, modes_a, modes_b):
    """Exchange one d/f polarization and flip its TetB phase."""
    ad, af = modes_a[:, 0], modes_a[:, 2]
    bd, bf = modes_b[:, 0], modes_b[:, 2]
    selected = np.column_stack((ad, af, bd, bf))
    replaced = np.column_stack((af, ad, -bf, -bd))
    isometry = np.eye(33) + (replaced-selected)@selected.conj().T
    for operator in (native.H0, native.V):
        np.testing.assert_allclose(operator@isometry, isometry@operator, atol=2e-14)
    initial = native.branch(1)["p"] + 0.6*ad + (0.25+0.15j)*bd
    # Both chambers are seeded so their read can feed back on the native gain.
    assert abs(np.vdot(initial, native.V@initial).real/2 - native.CHI) > 0.07
    times = np.linspace(0, 4, 81)

    def evolve(state):
        result = solve_ivp(lambda _, x: native.rhs(x), (times[0], times[-1]), state,
                           t_eval=times, method="DOP853", rtol=2e-11, atol=2e-13)
        assert result.success
        return result.y

    first = evolve(initial)
    second = evolve(isometry@initial)
    np.testing.assert_allclose(second, isometry@first, atol=2e-10)
    print("Finite-amplitude d/f swap with a TetB phase flip agrees over 81 time samples.")


def stage_ix_model():
    chamber, shortcut, modes, tau, central_a, central_b = native_cell()
    dark = block_diag(modes, modes, np.zeros((4, 0)))
    cell = np.block([[chamber, shortcut, central_a],
                     [shortcut.T, chamber, central_b],
                     [central_a.T, central_b.T, np.zeros((4, 4))]])
    return cell, dark, modes, tau


def flower_face_blocks(filtered=False):
    """Inherited matched-face blocks in the local ordered-pair tile ordering."""
    face_weights = np.array([1, 1, 1, 6])
    full = np.array([[0, 2, 2, 1], [2, 0, 2, 1], [2, 2, 0, 1], [1, 1, 1, 6]])/9
    kernel = np.outer(face_weights, face_weights)/54 if filtered else full
    blocks = np.zeros((4, 36, 36))
    for i in range(4):
        a_ports = [4*i+j for j in range(4) if i != j] + [16+5*i]
        b_ports = [16+4*i+j for j in range(4) if i != j] + [5*i]
        blocks[i][np.ix_(a_ports, b_ports)] = -kernel
    return blocks


def stage_ix_controls():
    cell, dark, _, tau = stage_ix_model()
    control = cell.copy()
    control[:16, 16:32] = control[16:32, :16] = 0
    target = np.block([[np.eye(5), -tau], [-tau, np.eye(5)]])
    np.testing.assert_allclose(control@dark, dark, atol=2e-14)
    np.testing.assert_allclose(cell@dark, dark@target, atol=2e-14)
    print("Stage IX local poles (both sectors): central port {1, 1}; direct bonds {0, 2}.")
    embed = block_diag(dark, dark)
    for key in ("filtered", "full"):
        cross = flower_face_blocks(filtered=key == "filtered").sum(axis=0)
        lattice = np.block([[cell, cross], [cross.T, cell]])
        compressed = embed.T@lattice@embed
        np.testing.assert_allclose(lattice@embed, embed@compressed, atol=2e-14)
        if key == "filtered":
            poles = np.array([0, 0, 2, 2])
        else:
            poles = np.sort([1 + s*(np.sqrt(82) + p)/9 for s in (-1, 1) for p in (-1, 1)])
        for angular in (np.arange(2), np.arange(2, 5)):
            indices = np.concatenate([angular + 5*j for j in range(4)])
            values = np.linalg.eigvalsh(compressed[np.ix_(indices, indices)])
            np.testing.assert_allclose(values, np.repeat(poles, len(angular)), atol=3e-14)
        print(f"Stage IX {key} zone-centre Flower poles (both angular sectors): {poles.round(8)}.")


if __name__ == "__main__":
    verify_connection_reader()
    print("Connection reader: exact +1/4 for d and -1/4 for f at equal weight.")
    print("Hodge self-dual and anti-self-dual weights: 1/8 each in both sectors.")
    native_spectral_checks()
    stage_ix_controls()
    print("All native resonance checks passed.")
