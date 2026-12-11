"""Can a native scalar singlet expose winding handedness through intensity beats?"""

import argparse
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
import sympy as sp


sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import stage_vii as native


def address_map(chamber):
    read = np.zeros((16,33))
    for i in range(4):
        for j in range(4):
            site = native.inner[chamber,i] if j == i else native.outer[chamber,i,j]
            read[4*i+j,site] = 1
    return read


def singlet_pilot():
    scalar = np.zeros((33,3))
    scalar[:24,0] = 1/np.sqrt(24)
    scalar[24:32,1] = 1/np.sqrt(8)
    scalar[native.O,2] = 1.
    for H in (native.H0,native.V):
        np.testing.assert_allclose(H@scalar,scalar@(scalar.T@H@scalar),atol=2e-15)
    frequencies,vectors = eigh(scalar.T@native.H@scalar)
    mode = np.argmax(abs(vectors[-1,:]))
    pilot = scalar@vectors[:,mode]
    pilot *= np.sign(pilot[native.O])
    return pilot, float(frequencies[mode])


def exact_grades():
    matrix = sp.ones(4)/4
    contrast = sp.eye(4)-matrix
    k = sp.kronecker_product
    uniform = k(matrix,matrix)
    single = k(matrix,contrast)+k(contrast,matrix)
    dual = k(contrast,contrast)
    v,w = sp.symbols("v w",real=True)
    pilot = sp.Matrix([w if i == j else v for i in range(4) for j in range(4)])
    assert single*pilot == sp.zeros(16,1)
    diagonal = sp.Matrix([(1 if i == j else 0)-sp.Rational(1,4) for i in range(4) for j in range(4)])
    assert dual*pilot == (w-v)*diagonal
    return [np.array(p,float) for p in (uniform,single,dual)]


def read_handedness(sign,epsilon,times,beat_sign,frequency,pilot,sites,grades,decoder):
    z = np.array([1.,sign*1j,0.])/np.sqrt(2)
    x = native.X/np.sqrt(native.X@native.G@native.X)
    vortex = native.embed(z)@x
    assert abs(np.vdot(vortex,native.V@pilot)) < 1e-15
    # Vanishing cross-read means the scalar pilot is an exact first-order
    # eigenmode about this nonlinear winding state with the registered gain.
    overlap = np.vdot(vortex,native.V@vortex).real/2
    np.testing.assert_allclose(overlap,native.CHI,atol=2e-15)
    np.testing.assert_allclose(native.H@pilot,frequency*pilot,atol=5e-15)
    initial = np.sqrt(1-epsilon**2)*vortex + epsilon*pilot
    req = solve_ivp(lambda t,state: native.rhs(state), (0.,times[-1]), initial, t_eval=times,
                    rtol=2e-12,atol=2e-14,method="DOP853")
    assert req.success
    recovered = []
    for grade in grades[1:]:
        intensity = abs(grade@sites@req.y)**2
        beat = (intensity[:,0]-intensity[:,2]+1j*beat_sign*(intensity[:,1]-intensity[:,3]))/(4*epsilon)
        if np.linalg.norm(grade@sites@pilot) < 1e-12:
            recovered.append({"normalized_beat_strength":float(np.linalg.norm(beat))})
            continue
        reference = grade@sites@pilot
        assert min(abs(reference))>1e-3
        decoded = np.linalg.lstsq(decoder,beat/reference,rcond=None)[0]
        decoded /= np.linalg.norm(decoded)
        handedness = (-1j*np.cross(decoded.conj(),decoded)).real
        recovered.append({"normalized_beat_strength":float(np.linalg.norm(beat)),
                          "decoded_handedness":handedness.tolist(),
                          "error":float(np.linalg.norm(handedness-[0.,0.,sign]))})
    return recovered


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    pilot,carrier = singlet_pilot()
    grades = exact_grades()
    sites = address_map(0)
    x = native.X/np.sqrt(native.X@native.G@native.X)
    decoder = grades[2]@sites@np.column_stack([native.embed(e)@x for e in np.eye(3)])
    winding_frequency = 1.1
    detuning = winding_frequency-carrier
    samples = np.arange(4)*np.pi/(2*abs(detuning))
    records = []
    for epsilon in (0.02,0.01,0.005):
        for sign in (1,-1):
            result = read_handedness(sign,epsilon,samples,np.sign(detuning),carrier,pilot,sites,grades,decoder)
            records.append({"pilot_amplitude":epsilon,"true_handedness":sign,
                            "one_contrast":result[0],"two_contrasts":result[1]})
    assert all(r["two_contrasts"]["error"]<0.05 for r in records)
    assert all(r["one_contrast"]["normalized_beat_strength"]<r["two_contrasts"]["normalized_beat_strength"]/8 for r in records)
    output = {"scalar_pilot_frequency":carrier, "balanced_winding_frequency":winding_frequency,
              "beat_frequency":abs(detuning),"records":records}
    args.output.write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps(output,indent=2))
