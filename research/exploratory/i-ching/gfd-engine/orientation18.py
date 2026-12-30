"""Phase-averaged signed projections beside the stationary source."""
import json,sys
from pathlib import Path
import numpy as np
from lapse18 import _run,nonlinear
from reference.gfd64.model import pairs,act
from localized17 import tangent,localized

def symmetry():
    # These two reflections generate the group fixing port 0.
    xyz,_,h,_,z=localized(2,48.)
    a,b,_=tangent(2,48.)
    ids={tuple(x):i for i,x in enumerate(xyz)}
    for swap in [[0,2,1,3],[0,1,3,2]]:
        coord=np.array(swap[1:])-1
        sites=np.array([ids[tuple(x[coord])] for x in xyz])
        assert sites[0]==0 and sites[1]==1
        tiles=act(swap).argmax(axis=1)
        local=np.r_[tiles,tiles+64,128,129+coord]
        perm=(132*sites[:,None]+local).ravel()
        assert np.max(abs(z[perm]+z))<1e-12
        for op in (h,a,b):
            assert abs(op[perm,:][:,perm]-op).max()<1e-11
    print('PASS port stabilizer on the source and both quadrature operators')


def measure(i,depth=2,rtol=3e-11):
    flips=() if i<0 else (i,)
    record=_run(depth=depth,rtol=rtol,sites=(1,),flips=flips,incoherent=True)[0]
    return dict(pair='none' if i<0 else ','.join(map(str,pairs[i])),**record)

def audit():
    symmetry()
    rows=[measure(i) for i in range(-1,12)]
    groups=[(0,1,2),(3,6,9),(4,5,7,8,10,11)]
    assert np.ptp([row['vac'] for row in rows[1:]])<2e-8
    for group in groups:
        ppm=[rows[i+1]['ppm'] for i in group]
        assert np.ptp(ppm)<1e-5
        print('Matched pairs',group,ppm,flush=True)
    for i in [-1,0,3,4]:
        base=rows[i+1]
        delta=nonlinear(base,1e-5,flip=i,incoherent=True)
        print('JS phase-averaged peak time error',i,delta,flush=True)
        assert abs(delta)<5e-7
        assert abs(measure(i,rtol=3e-12)['ppm']-base['ppm'])<.001
        larger=measure(i,depth=3)
        print(base,larger,flush=True)
        assert abs(larger['ppm']-base['ppm'])<1.
    assert rows[1]['ppm']<0<rows[4]['ppm']
    p=Path(__file__).with_name('orientation18.js')
    prefix='const Orientation18='
    if '--write' in sys.argv:
        p.write_text(prefix+json.dumps(rows,allow_nan=False)+'\n')
    saved=json.loads(p.read_text()[len(prefix):])
    for x,y in zip(rows,saved,strict=True):
        assert x['pair']==y['pair']
        for k in ['vac','vacPower','time','power','ppm']:
            assert np.isclose(x[k],y[k],rtol=1e-6,atol=1e-10)
    print('PASS opposite rate shifts after averaging over phase')

if __name__=='__main__':
    audit()
