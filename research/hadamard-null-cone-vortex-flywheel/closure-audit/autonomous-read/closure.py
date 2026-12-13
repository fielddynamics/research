"""One-preparation read experiment for the 33-site Stage VII model."""
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import stage_vii as model


def chamber(side):
    return ([model.outer[side, i, j] for i in range(4) for j in range(4) if i != j]
            + [model.inner[side, i] for i in range(4)])


A, B = chamber(0), chamber(1)
LOCAL = A + [model.O]
C = model.V[np.ix_(A, B)]
HA = model.H0[np.ix_(A, LOCAL)]
HB = model.H0[np.ix_(B, B)]
PROBE = np.linalg.solve(C.T, np.eye(16)[12])
with (HERE.parent/'graded-inventory'/'coordinates.csv').open() as f:
    TABLE = list(csv.DictReader(f))


def setup():
    """Read the actual graded-inventory slots and Walsh orbits."""
    L = np.ones((22, 64), dtype=int)
    E = np.zeros((32, 22), dtype=int)
    E[12, 0] = 1
    T = np.zeros((22, 22), dtype=int)
    T[0, 0] = 1
    keys = [(r['trigram'], int(r['phase'])) for r in TABLE]
    for k, row in enumerate(TABLE, 1):
        slot = row['example_slot']
        i, j = map(int, slot[3:-1].split(','))
        pos = B.index(model.outer[1, i, j]) + 16*int(slot.startswith('Im'))
        E[pos, k] = 1
        n, phase = keys[k-1]
        T[1+keys.index((n, (phase+1)%3)), k] = 1
        masks = [int(b+a, 2) for a, b in
                 (pair.split('/') for pair in row['orbit'].split())]
        L[k] = [sum((-1)**((v&m).bit_count()) for m in masks) for v in range(64)]
    return L, E, T


LEDGER, CODE, TURN = setup()
VISIBLE = [0] + [k for k, r in enumerate(TABLE, 1) if int(r['origin_kept'])]
HIDDEN = [i for i in range(22) if i not in VISIBLE]
# Real coordinates ordered Re then Im. Project on the receiver side.
READ = CODE[:, VISIBLE].T @ np.kron(np.eye(2), np.linalg.inv(C))
J = np.kron([[0, 1], [-1, 0]], HB)
K = CODE[:, VISIBLE].T @ J @ CODE
D = K[:, HIDDEN]
LEFT = np.linalg.solve(D.T@D, D.T)


def real_vector(z):
    return np.r_[z.real, z.imag]


def prepare(record):
    state = np.zeros(33, complex)
    v = CODE @ record
    state[B] = v[:16] + 1j*v[16:]
    state[A] = PROBE
    return state


def observe(local, velocity):
    """Only the 16 TetA slots, their velocities and the shared centre."""
    return READ @ real_vector(1j*velocity[:16] - HA@local)


def decode(y, slope):
    """Recover the initial 22-vector from the 18 readouts and their slopes."""
    w = y[0]
    if w <= 0:
        raise ValueError('Need positive initial inventory and the calibrated probe')
    # w = 2*total**2/(CHI+total) for Stage VII gain parameter one.
    total = (w + np.sqrt(w*w + 8*model.CHI*w))/4
    record = np.zeros(22)
    ratio = y/w
    record[VISIBLE] = total*ratio
    # Differentiate y/y[0] to eliminate the unknown gain derivative.
    # The initial drive C.T @ PROBE = e12 acts on an unused imaginary slot.
    known = K @ record
    velocity = total*(slope - ratio*slope[0])/w + ratio*known[0]
    record[HIDDEN] = LEFT @ (velocity - known)
    return record


def analytic_read(state):
    """Independent derivative reference via the native vector field's Jacobian."""
    v = model.rhs(state)
    u = np.vdot(state, model.V@state).real/2
    du = np.vdot(v, model.V@state).real
    dg = 2*model.CHI*du/(model.CHI+abs(u))**2
    acc = -1j*((model.H0+model.gain(u)*model.V)@v + dg*(model.V@state))
    return observe(state[LOCAL], v[A]), observe(v[LOCAL], acc[A])


def slope3(samples, h):
    return (-3*samples[0] + 4*samples[1] - samples[2])/(2*h)


def from_local_positions(samples, h):
    """Only three snapshots of complex TetA + centre, no simulator velocities."""
    vel = slope3(samples, h)
    acc = (samples[2]-2*samples[1]+samples[0])/h**2
    return decode(observe(samples[0], vel), observe(vel, acc))


def evolve(state, times, rtol=1e-11):
    sol = solve_ivp(lambda t, x: model.rhs(x), (0, times[-1]), state,
                    method='DOP853', t_eval=times, rtol=rtol, atol=rtol*1e-2)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y.T


def cases():
    for i in HIDDEN:
        yield f'collision_{i}', (LEDGER[i]+1)//4
    yield 'full', np.ones(64, int)
    for i, b in enumerate(np.eye(64, dtype=int)):
        yield f'single_{i:02d}', b
    for i, b in enumerate(np.random.default_rng(2107).integers(0, 2, (128, 64))):
        yield f'random_{i:03d}', b


def from_five_positions(samples, h):
    """Exploratory control using higher order forward differences."""
    vel = np.array([-25,48,-36,16,-3])@samples/(12*h)
    acc = np.array([35,-104,114,-56,11])@samples/(12*h*h)
    return decode(observe(samples[0], vel), observe(vel, acc))


def correct_three(samples, h, iterations=2):
    """Model-based finite-step correction. Trial simulations are offline only."""
    measured = from_local_positions(samples, h)
    estimate = measured.copy()
    for _ in range(iterations):
        trial = evolve(prepare(estimate), [0, h, 2*h])
        predicted = from_local_positions(trial[:,LOCAL], h)
        estimate += measured - predicted
    return estimate
