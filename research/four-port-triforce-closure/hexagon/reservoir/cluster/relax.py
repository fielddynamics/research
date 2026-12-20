"""Second-moment relaxation under independent Poisson pair swaps."""
import numpy as np
from check import m, save


def paired(Z):
    return Z.reshape((4,)*6).transpose(0,3,1,4,2,5).reshape(16,16,16)


gc=np.log(9/5)/4
gl=np.log(3645/16)/12
generator=np.zeros((16,16))
for i in range(4):
    for j in range(i+1,4):
        swap=np.eye(4)
        swap[[i,j]]=swap[[j,i]]
        generator+=(gc if i==0 else gl)*(np.kron(swap,swap)-np.eye(16))
r,V=np.linalg.eigh(-generator)
r[np.abs(r)<1e-12]=0
assert np.count_nonzero(r==0)==2
rates=(r[:,None,None]+r[None,:,None]+r[None,None,:]).round(10)


def transform(Z):
    return np.einsum('ia,jb,kc,ijk->abc',V,V,V,paired(Z),optimize=True)


U=np.array(m.U,float)/np.sqrt(192)
f=U@np.array(m.v,float).ravel()/np.sqrt(5)
seed=transform(np.outer(f,f))
d=np.array([3,-1,-1,-1])
B=np.ones((4,4))/4+np.outer(d,d)/12
K=np.eye(4)-B
parts=[np.zeros((64,64)) for _ in range(4)]
from itertools import product
for bits in product([0,1],repeat=3):
    parts[sum(bits)]+=np.kron(np.kron(*[(B,K)[i] for i in bits[:2]]),(B,K)[bits[2]])
rows=[]
for j in [0,1,2,3]:
    for space,O in [('full',parts[j]),('invariant',U@U.T@parts[j]@U@U.T)]:
        coeff=seed*transform(O)
        assert abs(coeff.sum()-f@O@f)<1e-12
        terms={t:coeff[rates==t].sum() for t in np.unique(rates)}
        terms={t:w for t,w in terms.items() if abs(w)>1e-11}
        print(space,j,[(float(t),round(float(w),8)) for t,w in terms.items()])
        for t,w in terms.items():
            rows.append(dict(space=space,circulating=j,rate=t,coefficient=w))
for t in [0,.1,1,10,100]:
    assert np.isclose(sum(v['coefficient']*np.exp(-t*v['rate']) for v in rows
                          if v['space']=='full'),1)
save('relaxation',rows)
