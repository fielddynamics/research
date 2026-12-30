"""A physical tile, a signed shell and the four-input Walsh coefficient."""
import numpy as np
from tree21 import run,chi,c,POWER

def measure(rtol):
    t,z=run(words=range(16),rtol=rtol)
    odd=np.array([w.bit_count()%2 for w in range(16)],bool)
    x=z[:,0]/np.sqrt(POWER)
    # All center coordinates, without adding a projector or training a decoder.
    a,b=abs(x[:,:,odd]),abs(x[:,:,~odd])
    gap=np.maximum(a.min(axis=2)-b.max(axis=2),b.min(axis=2)-a.max(axis=2))
    i,k=np.unravel_index(gap.argmax(),gap.shape)
    print('best single-coordinate separation',gap[i,k],'at',t[i],'coordinate',k)
    # Compare to each actual source pattern up to a complex multiplier.
    shell=np.stack([chi]+[chi*(1-2*(c==j)) for j in range(4)])/np.sqrt(24)
    y=x[:,:128].reshape(len(t),2,64,16)
    n=np.linalg.norm(y,axis=2)
    amp=abs(np.einsum('lk,tskw->tslw',shell,y))
    overlap=amp/np.maximum(n[:,:,None],1e-15)
    match=np.where(n[:,:,None]>.01,overlap,0)
    best=match.max()
    j,side,pattern,w=np.unravel_index(match.argmax(),match.shape)
    print("best match at",t[j],"chamber","AB"[side],"pattern",pattern,"word",w)
    assert gap.max()<1e-9 and 0.96<best<0.962
    print('best absolute overlap above norm .01',best,'power fraction',best**2)
    mix=np.linalg.norm(x@((2*odd-1)/8),axis=1)
    print('odd minus even mean complex vector, norm at 12',mix[-1],'peak',mix.max())
    assert 4e-5<mix[-1]<5e-5
    return np.array([gap[i,k],best,mix[-1]])

if __name__=='__main__':
    a=measure(2e-10)
    b=measure(2e-11)
    np.testing.assert_allclose(a,b,atol=1e-9)
    print('PASS single-coordinate and relaunch scan')
