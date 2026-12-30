"""Recompute all six tests, then cross-check them on the same 64 addresses."""
import json
import sys
from pathlib import Path
import numpy as np
from tree21 import chi, lattice, force
from state24 import state, POWER
from reference.gfd64.model import act, pairs, contacts
from clock24 import read
from law24 import measure

names = ('state', 'cost', 'law', 'lattice', 'clock', 'gravity')


def shared(d):
    # The oscillator and its X/Y/Z images give blind predictions for which
    # contact marks lie in each of two clock classes.
    omega, rotor = state()
    _, _, h, p = lattice(0)
    signed = np.sqrt(POWER/48)*np.r_[chi, chi, np.zeros(4)]
    assert np.array_equal(contacts, p[:12])
    shell = measure(signed, h, p)
    assert shell['transverse'] < 1e-13
    c = d['clock']
    assert c['power'] == d['state']['rows'][2]['power'] == POWER
    assert c['rows'][3]['floor'] > 400
    out = []
    for axis, perm in enumerate(([0,1,2,3], [0,2,3,1], [0,3,1,2]), 1):
        a = np.r_[np.tile(act(perm)@rotor[:64], 2), np.zeros(4)]
        np.testing.assert_allclose(force(a[:, None], h, p)[:, 0], omega*a, atol=1e-13)
        radius = np.sqrt(np.mean(abs(a[contacts])**2, axis=1))
        times = read(a)[0]
        ppm = 1e6*(1-np.asarray(c['vac'])/times)
        high = np.array([i^j == axis for i,j in pairs])
        assert np.array_equal(high, radius > np.mean(radius))
        assert np.ptp(radius[high]) < 1e-13 and np.ptp(radius[~high]) < 1e-13
        original = c['rows'][0]['ppm']
        np.testing.assert_allclose(ppm[1:], np.where(high, original[1], original[2]), atol=1e-6, rtol=0)
        assert abs(ppm[0]-original[0]) < 1e-6
        law = measure(a,h,p)
        mismatch = law['transverse']/np.hypot(law['mu'],law['transverse'])
        out.append(dict(ppm=ppm.tolist(), radius=radius.tolist(), law=law, mismatch=mismatch))
    return dict(axes=out, shell=shell, marks=[str(i)+str(j) for i,j in pairs])


def check(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k,v in a.items():
            check(v,b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):
            check(x,y)
    elif isinstance(a,(str,bool)) or a is None:
        assert a==b
    else:
        np.testing.assert_allclose(a,b,rtol=2e-7,atol=1e-8)


if __name__=='__main__':
    data={}
    for name in names:
        print('Checking',name,flush=True)
        data[name]=__import__(name+'24').metadata()
    data['shared']=shared(data)
    import capture24
    data['capture']=capture24.metadata()
    assert max(row['allAxes'] for row in data['capture']) < .08
    path=Path('team24_data.js')
    header='const TeamData24='
    raw=json.dumps(data,allow_nan=False,separators=(',',':'))
    if '--write' in sys.argv:
        path.write_text(header+raw+"\nif(typeof module!=='undefined')module.exports=TeamData24\n")
    else:
        check(json.loads(raw),json.loads(path.read_text().splitlines()[0][len(header):]))
    print('Passed six studies and three rotor axes.')
