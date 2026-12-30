"""Save or check the independent stability and wave-packet scans for the viewer."""
import json
import sys
from pathlib import Path
import numpy as np
from metric_test import tensor
from wide_packet import metadata
from gravity_units import metadata as calibrated

def run(write=False):
    stability=[]
    for a in (0.,.05,.10,.15,.20,.25,.30,.35,.40):
        E,D,omega=tensor(a)
        stability.append(dict(a=a,lab=E,curvature=D[0,0],growth=max(omega.imag)))
    data={'wide':metadata(),'stability':stability,'units':calibrated()}
    prefix='const CollectiveData='
    target=Path(__file__).with_name('collective_data.js')
    if write:
        target.write_text(prefix+json.dumps(data,allow_nan=False)+"\nif(typeof module!=='undefined')module.exports=CollectiveData\n")
    old=json.loads(target.read_text().splitlines()[0][len(prefix):])
    def compare(a,b,key=None):
        if isinstance(a,dict):
            assert a.keys()==b.keys()
            for k,v in a.items(): compare(v,b[k],k)
        elif isinstance(a,list):
            for x,y in zip(a,b,strict=True): compare(x,y,key)
        elif isinstance(a,str):
            assert a==b
        else:
            absolute=0 if key in ('volume','shape','smallest') else 1e-10
            assert np.isclose(a,b,rtol=1e-7,atol=absolute),(a,b)
    compare(data,old)
    print('PASS 9 signed backgrounds, 3 bands at 5 widths, and two calibrated volume reads')
if __name__=='__main__':
    run('--write' in sys.argv)
