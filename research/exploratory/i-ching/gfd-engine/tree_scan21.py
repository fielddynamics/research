"""Depth, sector and timing controls for the four-leaf test."""
from tree21 import run,origin,projections,REPS
import numpy as np
from mirror20 import even

def scan(name):
    keywords={'native':dict(words=tuple(range(16))),'large':dict(depth=3),'larger':dict(depth=4),
              'linear':dict(g=0.),'even':dict(keep=1),'odd':dict(keep=-1),
              'phase':dict(phase=np.pi/2,words=tuple(range(16)))}
    kw=keywords[name]
    words=kw.get('words',REPS)
    t,z=run(**kw)
    main=projections(z)[:,:,[0,2]]
    core=origin(z)[:,:,[0,2]]
    mask=np.array([int(w).bit_count()%2 for w in words],bool)
    def stats(x):
        value=x.min(axis=2)
        return dict(low=value[:,mask].min(axis=1).tolist(),high=value[:,~mask].max(axis=1).tolist())
    out=dict(t=t.tolist(),tiles=stats(main),origin=stats(core))
    if name in ('native','phase'):
        out.update(tilesByWord=main.tolist(),coreByWord=core.tolist(),
                   left=even(z[:,3]).tolist(),right=even(z[:,4]).tolist())
    if name!='phase':
        assert max(out['tiles']['high'])<1e-9 and max(out['origin']['high'])<1e-9
    return out

if __name__=='__main__':
    import json,sys
    from pathlib import Path
    for name in sys.argv[2:]:
        d=scan(name)
        Path(sys.argv[1],name+'.json').write_text(json.dumps(d))
        print(name,flush=True)
        for k in ['tiles','origin']:
            v=np.array(d[k]['low'])
            y=np.array(d[k]['high'])
            print(k,'t12',v[-1],y[-1],'maxGap',max(v-y),'first',next((t for t,a,b in zip(d['t'],v,y) if a>.01>=b),None),flush=True)
