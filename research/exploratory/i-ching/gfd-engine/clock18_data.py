"""Generate or compare the closure clock experiment data."""
from pathlib import Path
import json,sys
import numpy as np
import ticks18,work18,throat18,lapse18,motion18,gravity18,dualclock18,open18

def data():
    obj={}
    for module in (ticks18,work18,throat18,lapse18,motion18,gravity18,dualclock18,open18):
        obj[module.__name__[:-2]]=module.metadata()
        print('computed',module.__name__,flush=True)
    return obj

def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k,v in a.items():
            compare(v,b[k])
    elif isinstance(a,list):
        for v,w in zip(a,b,strict=True):
            compare(v,w)
    else:
        assert np.isclose(a,b,rtol=1e-5,atol=2e-10),(a,b)

if __name__=='__main__':
    obj=data()
    p=Path(__file__).with_name('clock18_data.js')
    prefix='const Clock18Data='
    if '--write' in sys.argv:
        p.write_text(prefix+json.dumps(obj,allow_nan=False)+"\nif(typeof module!=='undefined')module.exports=Clock18Data\n")
    compare(obj,json.loads(p.read_text().splitlines()[0][len(prefix):]))
    print('PASS closure clock data')
