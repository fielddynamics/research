"""All-launch occupancy certificate at the 332 signed exchange ticks."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import subprocess, json
import numpy as np
from reference.gfd64.model import full, index

Q=2**29
N=332

def step_matrix(H):
    # Certify the dyadic one-step rotation without trusting trigonometric routines.
    def atan(q):
        return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(40))
    x=2*atan(5)-atan(239)/2  # Machin's identity for pi/8
    M=np.rint(H*2).astype(int)
    assert np.array_equal(M,H*2) and np.array_equal(M,M.T)
    assert max(abs(M).sum(axis=0))<=32
    L=2**100
    num=round(L*x)
    assert F(32*num,L)<13 and abs(x-F(num,L))+F(3,5**81)<F(1,L)
    degree=100
    # Norm errors from the angle, Taylor tail and rounding inside Horner.
    assert F(32,L)+F(13**101,factorial(101))+F(187*3**13,L)<F(1,10**12)
    I=L*np.eye(132,dtype=object)
    rows=[np.flatnonzero(row) for row in M]
    coeff=[M[j,row,None].astype(object) for j,row in enumerate(rows)]
    def apply(A):
        return np.array([(w*A[ix]).sum(axis=0) for w,ix in zip(coeff,rows)])
    a,b=I,0*I
    for j in range(degree,0,-1):
        a,b=I+(num*apply(b))//(j*L),(-num*apply(a))//(j*L)
    def quantize(A):
        return ((A+L//(2*Q))//(L//Q)).astype(np.int64)
    # Rounding each real and imaginary entry to nearest incurs <94/Q in norm.
    assert F(94,Q)+F(1,10**12)<F(1,2**22)
    return quantize(a),quantize(b)

def mm(a,b,c,d):
    # Verify adequate signed 64-bit headroom for the two real products.
    assert all(np.max(abs(m))<2*Q for m in (a,b,c,d))
    assert np.max((a*a+b*b).sum(axis=1,dtype=object)) < 2*Q**2
    assert np.max((c*c+d*d).sum(axis=0,dtype=object)) < 2*Q**2
    return a@c-b@d, a@d+b@c

def rounded(a,b):
    return (a+Q//2)//Q,(b+Q//2)//Q

def certificate(H,ids):
    U,V=step_matrix(H)
    A=Q*np.eye(132,dtype=np.int64)
    B=np.zeros_like(A)
    X,Y=B.copy(),B.copy()
    for i in ids:
        A,B=rounded(*mm(U,V,A,B))
        z=[i,i+64]
        r,s=A[z],B[z]
        x,y=rounded(*mm(r.T,-s.T,r,s))
        X+=x
        Y+=y
    assert np.array_equal(X,X.T) and np.array_equal(Y,-Y.T)
    # Verify an upper bound by interval-free Gram factorization plus a
    # diagonally dominant remainder. Floating point only proposes a factor.
    alpha=F(31118,10**6)
    G=(X+1j*Y)/(N*Q)
    L=np.linalg.cholesky(float(alpha)*np.eye(132)-G)
    a,b=(np.rint(t*Q).astype(np.int64) for t in (L.real,L.imag))
    C,D=mm(a,b,a.T,-b.T)
    C=C.astype(object)*N+X.astype(object)*Q
    D=D.astype(object)*N+Y.astype(object)*Q
    assert np.max((abs(C-round(alpha*N*Q**2)*np.eye(132,dtype=object))+abs(D)).sum(axis=1))+1 < F(N*Q**2,10**6)
    # Exact approximate-trajectory score <= alpha+1e-6+94/Q. For each
    # rounded power, the operator error grows by at most 3*2^-22 per step.
    assert alpha+F(1,10**6)+F(94,Q)<F(17641,100000)**2
    assert (F(17641,100000)+F(3*N,2**22))**2<F(3122,10**5)
    print('PASS certified mean target power < 0.03122 for every unit launch')
    return G

def run():
    js="""
    const {Engine}=require('./engine'), {pascal}=require('./circulation')
    const {walk}=require('./core_clock')
    const atlas=pascal(),steps=walk().steps
    const ticks=require('./native_flow').events({},2)[1].time
    const tests=['transfer','tile'].map(seed=>{
      const e=new Engine({seed}),init=[...e.x]
      const samples=steps.map(({a,b})=>{
        e.step(ticks)
        const i=atlas[8*a+b].tile
        return [i,i+64].reduce((p,j)=>p+e.x[j]**2+e.y[j]**2,0)/e.reference.norm
      })
      return {seed,init,samples}
    })
    console.log(JSON.stringify({steps,tests}))
    """
    data=json.loads(subprocess.check_output(['node','-e',js],cwd=Path(__file__).resolve().parent))
    ids=[]
    for record in data['steps']:
        c,u,k=[int(x) for x in record['word']] if 'word' in record else [2*(record['a']>>i&1)+(record['b']>>i&1) for i in (2,1,0)]
        ids.append(index[c^u^k,c,u])
    ids=np.array(ids)
    assert len(ids)==N and list(ids[:2])==[22,44]
    H=full()
    G=certificate(H,ids)
    E,R=np.linalg.eigh(H)
    phase=np.exp(-1j*np.arange(1,N+1)[:,None]*np.pi/4*E)
    def score(tiles):
        W=np.vstack((phase*R[tiles],phase*R[tiles+64]))@R.T
        return W.conj().T@W/N
    S=score(ids)
    assert np.max(abs(S-G))<1e-6
    eig,U=np.linalg.eigh(S)
    np.testing.assert_allclose(eig,np.linalg.eigvalsh(score(ids[::-1])),atol=1e-12)
    shuffle=np.random.default_rng(79).permutation(ids)
    print('Numerical optimum, reversed, shuffled',eig[-1],np.linalg.eigvalsh(score(ids[::-1]))[-1],np.linalg.eigvalsh(score(shuffle))[-1])
    for trial in data['tests']+[dict(seed='optimal',init=U[:,-1])]:
        z=trial['init']/np.linalg.norm(trial['init'])
        evolution=(phase*(R.T@z))@R.T
        p=abs(evolution[:,:64])**2+abs(evolution[:,64:128])**2
        q=p[np.arange(N),ids]
        print(trial['seed'],'mean',q.mean(),'unique wins',sum(q>np.sort(p,axis=1)[:,-2]+1e-10),
              'maxima including ties',sum(q>=p.max(axis=1)-1e-10))
        if 'samples' in trial:
            np.testing.assert_allclose(q,trial['samples'],rtol=0,atol=1e-9)
        else:
            assert abs(q.mean()-eig[-1])<1e-12
if __name__=='__main__':
    run()
