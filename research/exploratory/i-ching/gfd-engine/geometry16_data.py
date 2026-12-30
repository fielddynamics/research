"""Regenerate or compare the full nonlinear and three-dimensional response scans."""
from pathlib import Path
import json, sys
import numpy as np
from acoustic_geometry import release
from metric16 import metadata as clocks
from equalize16 import metadata as equal
from invariant16 import metadata as current
from spatial_kernel import metadata as spatial


def data():
    return dict(clocks=clocks(),equal=equal(),current=current(),
                release=release(6,16,.06,True),spatial=spatial())


def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k,v in a.items(): compare(v,b[k])
    elif isinstance(a,list):
        for v,w in zip(a,b,strict=True): compare(v,w)
    else:
        assert np.isclose(a,b,rtol=2e-6,atol=2e-11),(a,b)


if __name__=='__main__':
    obj=data()
    p=Path(__file__).with_name('geometry16_data.js')
    prefix='const Geometry16Data='
    if '--write' in sys.argv:
        p.write_text(prefix+json.dumps(obj,allow_nan=False)+"\nif(typeof module!=='undefined')module.exports=Geometry16Data\n")
    compare(obj,json.loads(p.read_text().splitlines()[0][len(prefix):]))
    print('PASS acoustic nonlinear release, clocks, repeated transmission, currents and real-space response')
