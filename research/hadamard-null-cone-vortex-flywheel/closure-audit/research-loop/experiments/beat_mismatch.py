"""Test the averaged mismatch energy of two directional time-face intensity beats."""

import argparse
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
import stage_vii as native
from internal_beat import address_map, exact_grades, singlet_pilot


def read_data():
    grade = exact_grades()[2]
    sites = address_map(0)
    x = native.X/np.sqrt(native.X@native.G@native.X)
    F = grade@sites@np.column_stack([native.embed(e)@x for e in np.eye(3)]).real
    reference = grade@sites@singlet_pilot()[0]
    metric = F.T@np.diag(reference**2)@F
    strength = np.trace(metric)/3
    np.testing.assert_allclose(metric,strength*np.eye(3),atol=1e-16)
    assert strength>0 and np.linalg.matrix_rank(F)==3
    return F,reference,strength


def mismatch(state,F,reference):
    a,b = (F@z for z in state.reshape(2,3))
    return np.sum((abs(a)**2-abs(b)**2)**2+2*reference**2*abs(a-b)**2).real


def rhs(state,F,strength,quartic):
    z_A,z_B = state.reshape(2,3)
    relative = 2*strength*(z_A-z_B)
    if quartic:
        a,b = F@z_A,F@z_B
        contrast = abs(a)**2-abs(b)**2
        return -1j*np.r_[relative+2*F.T@(contrast*a),-relative-2*F.T@(contrast*b)]
    return -1j*np.r_[relative,-relative]


def gram(state):
    X = state.reshape(2,3)
    return X.conj().T@X


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    F,reference,strength = read_data()
    starting = np.r_[[1.,1j,0.],[0.,1.,1j]]/2
    a,b = [F@z for z in starting.reshape(2,3)]
    phases = np.exp(-1j*np.arange(8)*np.pi/4)
    full = [np.sum((abs(reference+a*p)**2-abs(reference+b*p)**2)**2) for p in phases]
    np.testing.assert_allclose(np.mean(full),mismatch(starting,F,reference),atol=1e-15)

    # The averaged mismatch is a candidate vertex energy. These runs test
    # what it can do; they do not assert that the native action contains it.
    runs = []
    for quartic in (False,True):
        times = np.linspace(0,200,401)
        fn = lambda _,state:rhs(state,F,strength,quartic)
        trajectory = solve_ivp(fn,(0.,times[-1]),starting,t_eval=times,rtol=1e-10,atol=1e-12,method="DOP853")
        assert trajectory.success
        Grams = np.array([gram(state) for state in trajectory.y.T])
        outside = np.linalg.eigvalsh(Grams)[:,:2].sum(axis=1)
        norm_error = max(abs(np.sum(abs(trajectory.y)**2,axis=0)-1))
        assert norm_error<2e-9
        if quartic:
            conserved = [mismatch(state,F,reference) for state in trajectory.y.T]
        else:
            conserved = [2*strength*np.linalg.norm(state[:3]-state[3:])**2 for state in trajectory.y.T]
        energy_error = max(abs(np.array(conserved)-conserved[0]))
        assert energy_error<1e-10
        runs.append({"quartic_intensity_contrast_included":quartic,
                     "minimum_occupation_outside_one_orientation":float(outside.min()),
                     "maximum_occupation_outside_one_orientation":float(outside.max()),
                     "maximum_spatial_gram_drift":float(np.max(abs(Grams-Grams[0]))),
                     "maximum_norm_error":float(norm_error),"maximum_energy_error":float(energy_error)})
    assert runs[0]["maximum_spatial_gram_drift"]<1e-8
    assert runs[1]["maximum_spatial_gram_drift"]>0.01
    output = {"coherent_mismatch_stiffness":float(2*strength),"runs":runs}
    args.output.write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps(output,indent=2))
