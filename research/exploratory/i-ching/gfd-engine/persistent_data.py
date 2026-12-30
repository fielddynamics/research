"""Generate or compare the persistent closure experiment data."""
from pathlib import Path
import json,sys
import numpy as np
import cycles17,energy17, modes17, pattern17, probe17, scale17, vortex17, localized17, trapping17

def data():
    results={}
    for name,module in [('cycles',cycles17),('energy',energy17),('modes',modes17),('wave',pattern17),
                        ('probe',probe17),('scale',scale17),('vortex',vortex17),
                        ('local',localized17),('trap',trapping17)]:
        results[name]=module.metadata()
        print('Computed',name,flush=True)
    for v in results['vortex']['rows']:
        z=vortex17.carrier(v['mu'])
        v.update(x=z.real.tolist(),y=z.imag.tolist())
    return results

def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k,v in a.items():
            compare(v,b[k])
    elif isinstance(a,list):
        for v,w in zip(a,b,strict=True):
            compare(v,w)
    else:
        assert np.isclose(a,b,rtol=1e-5,atol=1e-9),(a,b)

if __name__=='__main__':
    obj=data()
    p=Path(__file__).with_name('persistent_data.js')
    prefix='const PersistentData='
    if '--write' in sys.argv:
        p.write_text(prefix+json.dumps(obj,allow_nan=False)+"\nif(typeof module!=='undefined')module.exports=PersistentData\n")
    compare(obj,json.loads(p.read_text().splitlines()[0][len(prefix):]))
    print('PASS persistent closure data')
