"""Tests for passive reads, power exchange, symmetries and independent launches."""
import sys,json
from pathlib import Path
import numpy as np
from mirror20 import even
from hold20 import prepare,integrate,decode,block,budgets,lattice,POWER
from reference.gfd64.model import T,act

def parity(z):
    return np.linalg.norm(z[:,:,0]-z[:,:,1]-z[:,:,2]+z[:,:,3],axis=1)/(4*np.sqrt(POWER))

def check(root):
    path=Path(root)
    for d in (3,4):
        for kind in ('single','pair'):
            base=path/(kind+str(d))
            a=np.load(base/'capture.npz')
            z=a['mid'];h,p=lattice(d)[2:]
            assert np.max(abs(a['q'][-1]-z[block(21)]))<1e-12
            assert np.allclose(a['internal'][-1],np.load(base/'held.npz')['energy'][0])
            q=z.copy()
            q[block(21)]=0
            ps,es,_=budgets(q,h,p)
            _,et,_=budgets(z,h,p)
            assert max(abs(et-es-2*a['energy'][-1]+a['internal'][-1]))<1e-10
            assert max(abs(ps+a['power'][-1]-POWER))<1e-7
            bound=0
            for branch in ['capture','free','held','empty']:
                b=np.load(base/(branch+'.npz'))
                # Sixth-order interior finite difference for dP/dt
                powers=b['power']
                deriv=sum(w*(powers[3+j:len(powers)-3+j]-powers[3-j:len(powers)-3-j])
                          for j,w in enumerate([0,45,-9,1]) if j)/(60*.05)
                err=np.max(abs(deriv-b['flow'][3:-3]))
                bound=max(bound,err)
                if kind=='pair':
                    for k in ['power','cost','internal','energy','drive','flow']:
                        assert np.max(abs(b[k][:,1]-b[k][:,2]))<1e-8
            print(kind,d,'flux error',bound,flush=True)
            assert bound<.0001
        # The four-bond receiver trace and three external derivatives
        # in the linear model span all 132 local coordinates.
    h=lattice(1)[2]
    H=(h[:132,:132]*18).toarray().round().astype('int64')
    K=(h[132:,:132]*18).toarray().round().astype('int64')
    assert abs(h[:132,:132].toarray()*18-H).max()<1e-12
    assert abs(h[132:,:132].toarray()*18-K).max()<1e-12
    from sympy import Matrix
    obs=np.vstack([K@np.linalg.matrix_power(H,j) for j in range(4)])
    nz=obs[np.any(obs,axis=1)]
    # A nonzero determinant on an integer minor suffices.
    from scipy.linalg import qr
    norm=nz/np.linalg.norm(nz.astype(float),axis=1)[:,None]
    rows=qr(norm.T,pivoting=True,mode='economic')[2][:132]
    assert Matrix(nz[rows]).to_DM().det()!=0
    print('PASS full rank of linear exterior observability through order three',flush=True)
    a=np.load(path/'pair4/capture.npz')
    swap=(1,0,2,3)
    R=T.T@T[list(swap)]//4
    assert np.array_equal(T@R,T[list(swap)])
    xyz=lattice(4)[0]
    assert np.array_equal(xyz[[6,9,21]]@R,xyz[[9,6,21]])
    x=a['q'][:,:,1]
    y=a['q'][:,:,2]
    for k in (0,64):
        assert np.max(abs(x[:,k:k+64]@act(swap).T+y[:,k:k+64]))<1e-9
    assert np.max(abs(x[:,128]+y[:,128]))<1e-9
    assert np.max(abs(x[:,129:]@R+y[:,129:]))<1e-9
    print('PASS mirror pair histories and equal energies',flush=True)
    z=prepare(4,'pair')
    _,linear=integrate(z,4,g=0)
    assert max(parity(linear['q']))<1e-10
    print('Peak mixed responses native, linear',max(parity(a['q'])),max(parity(linear['q'])),flush=True)
    out=dict(mirror=even(linear["q"]).tolist(),child=decode(linear['q'])['child'].tolist(),mixed=parity(linear['q']).tolist())
    (path/'linear.json').write_text(json.dumps(out))
    print('PASS accounting, linear comparison and mixed response')

if __name__=='__main__':
    check(sys.argv[1])
