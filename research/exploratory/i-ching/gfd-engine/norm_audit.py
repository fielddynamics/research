"""Character, contact rank and first-order band response. See NORM_AUDIT.md."""
import json
import subprocess

import numpy as np
from scipy.linalg import eigh

from mass_audit import matrices, ROOT
from reference.gfd64.model import c, u, k, chi, contacts


def check():
    # Each six-bit address is ordered bottom first, high bit in each digit first.
    a = 4*(c >> 1) + 2*(u >> 1) + (k >> 1)
    b = 4*(c & 1) + 2*(u & 1) + (k & 1)
    assert np.array_equal(np.sort(8*a+b), np.arange(64))
    inv = np.argsort(8*a+b)
    eye = np.eye(64, dtype=int)
    r = eye[inv[8*b+(a ^ b)]]
    assert np.array_equal(r@r@r, eye)
    t = eye + r + r@r  # Three times the invariant projector.
    assert t.trace() == 66 and np.array_equal(t@chi, 3*chi)
    # Physical prefix projection P_j in (face,channel,subchannel) order.
    prev, grades = np.zeros_like(t), []
    for n in [1, 4, 16, 64]:
        width = 64//n
        h = np.kron(np.eye(n, dtype=int), np.ones((width, width), int))*n
        assert np.array_equal(h@t, t@h)
        grades.append(int(np.trace((h-prev)@t)//192))
        if n == 16:
            assert not np.any(h@chi)
        prev = h
    assert grades == [1, 1, 4, 16]
    dep = (a == 0) | (b == 0) | (a == b)
    common = dep.astype(int)+2*((a == 0) & (b == 0))
    parity = np.array([j.bit_count() % 2 for j in range(8)])
    w = 1-2*(parity[a[:, None] & b] ^ parity[b[:, None] & a])
    assert np.array_equal(w@common, 8*common)
    assert common@common == 30 and np.array_equal(t@common, 3*common)
    q = 10*t - np.outer(common, common)  # 30 times the contrast projector.
    assert np.array_equal(q@q, 30*q) and q.trace() == 630
    shell = np.diag(chi**2)
    assert np.array_equal(np.sort(contacts.ravel()), np.flatnonzero(chi))
    assert np.array_equal(shell@q, q@shell) and (shell@q).trace() == 240
    print('Physical grades', grades, 'shell rank', (shell@q).trace()//30)
    print('Axis  trace gate   trace plus   signed read   shell gate   shell plus')
    for j in range(1, 8):
        flip = ~dep & (a != j) & (b != j) & ((a ^ b) != j)
        s = eye[np.where(flip, inv[8*b+a], np.arange(64))]
        assert np.array_equal(s@s, eye) and np.array_equal(s@q, q@s)
        assert np.array_equal(s@shell, shell@s)
        assert np.array_equal(s@common, common)
        v = np.array([(q@s).trace(), (q@(eye+s)).trace(),
                      chi@s@chi, (q@shell@s).trace(), (q@shell@(eye+s)).trace()])
        den = np.array([30, 60, 24, 30, 60])
        expected = [13, 17, -1, 0, 4] if j == 7 else [13, 17, 0, 4, 6]
        assert np.array_equal(v, den*expected)
        print(j, *(v//den))
    return inv


def live():
    script = """
    const G=require('./engine'), C=require('./circulation'), M=require('./mass')
    const e=new G.Engine({seed:'transfer'}),sign=e.x.slice(64,128).map(v=>2*v)
    const grades=G.read64(sign,new Float64Array(64),0)
    const band=['resolved','uniform'].map(law=>{
      const q=M.ground(M.periodic(law)),s=q.u
      return [s[128]**2+s[260]**2,
        s.reduce((t,v,i)=>t+(i%132<128 && sign[i%132%64] ? v*v : 0),0)]
    })
    console.log(JSON.stringify({rows:C.pascal(),sign:[...sign],grades,band}))
    """
    return json.loads(subprocess.check_output(['node', '-e', script], cwd=ROOT))


def run():
    inv, js = check(), live()
    assert np.array_equal(inv, [r['tile'] for r in js['rows']])
    assert np.array_equal(chi, js['sign'])
    assert np.array_equal(chi[inv], [r['sign'] for r in js['rows']])
    assert np.array_equal(js['grades'], [0, 0, 0, 24])
    offsets = np.tile(np.r_[chi**2, chi**2, 0, 0, 0, 0], 2)
    origins = np.zeros(264)
    origins[[128, 260]] = 1
    for j, law in enumerate(['resolved', 'uniform']):
        h = matrices(law)(1, np.zeros(3)).real
        vals, vec = eigh(h)
        assert vals[1]-vals[0] > .5
        for name, mask, reference in zip(['scalar', 'shell'], [origins, offsets], js['band'][j]):
            expected = (vec[:, 0]**2) @ mask
            def energy(eps):
                return eigh(h+eps*np.diag(mask), eigvals_only=True, subset_by_index=[0, 0])[0]
            estimate = (energy(1e-4)-energy(-1e-4))/2e-4
            assert abs(expected-reference)<1e-11 and abs(expected-estimate)<1e-8
            assert expected > .03
            print(law, name, 'slope', expected, 'finite difference', estimate)


if __name__ == '__main__':
    run()
