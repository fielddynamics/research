"""Is the barrier required to preserve a previously captured agreement bit?"""
from pathlib import Path
import sys,json
from scipy.sparse.linalg import expm_multiply
import numpy as np
from hold20 import block,lattice,decode
from mirror20 import even

def control(x,depth):
    h=lattice(depth)[2]
    z=np.zeros((h.shape[0],4),complex)
    z[block(21)]=x
    p0=np.sum(abs(z)**2,axis=0)
    trajectory=[]
    for j in range(8):
        states=expm_multiply(-1j*h,z,start=0,stop=4,num=81)
        z=states[-1].copy()
        assert np.max(abs(np.sum(abs(z)**2,axis=0)-p0))<1e-9
        trajectory.append(states[int(j!=0):,block(21)].copy())
        del states
    q=np.concatenate(trajectory)
    a=even(q)
    result=dict(depth=depth,dark=float(np.max(a[:,[0,3]])),bright=float(np.min(a[:,[1,2]])),
                child=decode(q)['childUnknown'],power=float(np.mean(np.sum(abs(q[-1])**2,axis=0))))
    assert result['dark']<1e-10
    return result

if __name__=='__main__':
    # Reconstruct the original odd-site orientation from the recentered JS state.
    from hold20 import flip
    data=json.loads(Path('hold20_data.js').read_text().splitlines()[0].split('=',1)[1])
    a=np.array(data['state'])
    x=flip((a[:,0]+1j*a[:,1]).T)
    print('Linear release of native 83-cell capture',control(x,4))
