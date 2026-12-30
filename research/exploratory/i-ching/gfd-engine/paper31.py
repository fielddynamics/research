"""Paper IV conditional mass calculation and native read audit. All units SI
except H, which is specified in km/s/Mpc. No mass input to the reverse route.
"""
import json
from math import isclose, isfinite, pi, sqrt
import numpy as np
from reference.gfd64.model import full, chi, f, c as channel

# Paper IV validation script, constants block and H observations table.
K = 4
LIGHT = 299792458.
G = 6.67430e-11
CHARGE = 1.602176634e-19
EPS = 8.8541878188e-12
MPC = 149597870700 * (648000 / pi) * 1e6
FRAME = sqrt(K / pi)
EM = CHARGE**2 / (4 * pi * EPS * LIGHT**2)  # mass times radius (kg m)
H_TABLE = {'Planck': 67.4, 'BAO': 68., 'GW170817': 70., 'TRGB': 72.5,
           'SH0ES': 73., 'Masers': 73.9}
CODATA = 9.1093837139e-31  # comparison only, except explicit inversions


def reverse(H, gain=K**2, frame=FRAME):
    if not all(isfinite(x) and x > 0 for x in (H, gain, frame)):
        raise ValueError('Expected positive finite H, boundary gain and frame factor')
    a0 = LIGHT * (1000 * H / MPC) * frame / (2 * pi)
    radius = (gain * G * EM / a0)**(1/3)
    mass = EM / radius
    # Cross-check the two-equation route against the published cubic.
    cubic = (1000 * H / MPC) * CHARGE**4 * frame / (
        2 * pi * gain * G * (4 * pi * EPS)**2 * LIGHT**3)
    assert isclose(mass**3, cubic, rel_tol=3e-14)
    return dict(H=H, gain=gain, frame=frame, a0=a0, radiusM=radius, massKg=mass)


def forward(mass, gain=K**2, frame=FRAME):
    a0 = gain * G * mass / (EM / mass)**2
    return a0 * 2 * pi * MPC / (1000 * LIGHT * frame)


def read_audit():
    # Surface -> scalar and vector Origin force, native Hamiltonian.
    W = full()[128:, :128]
    active = np.tile(f == channel, 2)
    assert np.array_equal((W != 0).any(axis=0), active)
    for block in (W[:, :64], W[:, 64:]):
        assert np.array_equal(block @ block.T, 4 * np.eye(4))
        assert np.array_equal(block @ chi, np.zeros(4))
    assert np.array_equal(W @ W.T, 8 * np.eye(4))
    # At initially empty Origin, this determines the t² power coefficient.
    # Two unit-power states that differ only by one relative sign.
    plus, minus = [np.zeros(128) for _ in range(2)]
    plus[:2] = [1, 1]
    minus[:2] = [1, -1]
    def coefficient(x):
        return float((W @ x) @ (W @ x) / (x @ x))
    same, opposite = coefficient(plus), coefficient(minus)
    assert (same, opposite) == (2., 0.)
    assert coefficient(W[0]) == 8.
    return dict(addressesPerFace=int(sum(f == 0)), baseTiles=int(active.sum()),
                rank=int(np.linalg.matrix_rank(W)), maxInitialPowerCoefficient=8.,
                equalPhase=same, oppositePhase=opposite)


def metadata():
    rows = {name: reverse(H) for name, H in H_TABLE.items()}
    for r in rows.values():
        r['errorPct'] = 100 * (r['massKg'] / CODATA - 1)
        assert isclose(forward(r['massKg']), r['H'], rel_tol=3e-14)
    gw = rows['GW170817']
    bracket = [reverse(H)['massKg'] for H in (58., 82.)]
    exact = forward(CODATA)
    no_frame = forward(CODATA, frame=1.)
    required = K**2 * gw['H'] / exact
    assert isclose(reverse(gw['H'], gain=required)['massKg'], CODATA, rel_tol=1e-14)
    assert 58 < exact < no_frame < 82
    assert bracket[0] < CODATA < bracket[1]
    assert isclose(gw['massKg'], 9.1002450214225e-31, rel_tol=2e-13)
    assert isclose(gw['errorPct'], -.10032174255, abs_tol=2e-10)
    return dict(codataKg=CODATA, measurements=rows, massIntervalKg=bracket,
                requiredGain=required, matchingH=exact, matchingHNoFrame=no_frame,
                noFrame=reverse(70., frame=1.), read=read_audit())


if __name__ == '__main__':
    print(json.dumps(metadata(), indent=2, allow_nan=False))
