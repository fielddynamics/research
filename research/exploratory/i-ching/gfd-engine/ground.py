"""Independent energy certificate for one native fine cell. See GROUND.md."""
from pathlib import Path
import json
import subprocess

import numpy as np

from reference.gfd64.model import full, f, c, u, chi, contacts


H = full()
# Equality classes identified independently on each register, then tied.
classes = np.select([f == c, f == u, c == u], [(f != u).astype(int), 2, 3], 4)
P = np.eye(6, dtype=int)[np.r_[classes, classes, 5]]
P = np.vstack([P, np.zeros((3, 6), dtype=int)])
size = P.sum(axis=0)
D = np.diag(P[:, 4])
B = P / np.sqrt(size)
K = B.T @ H @ B
PAIRS = np.vstack([contacts, 64 + contacts])


def negative_count(matrix):
    """Exact inertia using signs of consecutive nonzero leading minors."""
    assert np.array_equal(matrix, matrix.astype(int))
    m = matrix.astype(int).tolist()
    prev, count = 1, 0
    for i in range(len(m)):
        pivot = m[i][i]
        assert pivot
        count += int(pivot * prev < 0)
        for j in range(i+1, len(m)):
            for k in range(j, len(m)):
                v, rem = divmod(pivot*m[j][k] - m[i][j]*m[i][k], prev)
                assert rem == 0
                m[j][k] = v
        prev = pivot
    return count


def certificate():
    assert np.array_equal(size, [8, 24, 24, 24, 48, 1])
    assert np.array_equal(P[:, 4].nonzero()[0], np.sort(PAIRS.ravel()))
    assert np.all(chi[contacts].sum(axis=1) == 0)
    quotient, rem = np.divmod(P.T @ (2*H) @ P, size[:, None])
    assert np.all(rem == 0) and np.array_equal(2*H @ P, P @ quotient)
    assert negative_count(2*H + 18*np.eye(132)) == 1
    assert negative_count(100*H + 927*np.eye(132)) == 0
    trial = P @ [46, 148, 15, 3, 92, 218]
    assert trial @ trial == 1002036
    assert trial @ (8*H + 5*D) @ trial == -72161408
    assert -72161408 < -72 * 1002036
    for sign, value in ((1, 1), (-1, 5)):
        signed = np.r_[chi, sign*chi, 0, 0, 0, 0]
        assert np.array_equal(H @ signed, value*signed)


def barrier(r):
    return -np.log1p(-r) - r - r*r/2


def ground(q, g):
    """Return a representative, energy and frequency for 0<q<=6, 0<=g<=2."""
    if not (0 < q <= 6 and 0 <= g <= 2):
        raise ValueError("Outside the certified parameter range")
    lo, hi = 0., 5/8
    for _ in range(55):
        d = (lo+hi)/2 if g else 0.
        shifted = K.copy()
        shifted[4, 4] += d
        values, vectors = np.linalg.eigh(shifted)
        z = np.sqrt(q) * B @ vectors[:, 0]
        if z[128] < 0:
            z = -z
        r = z[6]
        if d < g*r/(1-r):
            lo = d
        else:
            hi = d
        if not g:
            break
    energy = values[0]*q - 48*d*r*r + 96*g*barrier(r)
    assert abs(d-g*r/(1-r)) < 1e-13
    assert np.linalg.norm((H+d*D) @ z - values[0]*z) < 1e-12
    assert abs(z@z-q) < 1e-12
    assert np.allclose(z[PAIRS], r)
    return z, energy, values[0]


def verify():
    certificate()
    cases = []
    for q in (1, 6):
        for g in (0, .25, 1, 1.5, 2):
            z, energy, frequency = ground(q, g)
            signed_floor = q + 96*g*barrier(np.sqrt(q/48))
            transfer = 3*q + 48*g*barrier(np.sqrt(q/24))
            assert energy < signed_floor < transfer
            print(f'q={q} g={g:g} E={energy:.10f} frequency={frequency:.10f} '
                  f'r={z[6]:.10f} signed floor={signed_floor:.10f}')
            cases.append(dict(q=q, g=g, z=z.tolist(), energy=energy, frequency=frequency))
    # Compare against the native graph and the actual integrator.
    subprocess.run(['node', '-e', """
    const {Engine} = require('./engine.js')
    const assert = require('node:assert/strict')
    for(const {q,g,z,energy,frequency} of JSON.parse(require('fs').readFileSync(0,'utf8'))){
      const e = new Engine({g})
      e.x.set(z)
      e.y.fill(0)
      for(const time of [0, .37]){
        e.step(time)
        const m = e.measure()
        assert(Math.abs(m.energy-energy)<1e-10 && Math.abs(m.norm-q)<1e-11)
        assert(m.signed<1e-20)
        const a = Math.cos(time*frequency), b = -Math.sin(time*frequency)
        const error = Math.hypot(...z.map((v,i)=>Math.hypot(e.x[i]-a*v,e.y[i]-b*v)))
        assert(error<1e-10)
      }
    }
    """], input=json.dumps(cases), text=True, check=True, cwd=Path(__file__).parent)


if __name__ == '__main__':
    verify()
