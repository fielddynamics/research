#!/usr/bin/env python3
"""Test a conditional gauge completion on the native overlap and diamond bonds."""

from itertools import combinations

import numpy as np
from scipy.constants import alpha
from scipy.integrate import solve_ivp
from scipy.sparse.csgraph import connected_components
import sympy as sp

from verify_native_helium_exchange import native, stage_ix_model
from verify_face_pairs import TETRAHEDRON


def check_native_charge_obstruction():
    cell, _, _, _ = stage_ix_model()
    for operator in (cell, native.H0):
        bonds = operator.copy()
        np.fill_diagonal(bonds, 0)
        assert connected_components(bonds, directed=False, return_labels=False) == 1
    signs = np.repeat([-1., 1., 0.], [16, 16, 4])
    signed_operator = np.diag(signs)
    # Calculate a nonzero leakage witness using an actual cross-chamber bond.
    tail, head = np.argwhere(cell[:16, 16:32] != 0)[0]
    head += 16
    state = np.zeros(len(cell), complex)
    state[[tail, head]] = [1/np.sqrt(2), 1j/np.sqrt(2)]
    leakage = (1j * np.vdot(state, (cell @ signed_operator - signed_operator @ cell) @ state)).real
    np.testing.assert_allclose(abs(leakage), 2, atol=2e-14)
    print(f"H36 chamber-odd charge leakage on one inherited bond: {leakage:+.6f}.")


def check_gauged_stage_vii():
    rng = np.random.default_rng(631)
    size = len(native.H0)
    tail, head = np.where(np.triu((native.H0 != 0) | (native.V != 0), 1))
    columns = np.arange(len(tail))
    incidence = np.zeros((size, len(tail)))
    incidence[tail, columns] = 1
    incidence[head, columns] = -1
    q = -1.
    electric_stiffness = 0.8
    background = -q/size

    def read(state, phase):
        link = np.exp(1j*q*phase)
        overlap = np.real(np.vdot(state[tail], native.V[tail, head]*link*state[head]))
        bonds = (native.H0[tail, head] + native.gain(overlap)*native.V[tail, head])*link
        matter = np.diag(native.H0).astype(complex) * state
        np.add.at(matter, tail, bonds*state[head])
        np.add.at(matter, head, bonds.conj()*state[tail])
        current = -2*q*np.imag(state[tail].conj()*bonds*state[head])
        hopping = 2*np.real(np.vdot(state[tail], native.H0[tail, head]*link*state[head]))
        settlement = 4*(abs(overlap) - native.CHI*np.log1p(abs(overlap)/native.CHI))
        energy = np.diag(native.H0) @ abs(state)**2 + hopping + settlement
        return -1j*matter, current, energy

    seed = rng.normal(size=size) + 1j*rng.normal(size=size)
    seed /= np.linalg.norm(seed)
    phase = 0.19*rng.normal(size=len(tail))
    derivative, current, energy = read(seed, phase)
    np.testing.assert_allclose(read(seed, np.zeros_like(phase))[0], native.rhs(seed), atol=2e-14)
    charge_derivative = 2*q*np.real(seed.conj()*derivative)
    np.testing.assert_allclose(charge_derivative, -incidence @ current, atol=2e-14)
    vertex_phases = rng.normal(size=size)
    rotation = np.exp(1j*q*vertex_phases)
    rotated = read(rotation*seed, phase + incidence.T @ vertex_phases)
    np.testing.assert_allclose(rotated[0], rotation*derivative, atol=2e-14)
    np.testing.assert_allclose(rotated[1], current, atol=2e-14)
    np.testing.assert_allclose(rotated[2], energy, atol=2e-14)
    # Verify the conserved current directly against the derivative of the energy.
    variation = rng.normal(size=len(tail))
    step = 1e-5
    finite_difference = (read(seed, phase + step*variation)[2]
                         - read(seed, phase - step*variation)[2]) / (2*step)
    np.testing.assert_allclose(finite_difference, current @ variation, atol=8e-10)

    charge = q*abs(seed)**2 + background
    laplacian = incidence @ incidence.T
    flux = incidence.T @ (np.linalg.pinv(laplacian, hermitian=True) @ charge)
    edge_count = len(tail)

    def unpack(sample):
        return (sample[:size] + 1j*sample[size:2*size],
                sample[2*size:2*size+edge_count], sample[2*size+edge_count:])

    def rhs(time, sample):
        state, links, electric = unpack(sample)
        velocity, current, _ = read(state, links)
        return np.r_[velocity.real, velocity.imag, electric_stiffness*electric, -current]

    initial = np.r_[seed.real, seed.imag, phase, flux]
    history = solve_ivp(rhs, (0., 12.), initial, t_eval=np.linspace(0, 12, 161),
                        method="DOP853", rtol=2e-13, atol=2e-15)
    assert history.success
    initial_energy = energy + electric_stiffness*np.vdot(flux, flux).real/2
    max_gauss_error = max_energy_error = 0.
    for sample in history.y.T:
        state, links, electric = unpack(sample)
        gauss = incidence @ electric - (q*abs(state)**2 + background)
        total = read(state, links)[2] + electric_stiffness*np.vdot(electric, electric).real/2
        max_gauss_error = max(max_gauss_error, np.max(abs(gauss)))
        max_energy_error = max(max_energy_error, abs(total - initial_energy))
    print(f"Gauged Stage VII, {edge_count} inherited bonds: maximum Gauss residual "
          f"{max_gauss_error:.2e}, energy residual {max_energy_error:.2e}.")
    assert max_gauss_error < 2e-10 and max_energy_error < 2e-10
    assert np.linalg.norm(unpack(history.y[:, -1])[2] - flux) > 0.1


