"""Rebuild the loop and six independent Study 22 controls."""
from pathlib import Path
import json,sys
from importlib import import_module
from tree21_data import options
from square22 import MODES,scan
import numpy as np

def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:compare(a[k],b[k])
    elif isinstance(a,list) and a and isinstance(a[0],dict):
        for x,y in zip(a,b,strict=True):compare(x,y)
    elif isinstance(a,str):assert a==b
    else:np.testing.assert_allclose(a,b,atol=2e-10,rtol=5e-6)

def compact(x):
    if isinstance(x,dict):return {k:compact(v) for k,v in x.items()}
    if isinstance(x,list):return [compact(y) for y in x]
    return round(x,14) if isinstance(x,float) else x

if __name__=='__main__':
    args=options()
    obj={}
    for k in [*MODES,'onset22','ports22','receiver22','clock22','ablation22','gravity22']:
        if args.from_runs:q=json.loads((args.from_runs/(k+'.json')).read_text())
        else:q=scan(k) if k in MODES else import_module(k).metadata()
        obj[k.removesuffix('22')]=q
        print('computed',k,flush=True)
    p=Path(__file__).with_suffix('.js')
    prefix='const SquareData22='
    if args.write:
        p.write_text(prefix+json.dumps(compact(obj),allow_nan=False,separators=(',',':'))+"\nif(typeof module!=='undefined')module.exports=SquareData22\n")
    compare(obj,json.loads(p.read_text().splitlines()[0][len(prefix):]))
    print('PASS square data')
