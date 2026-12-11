"""Frequency matching and nonlinear mixing in the registered Stage VII vertex."""

import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.optimize import brentq
import sympy as sp


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import stage_vii as native


def exact_channel_projection():
    rational = lambda a: sp.Matrix(a).applyfunc(lambda x: sp.Rational(str(x)))
    A, C = [rational(a) for a in (native.A, native.C)]
    identity = sp.eye(3)
    frequencies = [(-119-sp.sqrt(11041))/20, (-119+sp.sqrt(11041))/20, sp.Integer(1)]
    projections = []
    for i, omega in enumerate(frequencies):
        projector = identity
        for j, other in enumerate(frequencies):
            if i != j:
                projector = projector * (A-other*identity)/(omega-other)
        projections.append(projector.applyfunc(sp.simplify))
    assert sum(projections,sp.zeros(3)).applyfunc(sp.simplify) == identity
    diagonal = [sp.simplify(sp.trace(p*C)) for p in projections]
    assert diagonal[-1] == -sp.Rational(1,6)
    weight = sp.simplify(sum(v*v for v in diagonal)/sp.trace(C*C))
    assert 1-weight == sp.Rational(1158356,1490535)
    detuning_limit = sp.simplify(2*diagonal[-1]**2/sp.Rational(59,308))
    return {"unperturbed_frequencies": [float(w) for w in frequencies],
            "exact_frequencies": [str(w) for w in frequencies],
            "same_frequency_matrix_elements": [float(v) for v in diagonal],
            "cross_frequency_squared_kernel_fraction": float(1-weight),
            "exact_cross_frequency_squared_kernel_fraction": str(1-weight),
            "one_mode_locking_detuning_bound_at_unit_norm": float(detuning_limit)}


def model_coordinates():
    spectrum, vectors = eigh(native.R@native.A@native.Ri)
    C = vectors.T@(native.R@native.C@native.Ri)@vectors
    A_slots = np.r_[0:12,24:28]
    B_slots = np.r_[12:24,28:32]
    local = np.sqrt(2)*native.embed(native.Z)[A_slots]@native.Ri@vectors
    embed = np.zeros((33,6), complex)
    embed[A_slots,:3] = embed[B_slots,3:] = local
    np.testing.assert_allclose(embed.conj().T@embed,np.eye(6),atol=3e-15)
    np.testing.assert_allclose(native.H0@embed,embed@np.diag(np.tile(spectrum,2)),atol=2e-14)
    np.testing.assert_allclose(native.V@embed,embed@np.block([[np.zeros((3,3)),C],[C,np.zeros((3,3))]]),atol=2e-14)
    return spectrum, C, embed


def one_mode_locking_table(c):
    # Within a single resonantly projected carrier pair. A larger detuning
    # cannot be offset on the fixed relative phase (0 or pi) branch.
    norm, scale, t = 1., native.CHI, 1.
    cap = (1+t)*c*c*norm/scale

    def balance(z):
        return (1+t)*c*c*norm*z/(scale+abs(c)*norm*np.sqrt(1-z*z)/2)

    return [{"detuning": fraction*cap, "imbalance": brentq(
        lambda imbalance: balance(imbalance)-fraction*cap,0,1)} for fraction in [0.,0.25,0.5,0.9,0.99]]


def phase_average_flux(a,b,C,spectrum):
    read = a.conj()[:,None]*C*b[None,:]
    detuning = spectrum[:,None]-spectrum[None,:]
    opposite = np.isclose(detuning[:,:,None,None]+detuning[None,None,:,:],0.,atol=1e-10,rtol=0)
    average_square = np.sum((read[:,:,None,None]*read[None,None,:,:])[opposite])
    return float((2/native.CHI)*average_square.imag)


def check_weak_exchange(spectrum,C,embed):
    z = np.exp(1j*np.pi/4)
    ratio = -C[0,0]/C[2,2]
    # These two-band preparations have no diagonal overlap in aggregate.
    A_pair = np.array([1.,0.,1.])/2
    B_pair = z*np.array([1.,0.,ratio])/np.sqrt(2*(1+ratio**2))
    assert abs(np.vdot(A_pair,np.diag(np.diag(C))@B_pair)) < 1e-15
    prepared = {
        "same_winding_frequency": (np.array([0.,0.,1.])/np.sqrt(2),z*np.array([0.,0.,1.])/np.sqrt(2)),
        "single_detuned_pair": (np.array([1.,0.,0.])/np.sqrt(2),z*np.array([0.,0.,1.])/np.sqrt(2)),
        "two_frequency_swapped_pair": (A_pair,B_pair),
    }
    period = 2*np.pi/abs(spectrum[0]-spectrum[2])
    results = []
    for name,(a,b) in prepared.items():
        expected = phase_average_flux(a,b,C,spectrum)
        records = []
        for amplitude in (0.05,0.02,0.01,0.005):
            start = amplitude*embed@np.r_[a,b]
            sol = solve_ivp(lambda _,psi: native.rhs(psi), (0,period), start,
                            t_eval=[period],rtol=2e-12,atol=2e-15,method="DOP853")
            assert sol.success
            finish = embed.conj().T@sol.y[:,-1]
            N_A_change = np.vdot(finish[:3],finish[:3]).real/amplitude**2 - np.vdot(a,a).real
            normalized_rate = N_A_change/(period*amplitude**2)
            records.append({"initial_amplitude_scale":amplitude,"scaled_mean_occupation_flux":normalized_rate})
        np.testing.assert_allclose(records[-1]["scaled_mean_occupation_flux"],expected,atol=2e-4,rtol=1e-4)
        results.append({"preparation":name,"leading_average_scaled_flux":expected,"full_native_runs":records})
    assert abs(results[1]["leading_average_scaled_flux"]) < 1e-14
    assert results[2]["leading_average_scaled_flux"] > 0.1
    return results


if __name__ == "__main__":
    exact = exact_channel_projection()
    frequencies,C,embed=model_coordinates()
    np.testing.assert_allclose(frequencies,exact["unperturbed_frequencies"],atol=2e-14)
    np.testing.assert_allclose(np.diag(C),exact["same_frequency_matrix_elements"],atol=2e-14)
    selected = {"frequency_projection":exact,"kernel_in_mode_basis":C.tolist(),
                "projected_winding_locking":one_mode_locking_table(C[-1,-1]),
                "phase_average_exchange":check_weak_exchange(frequencies,C,embed)}
    for label,result in selected.items():
        print(label,result,flush=True)
    Path(__file__).with_name("results.json").write_text(json.dumps(selected,indent=2)+"\n")
