"""A fixed local read under exchange of the two incoming arms."""
import numpy as np
from reference.gfd64.model import act
from hold20 import POWER,block,prepare,integrate

SWAP=act([1,0,2,3]).argmax(axis=0)
def even(q):
    x=q[:,:128].reshape(len(q),2,64,-1)
    return np.linalg.norm(((x+x[:,:,SWAP])/2).reshape(len(q),128,-1),axis=1)/np.sqrt(POWER)

def frozen(q):
    # A fixed nearest-prototype read trained solely at capture.
    y=q[:,:128].transpose(0,2,1)/np.sqrt(POWER)
    x=y[0]
    d2=np.sum(abs(x)**2,axis=1)+np.sum(abs(y)**2,axis=-1)[:,:,None]-2*abs(y@x.conj().T)
    d=np.sqrt(np.maximum(0,d2))
    m=np.min(d+1000*np.eye(len(x)),axis=2)-d.diagonal(axis1=1,axis2=2)
    return m.min(axis=1)

def phases(root):
    import json
    from pathlib import Path
    out=[]
    for angle in [0,15,45,90,180]:
        z=prepare(4,'pair')
        z[block(9)]*=np.exp(1j*np.deg2rad(angle))
        if angle==0:
            a=np.load(Path(root)/'pair4/capture.npz')
        else:
            _,a=integrate(z,4)
        vals=even(a['q'])[-1]
        out.append(dict(angle=angle,values=vals.tolist()))
        print(angle,vals,flush=True)
    (Path(root)/'phases.json').write_text(json.dumps(out))

if __name__=='__main__':
    import sys
    phases(sys.argv[1])
