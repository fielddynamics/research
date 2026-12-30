"""Successive exterior removals for a controlled retention test."""
import numpy as np
import sys,json
from pathlib import Path
from hold20 import flip,lattice,integrate,decode,budgets

def run(folder,depth=2,g=1,rounds=8):
    capture=np.load(folder+'/pair4/capture.npz')['q'][-1]
    def center(x):
        v=np.zeros((lattice(depth)[2].shape[0],4),complex)
        v[:132]=x
        return v
    state=flip(capture)
    rows=[]
    for i in range(rounds+1):
        z=center(state)
        q,e,b=budgets(z,*lattice(depth)[2:],g)
        ds=decode(state[None,:,:])
        row=dict(round=i,power=q.tolist(),energy=e.tolist(),barrier=b.tolist(),
                 child=ds['child'][0],parent=ds['parent'][0],face=ds['face'][0])
        if i<rounds:
            final,a=integrate(z,depth,duration=2,site=0,g=g)
            state=final[:132]
            row['minChild']=min(decode(a['q'])['child'])
        rows.append(row)
        print(depth,g,i,q.mean(),e.mean(),row['child'],row['parent'],flush=True)
    for prev,cur in zip(rows,rows[1:]):
        assert np.all(np.array(cur['power'])<np.array(prev['power']))
    return rows

if __name__=='__main__':
    folder=sys.argv[1]
    obj=dict(native=run(folder),linear=run(folder,g=0),larger=run(folder,depth=3))
    Path(folder,'repeat.json').write_text(json.dumps(obj))
