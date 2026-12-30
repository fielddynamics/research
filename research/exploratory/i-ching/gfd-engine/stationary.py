"""Real-time action and geometric phase audit on the native resolved cell."""
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.integrate import simpson

from reference.gfd64.model import full, chi, f, c, u, contacts

H = full()
PAIRS = np.vstack((contacts, contacts + 64))


def modes():
    h = (f == c) * (1 + 2 * (f == u))
    cols = np.zeros((132, 3), int)
    cols[:64] = np.column_stack((chi, chi, h))
    cols[64:128] = cols[:64] * [1, -1, -1]
    assert np.array_equal(2 * H @ cols, 2 * cols * [1, 5, 2])
    assert np.array_equal(cols.T @ cols, np.diag([48, 48, 96]))
    assert not cols[PAIRS, 2].any()
    return cols / np.linalg.norm(cols, axis=0)


def action_density(z, g):
    r = np.sqrt(np.mean(abs(z[..., PAIRS])**2, axis=-1))
    assert np.all(r < 1)
    F = -np.log1p(-r) - r - r**2 / 2
    grad = z @ H.T
    grad[..., PAIRS] += (g * r / (1 - r))[..., None] * z[..., PAIRS]
    density = g * np.sum(2 * r**3 / (1 - r) - 4 * F, axis=-1)
    return grad, density


def saddle():
    """Test off-shell fixed endpoint paths directly with the 132 by 132 H."""
    even, odd, base = modes().T
    assert action_density(base, 1)[1] == 0
    T, eps, P = 1.3, 0.2, 6
    t = np.linspace(0, T, 2049)
    a = eps * np.sin(np.pi*t/T)**2
    for m in (-1, 0, 1):
        w = a * np.exp(2j*np.pi*m*t/T)
        b = np.sqrt(1 - abs(w)**2)
        z = np.sqrt(P/2) * (np.outer((b+w)*np.exp(-1j*t), even)
                          + np.outer((b-w)*np.exp(-5j*t), odd))
        assert np.max(abs(np.sum(abs(z)**2, axis=1)-P)) < 1e-12
        dz = np.gradient(z, t, axis=0, edge_order=2)
        E = np.sum((z.conj() * (z @ H.T)).real, axis=1)
        L = -np.sum((z.conj()*dz).imag, axis=1) - E
        assert abs(simpson(L, x=t) + 3*np.pi*m*P*eps**2/4) < 1e-4


def live(g):
    data = subprocess.check_output(['node', '-e', """
const {Engine} = require('./engine')
const config = {seed:'transfer',g:Number(process.argv[1])}
const T = require('./native_flow').events(config,3,.05)[2].time
const e = new Engine(config), samples = []
for(let j=0;j<=512;j++){
  if(j) e.step(T/512)
  samples.push([[...e.x],[...e.y],e.measure().energy])
}
console.log(JSON.stringify({T,samples}))
""", str(g)], cwd=Path(__file__).parent)
    out = json.loads(data)
    T = out['T']
    dt = T / 512
    z = np.array([np.array(x) + 1j*np.array(y) for x,y,_ in out['samples']])
    E = np.array([v for _,_,v in out['samples']])
    P = np.vdot(z[0], z[0]).real
    assert abs(abs(np.vdot(z[0], z[-1])) / P - 1) < 1e-11
    grad, L = action_density(z, g)
    # Compare against the solver's motion via fourth-order central differences.
    dz = (z[:-4] - 8*z[1:-3] + 8*z[3:-1] - z[4:]) / (12*dt)
    assert np.max(abs(1j*dz - grad[2:-2])) < 7e-7
    kinetic = np.sum((z.conj() * grad).real, axis=1)
    assert np.max(abs(kinetic - E - L)) < 1e-10
    S = simpson(L, dx=dt)
    assert abs(S - simpson(L[::2], dx=2*dt)) < 1e-6
    phase = np.angle(np.vdot(z[0], z[-1])) + simpson(kinetic, dx=dt)/P
    # Independent geometric phase via cyclic overlaps, invariant to sample phases.
    def polygon(path):
        return -np.sum(np.angle(np.sum(path.conj()*np.roll(path,-1,axis=0),axis=1)))
    approx = (4*polygon(z) - polygon(z[::2])) / 3
    assert abs(np.exp(1j*phase) - np.exp(1j*approx)) < 1e-7
    print(f'g={g}  P={P:g}  T={T:.10f}  S={S:.9f}  phase={phase % (2*np.pi):.9f}')
    return S, np.exp(1j * phase)


if __name__ == '__main__':
    saddle()
    S, phase = live(0)
    assert S == 0 and abs(phase + 1) < 1e-10
    S, phase = live(1)
    assert S > 0 and abs(phase + 1) > 0.01
