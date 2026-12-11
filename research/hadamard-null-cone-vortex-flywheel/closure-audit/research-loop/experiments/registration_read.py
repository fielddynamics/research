"""Test which directional information a resonant winding read preserves."""

import argparse
import json
from pathlib import Path
import sys

import numpy as np
import sympy as sp


sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import stage_vii as native


def intensity_rank(rows):
    """Rank on the six real entries of Re(z z*)."""
    return sp.Matrix([[x*x,y*y,z*z,x*y,x*z,y*z] for x,y,z in rows.tolist()]).rank()


def exact_read():
    signs = sp.Matrix(native.S)
    coeff = sp.Matrix([sp.Rational(1,3),1,0])
    chamber = sp.Matrix(native.A).applyfunc(lambda x: sp.Rational(str(x)))
    assert chamber*coeff == coeff
    rows = sp.Matrix([list(signs[i,:]/3 + signs[j,:]) if i != j else [0,0,0]
                      for i in range(4) for j in range(4)])
    means = sp.ones(4)/4
    contrasts = sp.eye(4)-means
    k = sp.kronecker_product
    grades = [k(means,means), k(means,contrasts)+k(contrasts,means), k(contrasts,contrasts)]
    channels = [p*rows for p in grades]
    result = []
    for label, part, expected_rank, expected_intensity_rank, weight in zip(
            ("uniform", "one contrast", "two contrasts", "full"), [*channels,rows],
            (0,3,3,3), (0,4,6,6), (0,sp.Rational(2,3),sp.Rational(1,3),1)):
        assert part.rank() == expected_rank
        assert intensity_rank(part) == expected_intensity_rank
        assert part.T*part == weight*(rows.T*rows)
        result.append({"read": label, "coherent_rank": expected_rank,
                       "intensity_rank_on_real_polarization": expected_intensity_rank,
                       "fraction_of_winding_norm": float(weight)})
    return rows, channels, result


def measure_chirality(rows):
    """Recover chirality from signed coherent data, with an unknown starting phase."""
    read = np.array(rows, float)
    # A circular probe around a generic direction, with arbitrary phase.
    normal = np.array([1.,2.,-1.])/np.sqrt(6)
    x = np.cross(normal,np.array([0.,0.,1.]))
    x /= np.linalg.norm(x)
    y = np.cross(normal,x)
    z = (x + 1j*y)/np.sqrt(2)
    data = read@z
    intensity = abs(data)**2
    conjugate_intensity = abs(read@z.conj())**2
    assert np.array_equal(intensity,conjugate_intensity)

    recovered = []
    for phase in (-1.87,0.,2.19):
        first = np.real(np.exp(-1j*phase)*data)
        quarter_period_later = np.real(np.exp(-1j*(phase+np.pi/2))*data)
        z_read = np.linalg.lstsq(read,first+1j*quarter_period_later,rcond=None)[0]
        chirality = (-1j*np.cross(z_read.conj(),z_read)).real
        np.testing.assert_allclose(chirality,normal,atol=5e-15)
        recovered.append(float(np.linalg.norm(chirality-normal)))

    # The normalized overlap diagnostic changes sign under reversed phase,
    # while every intensity on the same 16-address face stays unchanged.
    reverse = (-1j*np.cross(z,z.conj())).real
    np.testing.assert_allclose(reverse,-normal,atol=1e-15)
    return {"opposite_handedness_intensity_difference": 0.,
            "quarter_period_reconstruction_max_error": max(recovered)}


def mode_registration(rows):
    """Recover a relative rotation if calibrated complex cross-data exist."""
    F = np.asarray(rows,float)
    angle = 0.51
    rotation = np.array([[np.cos(angle),-np.sin(angle),0.],
                         [np.sin(angle),np.cos(angle),0.],[0.,0.,1.]])
    coupling = 0.3*np.exp(0.71j)
    cross_response = coupling*F@rotation@F.T
    inverse_read = np.linalg.pinv(F)
    reconstructed = (inverse_read@cross_response@inverse_read.T)/coupling
    np.testing.assert_allclose(reconstructed,rotation,atol=2e-15)
    assert np.linalg.matrix_rank(cross_response) == 3
    return {"rotation_error_with_calibrated_coherent_response": float(np.max(abs(reconstructed-rotation))),
            "pilot_assumption": "Calibrated complex coupling and phase-resolved cross-response."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    rows, parts, ranks = exact_read()
    result = {"grades":ranks,"chirality":measure_chirality(parts[2]),"coherent_registration":mode_registration(parts[1])}
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
