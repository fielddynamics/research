"""Regenerate Study 23 from the engine, or compare to the offline curves."""
import argparse,json
from pathlib import Path
import numpy as np
import oscillator23,aqual23,mixed23,lift23

def interior(x):
    return 2*x/(1+2*x+np.sqrt(1+4*x))

def transduce(b):
    return b/(1-b+b*b)

def vote(x):
    # Isolated 3+1 oscillator cell, simultaneous update, no child contribution.
    a=np.array([.18,.32,.57,.72])
    b=1-a
    other=(np.ones((4,4))-np.eye(4))/3
    for _ in range(800):
        p=x*(1+other@transduce(b)/3)
        q=x*(1+other@a/3)
        a,b=[np.clip(s+.1*(goal-s),.001,.999) for s,goal in [(a,p/(1+p)),(b,interior(q))]]
    exact=6*x/(3+2*x+np.sqrt((3+2*x)**2+12*x*x))
    np.testing.assert_allclose(a,exact,atol=1e-12,rtol=0)
    np.testing.assert_allclose(transduce(b),a,atol=1e-12,rtol=0)
    return dict(external=x,partition=float(a.mean()),interior=float(b.mean()),
                origin=float(transduce(b).mean()/3),effective=x*(1+exact/3))

def laws(osc):
    for q in osc['lower']:
        x=q['r']
        b=interior(x)
        assert abs(transduce(b)-q['mu'])<1e-12
        m=q['mu']
        W=-m-np.log1p(-m)
        assert abs(x*m-W-(x-np.log1p(x)))<1e-13
    return [vote(q['r']) for q in osc['lower']]

def compute(cache=None):
    floor=lift23.certify()
    o=json.loads((cache/'osc.json').read_text()) if cache else oscillator23.metadata()
    m=mixed23.metadata(o['rows'])
    field=aqual23.metadata()
    return dict(floor=floor,osc=o,votes=laws(o),mixed=m,field=field)

def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for key in a:compare(a[key],b[key])
    elif isinstance(a,list) and isinstance(a[0],dict):
        for x,y in zip(a,b,strict=True):compare(x,y)
    else:np.testing.assert_allclose(a,b,atol=2e-10,rtol=1e-6)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--from-run',type=Path)
    args=parser.parse_args()
    d=compute(args.from_run)
    path=Path(__file__).with_name('study23_data.js')
    prefix='const Study23='
    if args.write:
        path.write_text(prefix+json.dumps(d,allow_nan=False,separators=(',',':'))+'\n')
    compare(d,json.loads(path.read_text()[len(prefix):]))
    print('Isolated 3+1',d['votes'][3])
    print('Lower',d['osc']['lower'][3])
    print('Upper',d['osc']['upper'])
    print('Fixed-trace flux coefficients',d['field']['flux'],d['mixed']['flux3'])
    print('PASS Study 23')
