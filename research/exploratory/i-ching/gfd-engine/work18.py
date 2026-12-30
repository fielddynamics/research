"""Closure timing and three-snapshot capacity. See WORK18.md."""
from itertools import product
from math import factorial
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix
from reference.gfd64.model import chi,contacts,c,u,k,T,full

H=csr_matrix(full())
ij=np.vstack((contacts,contacts+64))
# Descendant sums of the central parent on each oriented triangular face.
read=np.zeros((8,132))
for j,s in enumerate(np.vstack((-T,T))):
    idx=64*(j//4)+20*(j%4)
    read[((s+1)//2)@[4,2,1],idx:idx+4]=.5

# Eigenbasis of X+Y+Z groups the three tensor factors by Hamming weight.
_,V=np.linalg.eigh([[1,1-1j],[1+1j,-1]])
basis=np.kron(np.kron(V,V),V)
weights=np.array([sum(bits) for bits in product([0,1],repeat=3)])
blocks=[basis[:,weights%3==j] for j in (0,1,2)]

def capacity(Z):
    ranks=[]
    smallest=[]
    for W in blocks:
        s=np.linalg.svd(W.conj().T@Z,compute_uv=False)
        ranks.append(int(np.sum(s>1.e-11)))
        smallest.append(s[-1])
    dim=sum(r*(2*m-r) for m,r in zip([2,3,3],ranks))
    return max(ranks),max(dim-1,0),min(smallest)/max(np.linalg.norm(Z),1.e-12) if dim else 0.

def launch(theta):
    x=np.zeros(132,complex)
    x[64:128]=.5*chi
    x[64+contacts[[0,4,8,10]]]*=np.exp(1j*theta)
    assert np.isclose(np.vdot(x,H@x),18.)
    return x

def run(theta,g=1):
    x=launch(theta)
    def rhs(_,z):
        a=H@z
        r=np.linalg.norm(z[ij],axis=1)/np.sqrt(2)
        assert max(r)<1
        a[ij]+=g*z[ij]*(r/(1-r))[:,None]
        return -1j*a
    def event(_,z):
        return np.vdot(z[:64],rhs(_,z)[:64]).real
    event.direction=-1
    sol=solve_ivp(rhs,(0,1.3),x,method='DOP853',events=event,dense_output=True,rtol=1.e-12,atol=2.e-14)
    assert sol.success and len(sol.t_events[0])
    tick=sol.t_events[0][0]
    peak=sol.sol(tick)
    Z=read@sol.sol([.15,.30,.45])
    rank,dimension,condition=capacity(Z)
    return dict(theta=theta,tick=tick,share=np.linalg.norm(peak[:64])**2/6,core=np.linalg.norm(Z)**2/18,
                rank=rank,dimension=dimension,condition=condition)

def metadata():
    rows=[]
    for t in np.linspace(0,np.pi,13):
        a=run(t)
        b=run(t,0)
        a.update(linearTick=b['tick'],linearShare=b['share'],linearDimension=b['dimension'])
        assert a['dimension']==(21 if t else 0)
        assert b['dimension']==(19 if t else 0)
        rows.append(a)
    return dict(rows=rows)


def exact():
    # Yang Hui multiplicities in engine order.
    from math import prod
    import sympy as sp
    coeff=[]
    for word in zip(c,u,k):
        e=[sum(4>>j for j,i in enumerate(word) if i==v) for v in range(4)]
        coeff.append(factorial(7)//prod(factorial(i) for i in e))
    assert max(coeff)==105 and np.array_equal(np.array(coeff)==105,chi!=0)
    # Clear all denominators and certify the two-column span for every
    # launch with opposite values within each B-contact pair.
    L=sp.SparseMatrix((2*H.toarray()).astype(int))
    C=sp.SparseMatrix((2*read).astype(int))
    W=sp.zeros(132,12)
    for j,(a,b) in enumerate(contacts):
        W[64+a,j]=1
        W[64+b,j]=-1
    assert W.T*L*W==12*sp.eye(12)
    P=C*L*W
    Q=P[::-1,:]
    assert P.rank()==3 and P*sp.Matrix(chi[contacts[:,0]])==sp.zeros(8,1)
    for _ in range(132):
        M=C*W
        # The (1,0) and (6,0) entries select the disjoint supports.
        assert P[1,0]!=0 and P[6,0]==0
        assert P[1,0]*M==M[1,0]*P+M[6,0]*Q
        W=L*W
    print('PASS exact linear snapshot rank bound for 12-pair input space')


def audit():
    from memory_audit import js
    from native_clock import half_transfer
    exact()
    rows=metadata()['rows']
    assert abs(rows[0]['tick']-half_transfer(1))<1.e-11
    print('Native zero-mark arrival',rows[0])
    for i in [1,6,12]:
        print(rows[i])
    assert min(v['condition'] for v in rows[1:])>5.e-6
    traces=js("""
    const {Engine}=require('./engine')
    const out=[]
    for(const g of [0,1])for(const n of [0,1,6,12]){
      const e=new Engine({g,seed:'transfer'}),t=Math.PI*n/12
      for(const i of [33,49,6,54,11,27,13,45]){
        e.y[64+i]=e.x[64+i]*Math.sin(t)
        e.x[64+i]*=Math.cos(t)
      }
      const s=e.measure(),snap=[]
      for(let j=0;j<3;j++){
        e.step(.15)
        snap.push([[...e.x],[...e.y]])
      }
      if(Math.abs(e.measure().energy-s.energy)>1e-9)throw Error('Energy drift')
      out.push({g,n,snap})
    }
    console.log(JSON.stringify(out))
    """)
    for tr in traces:
        a=np.array(tr['snap'])
        Z=read@(a[:,0]+1j*a[:,1]).T
        row=rows[tr['n']]
        rank,dim,condition=capacity(Z)
        assert dim==row['dimension' if tr['g'] else 'linearDimension']
        if tr['g']:
            assert abs(row['core']-np.linalg.norm(Z)**2/18)<1e-11
            assert abs(row['condition']-condition)<1e-11
        if tr['n']==6 and tr['g']:
            assert [capacity(Z[:,:i])[1] for i in [1,2,3]]==[12,19,21]
            U=np.array([[1+1j,1+1j],[-1+1j,1-1j]])/2
            U3=np.kron(np.kron(U,U),U)
            Y=np.stack([Z[:,0],U3@Z[:,0],U3@U3@Z[:,0]],axis=1)
            assert capacity(Y)[1]==12
    print('PASS independent JS evolution and three-snapshot controls')

if __name__=='__main__':
    audit()
