"""Independent integration of weak-probe fields and their vacuum controls."""
from pathlib import Path
import json, sys
import numpy as np
from tangent33 import test, times
root=Path(__file__).parent/'data34'
modes=[0,1,-1]
def orbit(m):
    z=np.zeros(64,complex)
    z[[6,13,11]]=np.exp(2j*np.pi*m*np.arange(3)/3)/np.sqrt(3)
    return z
def experiment(n,sectors=False,h=.002):
    probes=np.array([orbit(m) for m in modes]) if sectors else None
    runs=[test(n,source=.75*orbit(m),probes=probes,h=h) for m in modes]
    a=np.array([r['acc'] for r in runs])
    even=(a[1]+a[2])/2-a[0]
    odd=(a[1]-a[2])/2
    rec=dict(count=n,probes='phase' if sectors else 'tile',h=h,acc=a.tolist(),
             even=even.tolist(),odd=odd.tolist(),drift=max(r['drift'] for r in runs),
             vacuumMismatch=max(r['matchedVacuumError'] for r in runs))
    print(n,rec['probes'],'h',h,'t=1',a[:,:,1],'even',even[:,1], 't=2',even[:,3],flush=True)
    return rec

if __name__=='__main__':
    data=dict(times=times.tolist(),modes=modes,runs=[])
    for n in (5,17):
        for sectors in (False,True):
            data['runs'].append(experiment(n,sectors))
    for i in (0,1):
        fine=experiment(5,bool(i),.001)
        err=float(np.max(abs(np.array(fine['acc'])-data['runs'][i]['acc'])))
        print('stencil',i,err)
        assert err<1e-6
        data['runs'][i]['stepDifference']=err
    path=root/'gravity.json'
    if '--write' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
    saved=json.loads(path.read_text())
    for i,r in enumerate(data['runs']):
        np.testing.assert_allclose(r['acc'],saved['runs'][i]['acc'],rtol=1e-5,atol=2e-9)
    if (root/'force.json').exists():
        raw=json.loads((root/'force.json').read_text())
        js=np.array([[a['acc'] for a in row['rows']] for row in raw['runs']]).reshape(3,3,4)
        err=np.max(abs(js-data['runs'][0]['acc']))
        print('max error against Node',err)
        assert err<1e-6
