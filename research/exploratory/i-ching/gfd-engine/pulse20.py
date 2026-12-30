"""Compare clocks next to the receiver at capture and after free release."""
from pathlib import Path
import sys,json
import numpy as np
from hold20 import lattice,block,integrate,flip
from observer19 import clocks
from clock18_data import compare

def meter(depth,site,z=None,rtol=1e-10):
    return clocks(None,depth=depth,configs=tuple((site,i) for i in [-1,0,3]),background=z,rtol=rtol)

def sample(depth,folder):
    capture=np.load(folder+'/pair4/capture.npz')['q'][-1]
    h=lattice(depth)[2]
    z=np.zeros((h.shape[0],4),complex)
    if depth==4:
        # The original cell 21. Site 6 is an immediate neighbor.
        z[block(21)]=capture
        site=6
        end,a=integrate(z,4)
        assert np.max(abs(a['q']-np.load(folder+'/pair4/held.npz')['q']))<1e-8
    else:
        # An independent 17-cell ball prepared around the captured cell.
        z[:132]=flip(capture)
        site=2
        end,a=integrate(z,depth,site=0)
    vac=meter(depth,site)
    out=dict(vac=vac,rows=[])
    for t,x in [(0,z),(8,end)]:
        for word in range(4):
            obs=meter(depth,site,x[:,word])
            ppm=[(1-q['t']/y['t'])*1e6 for y,q in zip(obs,vac)]
            print(depth,t,word,np.round(ppm,4),flush=True)
            out['rows'].append(dict(t=t,word=word,obs=obs,ppm=ppm))
    return out

if __name__=='__main__':
    depth=int(sys.argv[1])
    output=sample(depth,sys.argv[2])
    Path(sys.argv[2],f'pulse{depth}.json').write_text(json.dumps(output))
