"""One oscillator, two preparations, and the recursive four-leaf control."""
from pathlib import Path
import sys
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from oscillator23 import G, BASE, V, CIRC, lift
from state24 import POWER, state
from tree21 import run, lattice, force, budgets
from gravity22 import RING

T = np.arange(241)/20


def observe(x, a, norm):
    v = x[:, RING]
    tile = x[:, :128].reshape(-1, 32, 4)
    return dict(root=np.sum(abs(x)**2, axis=1)/norm,
                detail=np.sum(abs(tile-tile.mean(axis=2, keepdims=True))**2, axis=(1, 2))/norm,
                same=abs(x@a.conj())**2/(POWER*norm),
                reverse=abs(x@a)**2/(POWER*norm),
                current=4*(v.conj()*np.roll(v, -1, axis=1)).imag.sum(axis=1)/norm)


def experiment(initial, a, depth):
    _, _, h, pairs = lattice(depth)
    y = np.zeros(h.shape[0], complex)
    y[:132] = initial
    sol = solve_ivp(lambda _, z: -1j*force(z[:, None], h, pairs)[:, 0], (0, T[-1]), y,
                    method='DOP853', t_eval=T, rtol=2e-11, atol=2e-14)
    assert sol.success
    power, en, _ = budgets(sol.y, h, pairs)
    assert np.max(abs(power-POWER)) < 2e-9 and np.ptp(en) < 1e-8
    return dict(energy=en[0], **observe(sol.y[:132].T, a, POWER))


def metadata():
    frequency, a = state()
    u = lift(eigh(G@(BASE+V), G)[1][:, 0]*np.sqrt(POWER), CIRC)
    assert abs(a@a) < 1e-14
    data = dict(t=T, power=POWER, frequency=frequency)
    for key, z in [('resolved', a), ('uniform', u), ('mirror', a.conj())]:
        data[key] = dict(x=z.real, y=z.imag, **experiment(z, a, 0))
    for depth, key in [(1, 'star'), (2, 'tree')]:
        data[key] = experiment(a, a, depth)
    assert np.min(data['resolved']['same']) > 1-1e-8
    np.testing.assert_allclose(data['resolved']['current'], -data['mirror']['current'], atol=1e-9)
    t, z = run(words=range(16))
    np.testing.assert_allclose(t, T)
    data['words'] = [observe(row, a, 6.) for row in z[:, 0].transpose(2, 0, 1)]
    for w in data['words']:
        assert np.all(w['same']+w['reverse'] <= w['root']+1e-12)
    return data


if __name__ == '__main__':
    out = Path('child24_data.js')
    header = 'const ChildData24='
    js = json.dumps(metadata(), default=lambda a: a.tolist(), allow_nan=False, separators=(',', ':'))
    if '--write' in sys.argv:
        out.write_text(header+js+"\nif(typeof module!=='undefined')module.exports=ChildData24\n")
    else:
        def check(x, y):
            if isinstance(x, dict):
                assert x.keys() == y.keys()
                for k in x:
                    check(x[k], y[k])
            elif isinstance(x, list) and isinstance(x[0], dict):
                assert len(x) == len(y)
                for i, j in zip(x, y):
                    check(i, j)
            else:
                np.testing.assert_allclose(x, y, atol=2e-8, rtol=1e-8)
        check(json.loads(js), json.loads(out.read_text().splitlines()[0][len(header):]))
    print('Checked isolated, five-cell, 17-cell and 16 signed inputs.')
