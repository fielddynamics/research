"""Cross-chamber loop on the two reflection pairs."""
from pathlib import Path
import json,sys
import numpy as np
from tree21 import run,operator,POWER,REPS

RING=[1,107,20,126]
MODES={'native':{},'large':{'depth':3},'larger':{'depth':4,'words':REPS},
       'linear':{'g':0},'offset':{'phase':np.pi/2}}
def observe(t,x,words):
    h,_=operator(2)
    assert all(h[i,j]==-2 for i,j in zip(RING,RING[1:]+RING[:1]))
    v=x[:,RING]
    prod=v.conj()*np.roll(v,-1,axis=1)
    j=4*prod.imag/POWER
    net=j.sum(axis=1)
    weak=abs(j).min(axis=1)
    active=(weak>1e-10)&(abs(np.sign(j).sum(axis=1))==4)
    winding=np.angle(prod).sum(axis=1)/(2*np.pi)
    assert np.allclose(abs(winding[active]),1)
    odd=np.array([bool(w.bit_count()%2) for w in words])
    ok=(active==odd).all(axis=1)
    gap=abs(net[:,odd]).min(axis=1)-abs(net[:,~odd]).max(axis=1)
    out=dict(t=t.tolist(),words=list(words),flow=j.transpose(0,2,1).tolist(),
             turns=np.where(active,np.rint(winding),0).astype(int).tolist(),
             low=abs(net[:,odd]).min(axis=1).tolist(),high=abs(net[:,~odd]).max(axis=1).tolist(),
             weakest=weak[:,odd].min(axis=1).tolist(),works=ok.astype(int).tolist())
    print('passes',ok.sum(),'at 8.25',ok[165], 'max even',max(out['high']),'max gap',gap.max(),flush=True)
    return out

def scan(name):
    kw=dict(words=tuple(range(16)))
    kw.update(MODES[name])
    t,z=run(**kw)
    data=observe(t,z[:,0],kw['words'])
    if name!='offset':
        assert max(data['high'])<1e-10
    return data

if __name__=='__main__':
    for name in sys.argv[2:]:
        print(name,flush=True)
        Path(sys.argv[1],name+'.json').write_text(json.dumps(scan(name),allow_nan=False))
