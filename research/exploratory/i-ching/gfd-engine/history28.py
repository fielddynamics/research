"""Can a timed Origin read the volume of a physically transmitted frame?"""
import json
import numpy as np
from scipy.linalg import eigh, svdvals
from scipy.sparse.linalg import expm_multiply
from read28 import Q, build, pieces, H, T


def logv(m):
    s=svdvals(m)
    assert s[-1]/s[0]>1e-12
    return 2*np.log10(s).sum()


def metadata():
    # Receiver on the second cell of unit one, detector on the first cell of unit two.
    K=build(*pieces(),[1,2,-2,-1],5)/36
    x,y=np.zeros((2,K.shape[0],21))
    x[64:128]=Q
    y[264+132:264+196]=Q
    detector=528+128
    blocks=[]
    for j in range(5):
        wave=j*(np.pi/10)*(T.T@[1,2,-2,-1])
        w,v=eigh(H(1,wave))
        phases=np.exp(2j*np.pi*j*np.arange(5)/5)/np.sqrt(5)
        blocks.append((w,v[128]*phases[2],phases[0].conj()*v[64:128].conj().T@Q,
                       phases[1].conj()*v[132:196].conj().T@Q))
    e,left,a,b=[np.concatenate(arr) for arr in zip(*blocks)]
    def step(t):
        return np.exp(-1j*e*t)
    result=[]
    for dt in [1.,np.pi/2,np.pi]:
        middle=np.exp(-1j*np.outer(dt*np.arange(1,22),e))*left
        record=middle@b
        for t in [1.,1.5,2.]:
            state=step(t)[:,None]*a
            link=b.conj().T@state
            filtered=record@link
            free=middle@state
            other=middle@(state-b@link)
            np.testing.assert_allclose(filtered+other,free,atol=1e-13)
            assert abs(logv(filtered)-logv(record)-logv(link))<1e-5
            if dt==t==1:
                # Check against real-space sparse evolution including a free record.
                direct=expm_multiply(-1j*K,x)
                np.testing.assert_allclose(y.T@direct,link,atol=1e-13,rtol=0)
                obs=np.zeros(K.shape[0])
                obs[detector]=1
                steps=expm_multiply(-1j*K,obs,start=0,stop=21,num=22)[1:]
                np.testing.assert_allclose(steps@y,record,atol=2e-12,rtol=0)
                np.testing.assert_allclose(steps@direct,free,atol=2e-12,rtol=0)
                assert abs(logv(y.T@direct)-logv(link))<1e-4
            result.append(dict(t=t,dt=dt,cal=logv(record),link=logv(link),filtered=logv(filtered)-logv(record),
                               free=logv(free)-logv(record),residual=np.linalg.norm(other)/np.linalg.norm(free),
                               condition=np.linalg.cond(record)))
    return result


if __name__=='__main__':
    print(json.dumps(metadata(),indent=2))
