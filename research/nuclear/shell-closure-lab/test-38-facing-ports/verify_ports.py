"""Facing Flower ports in the 36-coordinate convention of Test 35."""
from itertools import combinations, product
import json
from math import prod
from pathlib import Path
import sys
import numpy as np
import sympy as sp
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

HERE=Path(__file__).resolve().parent
LAB=HERE.parent
sys.path[:0]=[str(LAB/'test-35-native-midpoint'),str(LAB/'test-34-four-gains')]
import verify_native as cell
from verify_gains import save

if not __debug__:
    raise RuntimeError('Run without -O to check identities.')

S=cell.SIGNS
A=[s for s in S if prod(s)==1]
axis=(1,1,1)
H=cell.build()
P=cell.p.col_join(sp.zeros(28,1))
O=sp.eye(36)[:,32:]
v=sp.Matrix([1,1,1,6])
kernels={'full':sp.Matrix([[0,2,2,1],[2,0,2,1],[2,2,0,1],[1,1,1,6]])/9,
         'filtered':v*v.T/54}


def opposite(s):
    return tuple(-x for x in s)


def geometry():
    # A lateral tile at apex s belongs to the face excluding t.
    slots={}
    i=8
    for parity in [-1,1]:
        group=[s for s in S if prod(s)==parity]
        for face in combinations(group,3):
            t=next(x for x in group if x not in face)
            for s in face:
                slots[s,t]=i
                i+=1
    F={}
    raw=sp.zeros(36,3)
    for s in A:
        for sign in (1,-1):
            orient=lambda a:tuple(sign*x for x in a)
            a=orient(s)
            ids=[slots[a,orient(t)] for t in A if t!=s]
            F[a]=sp.eye(36)[:,ids+[S.index(a)]]
            for t in A:
                if t!=s:
                    raw[slots[a,orient(t)],:]=(sp.Matrix(a)+3*sp.Matrix(orient(t))).T
            assert (F[a].T*raw)[:3,:].T*sp.ones(3,1)==sp.zeros(3,1)
    assert sum((f*f.T for f in F.values()),sp.zeros(36))==sp.diag(*([1]*32+[0]*4))
    assert raw.T*raw==192*sp.eye(3) and raw[:8,:]==sp.zeros(8,3)
    assert (H**2*raw)[32:,:]==sp.zeros(1,3).col_join(-64*sp.eye(3))
    return F,raw,slots


F,raw,slots=geometry()


def link(s,k):
    return F[opposite(s)]*kernels[k]*F[s].T


def moments(s,k):
    K=link(s,k)
    x,y=raw,sp.zeros(36,3)
    out=[]
    for j in range(5):
        out.append((P.T*y/8,O.T*y,y[:8,:]))
        x,y=H*x-K.T*y,H*y-K*x
    return out

def exact():
    for k in kernels:
        for s in S:
            m=moments(s,k)
            assert all(m[j][0].is_zero_matrix for j in range(2))
            assert all(m[j][1].is_zero_matrix for j in range(3))
            assert m[3][1][0,:]==sp.Rational(56,9)*sp.Matrix(s).T
            assert m[2][0]==sp.Rational(7,9)*prod(s)*sp.Matrix(s).T
            assert m[2][2][S.index(opposite(s)),:]==-sp.Rational(56,9)*sp.Matrix(s).T
            assert (P.T*link(s,k)*P)[0]==-sp.Rational(2,3)
            assert (v.T*F[s].T*H*raw)==56*sp.Matrix(s).T
            # Transverse inputs excite zero parity for all time on one bond.
            # The order-three permutation fixing s leaves the output invariant.
            rotate=lambda a:(s[0]*s[1]*a[1],s[1]*s[2]*a[2],s[2]*s[0]*a[0])
            portperm=F[s].T*raw
            R=sp.Matrix.hstack(*[sp.Matrix(rotate(b)) for b in [(1,0,0),(0,1,0),(0,0,1)]])
            U=sp.zeros(36)
            for t in S:
                U[S.index(rotate(t)),S.index(t)]=1
            for (a,b),i in slots.items():
                U[slots[rotate(a),rotate(b)],i]=1
            U[32,32]=1
            U[33:,33:]=R
            assert U*raw==raw*R and U*P==P
            assert U*H==H*U and U*link(s,k)==link(s,k)*U
            assert sp.eye(3)+R+R**2==sp.Matrix(s)*sp.Matrix(s).T
            assert sorted(map(tuple,(portperm*R).tolist()))==sorted(map(tuple,portperm.tolist()))
        assert sum((moments(s,k)[2][0] for s in A),sp.zeros(1,3)).is_zero_matrix


