"""Recover the frame from native currents and test relative registration."""

import json
from itertools import combinations
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.spatial.transform import Rotation
import sympy as sp


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import stage_vii as native


FRAME_GRAM = 4*np.eye(4) - np.ones((4,4))


def circular(axis):
    axis = np.asarray(axis, float)
    axis = axis / np.linalg.norm(axis)
    e = np.eye(3)[np.argmin(abs(axis))]
    direction = e - axis*np.dot(axis, e)
    direction /= np.linalg.norm(direction)
    return (direction + 1j*np.cross(axis, direction))/np.sqrt(2)


def ring_means(state):
    current = native.current(state, 1.)
    rings = []
    for chamber in range(2):
        for i in range(4):
            corners = [j for j in range(4) if j != i]
            if (i+chamber) % 2:
                corners.reverse()
            sites = [native.outer[chamber,i,j] for j in corners]
            rings.append(np.mean([current[j, k] for j, k in zip(sites, sites[1:]+sites[:1])]))
    return np.array(rings)


def recover_frame():
    axes = Rotation.from_euler("xyz", [0.137, -0.291, 0.359]).as_matrix().T
    start = np.array([1/3, 1., 0.]); start /= np.sqrt(start@native.G@start)
    states = np.column_stack([native.embed(circular(axis))@start for axis in axes])
    rows = []
    for time in (0., 0.03, 0.2, 1., 3., 9.):
        waves = expm(-1j*time*native.H)@states
        read = np.column_stack([ring_means(wave) for wave in waves.T])
        # Recovery after acquisition uses the measured currents and a common
        # diagonal normalization. It never takes the simulated axes as input.
        physical = read[:4]
        scale = np.sqrt(3/np.mean(np.sum(physical**2, axis=1)))
        frame = scale*physical
        np.testing.assert_allclose(frame@frame.T, FRAME_GRAM, atol=5e-14)
        np.testing.assert_allclose(scale*read[4:], -frame, atol=5e-14)
        mids = np.array([(frame[i]+frame[j])/2 for i,j in combinations(range(4),2)])
        midpoint_gram = mids@mids.T
        expected = np.eye(6) - np.fliplr(np.eye(6))
        np.testing.assert_allclose(midpoint_gram, expected, atol=5e-14)
        core = sum(np.linalg.norm(native.core_moment(wave,1.))**2 for wave in waves.T)**0.5
        rows.append({"time":time,"normalized_ring_gram_error":float(np.max(abs(frame@frame.T-FRAME_GRAM))),
                     "core_angular_current_norm_over_three_probes":float(core)})
    assert rows[0]["core_angular_current_norm_over_three_probes"] < 1e-18
    assert min(row["core_angular_current_norm_over_three_probes"] for row in rows[1:]) > 0
    return rows


def invariant_embedding():
    # Build both chambers separately, preserving arbitrary relative phase axes.
    A_slots = np.r_[0:12,24:28]
    B_slots = np.r_[12:24,28:32]
    local = np.hstack([np.sqrt(2)*native.embed(e)[A_slots]@native.Ri for e in np.eye(3)])
    np.testing.assert_allclose(local.T@local, np.eye(9), atol=3e-15)
    Q = np.zeros((33, 18), complex)
    Q[A_slots,:9] = Q[B_slots,9:] = local
    onsite = native.R@native.A@native.Ri
    cross = native.R@native.C@native.Ri
    zero = np.zeros((3,3))
    # Reorder so each spatial orientation carries the six chamber amplitudes.
    order = [base+3*axis+j for axis in range(3) for base in (0,9) for j in range(3)]
    Q = Q[:,order]
    local_reduced = np.block([[onsite,zero],[zero,onsite]])
    cross_reduced = np.block([[zero,cross],[cross,zero]])
    np.testing.assert_allclose(native.H0@Q, Q@np.kron(np.eye(3),local_reduced), atol=4e-15)
    np.testing.assert_allclose(native.V@Q, Q@np.kron(np.eye(3),cross_reduced), atol=4e-15)
    rational = lambda matrix: sp.Matrix(np.asarray(matrix).astype(float)).applyfunc(lambda v: sp.Rational(str(v)))
    H0, V, A, C = map(rational, (native.H0, native.V, native.A, native.C))
    zero = sp.zeros(3)
    exact_cross = zero.row_join(C).col_join(C.row_join(zero))
    for axis in range(3):
        tiles = sp.zeros(33,6)
        for (chamber,i,j), row in native.outer.items():
            tiles[row,3*chamber] = int(native.S[i,axis])
            tiles[row,3*chamber+1] = int(native.S[j,axis])
        for (chamber,i), row in native.inner.items():
            tiles[row,3*chamber+2] = int(native.S[i,axis])
        assert H0*tiles == tiles*sp.diag(A,A)
        assert V*tiles == tiles*exact_cross
    return Q


def circular_overlap_identity():
    # Hold the first chirality along e3 and rotate the other about e2.
    t = sp.symbols("theta", real=True)
    z0 = sp.Matrix([1,sp.I,0])/sp.sqrt(2)
    z1 = sp.Matrix([sp.cos(t),sp.I,-sp.sin(t)])/sp.sqrt(2)
    assert sp.simplify((z0.conjugate().T*z1)[0]-(1+sp.cos(t))/2) == 0


def registration_checks():
    Q = invariant_embedding()
    circular_overlap_identity()
    rows = []
    for degrees, N_A in [(0,0.5),(60,0.5),(90,0.5),(180,0.5),(90,0.7)]:
        theta = np.deg2rad(degrees)
        c = np.cos(theta); sin = np.sin(theta)
        z_A = np.array([1.,1j,0])/np.sqrt(2)
        z_B = np.array([c,1j,-sin])/np.sqrt(2)
        N_B = 1-N_A
        a = np.sqrt(N_A)*native.R@native.X/np.sqrt(native.X@native.G@native.X)
        trial = np.array([0.2,0.95,-0.11])
        b = np.sqrt(N_B)*native.R@trial/np.sqrt(trial@native.G@trial)
        initial = np.vstack([np.outer(a,z_A), np.outer(b,z_B)])
        wave = Q@initial.ravel(order="F")
        ts = np.linspace(0,10,75)
        trajectory = solve_ivp(lambda _, state: native.rhs(state), (ts[0],ts[-1]),wave,
                               t_eval=ts, rtol=2e-11, atol=2e-12,method="DOP853")
        assert trajectory.success
        expected_gram = initial.conj().T@initial
        expected_minimum = (1-np.sqrt((N_A-N_B)**2+4*N_A*N_B*((1+c)/2)**2))/2
        max_gram_error = 0.
        for state in trajectory.y.T:
            X = (Q.conj().T@state).reshape(6,3,order="F")
            gram = X.conj().T@X
            max_gram_error = max(max_gram_error,np.max(abs(gram-expected_gram)))
            outside = np.linalg.eigvalsh(gram)[:-1].sum()
            np.testing.assert_allclose(outside, expected_minimum, atol=5e-10)
            np.testing.assert_allclose(Q@X.ravel(order="F"), state, atol=3e-13)
        rows.append({"angular_separation_degrees":degrees,"initial_A_occupation":N_A,
                     "unavoidable_occupation_outside_one_common_orientation":float(expected_minimum),
                     "max_spatial_gram_drift":float(max_gram_error)})
    return rows


if __name__ == "__main__":
    result = {"geometry_from_currents":recover_frame(),"relative_registration":registration_checks()}
    for key, rows in result.items():
        print(key)
        for record in rows:
            print(record)
    Path(__file__).with_name("results.json").write_text(json.dumps(result,indent=2)+"\n")
