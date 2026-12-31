"""All-time obstacles to a physical six-step gate update in Study 34."""
import json
from pathlib import Path
from itertools import product
from subprocess import check_output

import numpy as np
from channel27 import symmetries
from gravity_units import transfer
from reference.gfd64.model import act, c, u, k, chi, contacts
from transfer31 import S as surface


def gate_rotation():
    # Rebuild F4 arithmetic from its three nonzero elements in exponent order.
    # Here 1,w,w² have codes 1,2,3. Engine pairs are stored as 2a+b.
    def mul(x, y):
        return 0 if not x*y else 1+(x+y-2)%3
    def normalize(v):
        last = next(x for x in reversed(v) if x)
        return tuple(mul(x, mul(last,last)) for x in v)
    q = sorted({normalize(t) for t in product(range(4),repeat=3) if any(t)})
    x = np.array([0,2,1,3])[np.array([c,u,k]).T]
    mul4 = np.array([[mul(i,j) for j in range(4)] for i in range(4)])
    dots = np.bitwise_xor.reduce(mul4[x[:,None,:],np.asarray(q)[None,:,:]],axis=2)
    v = 4*(dots==0)-1
    ident = np.eye(21,dtype=int)
    assert np.array_equal(v.T@v,192*ident)
    assert np.array_equal(act((0,3,1,2))@v,v)
    p = [q.index(normalize(t[1:]+t[:1])) for t in q]
    sigma = ident[:,p]
    parity = np.diag([-1 if max(t)==1 and sum(t)%2 else 1 for t in q])
    signed = sigma@parity
    assert np.array_equal(signed,parity@sigma)
    assert np.array_equal(np.linalg.matrix_power(signed,3),parity)
    assert [i for i in range(1,7) if np.array_equal(np.linalg.matrix_power(signed,i),ident)]==[6]
    assert np.count_nonzero(np.diag(sigma))==3
    assert np.array_equal(signed@(v.T@chi),v.T@chi)
    assert signed[q.index((1,1,1)),q.index((1,1,1))]==-1
    return q,v,signed


def run():
    q,v,C = gate_rotation()
    # Complex symmetric compressed responses cannot produce a directed C.
    h,_,_=symmetries()  # Checks the chamber + site interchange on the full pair.
    assert np.array_equal(h,h.T)
    gap2=int(np.sum((C-C.T)**2))
    assert gap2==36
    bound=gap2/(4*np.sum(C*C))
    A=v/np.sqrt(192)
    errors=[]
    for t in [.25,.5,1.,2.]:
        M=A.T@transfer(1,t)@A
        assert np.linalg.norm(M-M.T)<1e-12
        error=np.linalg.norm(M-C*np.vdot(C,M)/21)/np.linalg.norm(M)
        assert error**2>=bound-1e-12
        errors.append(dict(time=t,bestScalarRelativeError=float(error)))
    # For these two gate columns all contact radii have the same value.
    i=q.index((1,1,0))
    j=q.index((1,0,1))
    assert C[j,i]==1
    pair_scores=(v[contacts][:,:,[i,j]]**2).sum(axis=1)
    assert (pair_scores==2).all()
    s=surface[:64,:64].astype(int)
    assert np.array_equal(s,surface[:64,:64])
    numerator=np.diag(v.T@s@v)[[i,j]]
    assert numerator.tolist()==[-192,576]
    # No rephasing changes either energy. Verify original and corner implementations.
    js="""
    const {launch}=require('./core31')
    const vectors=JSON.parse(require('fs').readFileSync(0,'utf8'))
    const out=[]
    for(const model of ['native','corner'])for(const g of [0,1]){
      const energies=vectors.map(v=>{
        const e=launch(6,1,g,model)
        e.x.set(v)
        return e.measure().energy
      })
      out.push({model,g,energies})
    }
    console.log(JSON.stringify(out))
    """
    energies=json.loads(check_output(['node','-e',js],cwd=Path(__file__).parent,
        input=json.dumps((.75*A[:,[i,j]].T).tolist()).encode()))
    for r in energies:
        a,b=r['energies']
        assert abs(b-a-4*.75**2)<1e-12
    return dict(order=6,fixedLabels=3,threeCycles=6,antisymmetricSquared=gap2//4,
                minRelativeError=float(np.sqrt(bound)),sampleErrors=errors,
                step=['110','101'],linearEnergyPerPower=[-1,3],
                amplitude=.75,energyGap=2.25,engineChecks=energies)


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