def system(k,network):
    pairs=[(0,1,axis)]
    cells=2
    if network:
        sites=[(v,j) for v in product(range(3),repeat=3) for j in (0,1)]
        index={x:i for i,x in enumerate(sites)}
        cells=len(sites)
        dirs=[axis]+[s for s in A if s!=axis]
        pairs=[(index[q,0],index[tuple((a-int(j==l+1))%3 for l,a in enumerate(q)),1],s)
               for q,h in sites if h==0 for j,s in enumerate(dirs)]
    blocks={s:np.array(link(s,k),float) for s in A}
    M=sparse.kron(sparse.eye(cells),np.array(H,float),format='lil')
    for a,b,s in pairs:
        i=slice(a*36,(a+1)*36)
        j=slice(b*36,(b+1)*36)
        M[j,i]=-blocks[s]
        M[i,j]=-blocks[s].T
    M=M.tocsr()
    assert (M-M.T).nnz==0
    return M


def simulate(k,network,times,pol=None):
    M=system(k,network)
    if pol is None:
        pol=np.array([1,1j,0])/np.sqrt(2)
    x=np.zeros(M.shape[0],complex)
    x[:36]=np.array(raw,float)@pol/np.sqrt(192)
    y=expm_multiply(-1j*M,x,start=0,stop=8,num=times,traceA=0)
    assert np.max(abs((abs(y)**2).sum(axis=1)-1))<1e-10
    energy=np.einsum('ij,ij->i',y.conj(),(M@y.T).T)
    assert np.max(abs(energy-energy[0]))<1e-10
    return y[:,36:72],y


signs=np.array([prod(s) for s in S])
def observables(y):
    powers=abs(y[:,:8])**2
    means=np.array([powers[:,[i for i,s in enumerate(S) if sum(s)==t]].mean(axis=1)
                    for t in (-3,-1,1,3)])
    a,b,c,d=means
    J=(c+d-a-b)/2
    norm=J**2+((b-a)**2+(d-c)**2)/2
    return dict(total=(abs(y)**2).sum(axis=1),core=powers.sum(axis=1),
                origin=(abs(y[:,32:])**2).sum(axis=1),
                parity=abs(y[:,:8]@signs)**2/8,
                bias=-powers@signs,
                shape=np.divide(J**2,norm,out=np.zeros_like(J),where=norm>1e-28),
                variation=norm)


def collect():
    exact()
    summary=[]
    series=[]
    state=[]
    for network in [False,True]:
        for k in kernels:
            case=('network_' if network else 'pair_')+k
            y,_=simulate(k,network,401)
            a=observables(y)
            if network:
                # The 4 direct neighbors have the same leading parity power.
                M=system(k,True)
                src=np.zeros((M.shape[0],3))
                src[:36]=np.array(raw,float)
                y2=(M@(M@src)).reshape(-1,36,3)
                transverse=signs@y2[:,:8]/8
                np.testing.assert_allclose(transverse[1],np.ones(3)*7/9,atol=1e-12)
                assert np.count_nonzero(np.linalg.norm(transverse,axis=1)>1e-10)==4
            else:
                dark,_=simulate(k,False,201,np.array([1,-1,0])/np.sqrt(2))
                assert max(observables(dark)['parity'])<1e-22
            assert min(a['parity'])>=0 and max(a['parity'])>1e-7
            assert np.all(a['parity']<=a['core']+1e-13)
            for i in range(401):
                series.append(dict(case=case,time=i/50,**{m:float(v[i]) for m,v in a.items()}))
            for j,val in enumerate(y[-1]):
                state.append(dict(case=case,index=j,real=float(val.real),imag=float(val.imag)))
            best=int(a['shape'].argmax())
            summary.append(dict(case=case,max_parity=float(max(a['parity'])),
                      parity_t8=float(a['parity'][-1]),total_t8=float(a['total'][-1]),
                      core_t8=float(a['core'][-1]),bias_t8=float(a['bias'][-1]),
                      max_shape=float(a['shape'][best]),time_best=best/50,
                      variation_at_best=float(a['variation'][best]),
                      over_80=int((a['shape']>.80).sum())))
    save(HERE/'series.csv',series)
    save(HERE/'states.csv',state)
    save(HERE/'summary.csv',summary)
    # Refine the two-cell pulse with independent dense eigendecomposition.
    M=system('full',False).toarray()
    w,V=np.linalg.eigh(M)
    src=np.r_[np.array(raw,float)@np.array([1,1j,0])/np.sqrt(384),np.zeros(36)]
    t=np.linspace(0,8,40001)
    y=(np.exp(-1j*np.outer(t,w))*(V.T@src))@V[36:44].T
    a=observables(y)
    best=a['shape'].argmax()
    np.testing.assert_allclose(a['shape'][::100],[r['shape'] for r in series
                               if r['case']=='pair_full'],atol=1e-9)
    fine=dict(max_shape=float(a['shape'][best]),time=float(t[best]),
              over_99_time_sampled=float(np.sum(a['shape']>.99)*t[1]),
              variation_fraction=float(a['variation'][best]/max(a['variation'])),
              layer_means=[float(np.mean(abs(y[best,[i for i,s in enumerate(S)
                        if sum(s)==k]])**2)) for k in (-3,-1,1,3)])
    (HERE/'refined.json').write_text(json.dumps(fine,indent=2)+'\n')
    print(fine)


if __name__=='__main__':
    collect()