def diamond_cycles():
    # A-to-B bond j ends at the B vertex of cell shifted by b_j.
    shifts = np.vstack([np.zeros(3, dtype=int), np.eye(3, dtype=int)])
    cycles = []
    for i, j, k in combinations(range(4), 3):
        position = np.zeros(3, dtype=int)
        loop = []
        for bond, sign in ((i, 1), (j, -1), (k, 1), (i, -1), (j, 1), (k, -1)):
            if sign < 0:
                position -= shifts[bond]
            loop.append((bond, sign, position.copy()))
            if sign > 0:
                position += shifts[bond]
        np.testing.assert_array_equal(position, 0)
        cycles.append(loop)
    return shifts, cycles


def check_diamond_transverse():
    directions = np.array(TETRAHEDRON)
    shifts, cycles = diamond_cycles()
    primitive = directions[1:] - directions[0]
    np.testing.assert_allclose(abs(np.linalg.det(primitive)), 16, atol=2e-14)

    # Exact leading curl in Cartesian coordinates with link A = d_j dot A_cart.
    kx, ky, kz = sp.symbols("kx ky kz", real=True)
    wave = sp.Matrix([kx, ky, kz])
    leading = sp.zeros(4, 3)
    for index, loop in enumerate(cycles):
        for bond, sign, cell in loop:
            leading[index, :] += sign * wave.dot(sp.Matrix(cell @ primitive)) * sp.Matrix([directions[bond]])
    gram = (leading.T * leading).applyfunc(sp.expand)
    transverse = wave.dot(wave)*sp.eye(3) - wave*wave.T
    coefficient = gram[0, 0].coeff(ky, 2)
    assert coefficient > 0
    assert (gram - coefficient*transverse).applyfunc(sp.expand).is_zero_matrix
    # |d_j dot A|^2 sums to 4 |A|^2, so this is the link eigenvalue slope.
    slope = float(coefficient/4)

    for direction in (np.array([1., 0., 0.]), np.ones(3)/np.sqrt(3),
                      np.array([1., -2., 3.])/np.sqrt(14)):
        wavevector = 0.001*direction
        phases = primitive @ wavevector
        incidence = np.vstack([np.ones(4), -np.exp(-1j*(shifts @ phases))])
        curl = np.zeros((4, 4), complex)
        for index, loop in enumerate(cycles):
            for bond, sign, cell in loop:
                curl[index, bond] += sign*np.exp(1j*(cell @ phases))
        np.testing.assert_allclose(curl @ incidence.conj().T, 0, atol=2e-14)
        eigenvalues = np.linalg.eigvalsh(curl.conj().T @ curl)
        np.testing.assert_allclose(eigenvalues[:2], 0, atol=1e-17)
        np.testing.assert_allclose(eigenvalues[2:]/(wavevector @ wavevector), slope, rtol=3e-6)

        # The same field spectrum permits a continuous range of longitudinal
        # exchange coefficients at fixed matter charge and hopping.
        laplacian = incidence @ incidence.conj().T
        acoustic = np.linalg.eigvalsh(laplacian)[0]
        np.testing.assert_allclose(acoustic/(wavevector @ wavevector), 2., rtol=2e-6)
        transition = np.array([1., -1.])
        exchange_kernel = np.vdot(transition, np.linalg.solve(laplacian, transition)).real
        assert exchange_kernel > 0
        for stiffness in (0.5, 1., 2.):
            magnetic = 1/(slope*stiffness)
            omega = np.sqrt(stiffness*magnetic*eigenvalues[2:])
            np.testing.assert_allclose(omega/np.linalg.norm(wavevector), 1., rtol=2e-6)
            exchange = stiffness*exchange_kernel
            np.testing.assert_allclose(exchange/exchange_kernel, stiffness, atol=2e-15)
    print(f"Diamond elementary hexagons: transverse squared-frequency slope {slope:g} κβ.")
    print("Doubling the electric stiffness doubles Gauss exchange at the same transverse speed.")
    stiffness_ratio = (np.pi * np.sqrt(slope) * alpha)**2
    print(f"For unit charge, matching the external fine-structure constant needs "
          f"κ/β={stiffness_ratio:.8f}.")


if __name__ == "__main__":
    check_native_charge_obstruction()
    check_gauged_stage_vii()
    check_diamond_transverse()
