"""Regenerate the four-leaf traces and compare with the offline dashboard."""
import argparse,json
from pathlib import Path
import numpy as np
from tree_scan21 import scan

CASES=('native','phase','large','larger','linear','even','odd')

def freeze(name,obj,write):
    path=Path(__file__).with_name(name.lower().replace('data21','21_data')+'.js')
    prefix='const '+name+'='
    def compact(x):
        if isinstance(x,dict):return {k:compact(v) for k,v in x.items()}
        if isinstance(x,list):return [compact(y) for y in x]
        return round(x,12) if isinstance(x,float) else x
    def compare(a,b):
        if isinstance(a,dict):
            assert a.keys()==b.keys()
            for k in a:compare(a[k],b[k])
        elif isinstance(a,list) and a and isinstance(a[0],dict):
            for x,y in zip(a,b,strict=True):compare(x,y)
        elif isinstance(a,(str,bool)) or a is None:assert a==b
        else:np.testing.assert_allclose(a,b,atol=2e-9,rtol=2e-5)
    if write:
        path.write_text(prefix+json.dumps(compact(obj),allow_nan=False,separators=(',',':'))+"\nif(typeof module!=='undefined')module.exports="+name+"\n")
    compare(obj,json.loads(path.read_text().splitlines()[0][len(prefix):]))
    print('PASS',name)

def options():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--from-runs',type=Path)
    return parser.parse_args()

if __name__=='__main__':
    args=options()
    data={}
    for k in CASES:
        q=json.loads((args.from_runs/(k+'.json')).read_text()) if args.from_runs else scan(k)
        a,b=map(np.array,(q['tiles']['low'],q['tiles']['high']))
        hits=np.where((a>.01)&(b<=.01))[0]
        assert bool(len(hits))==(k not in ('phase','odd'))
        print(k,'first',q['t'][hits[0]] if len(hits) else None,'hits',len(hits),flush=True)
        data[k]=q
    freeze('TreeData21',data,args.write)
