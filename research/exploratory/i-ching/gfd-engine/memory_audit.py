"""Check the impulse solver, atlas and stationary current from independent operators."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import csv
from math import comb, factorial, prod
from pathlib import Path
import subprocess
import json
import argparse
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
import sympy as sp
from reference.gfd64.model import full, chi, contacts, standard
from interface_audit import ROOT, addresses, sections, overlap, W9

def js(program):
    return json.loads(subprocess.check_output(['node','-e',program],cwd=ROOT))

def close(a,b,tol=2e-12):
    np.testing.assert_allclose(a,b,atol=tol,rtol=0)

E=np.zeros((132,36))
E[:128,:32]=np.kron(np.eye(32),np.ones((4,1))*.5)
E[128:,32:]=np.eye(4)
F=np.kron(np.eye(2),E)
Q=np.eye(264)-F@F.T
def matrix(port,law):
    H=np.kron(np.eye(2),full())
    w=overlap(sections(port))/9 if law=='resolved' else np.kron(W9,np.ones((4,4)))/36
    i,j=addresses(port,0),132+addresses(port,1)
    H[np.ix_(i,j)]=-w
    H[np.ix_(j,i)]=-w.T
    return H

def history():
    # Give one sampler two previously unseen fields, including arbitrary initial detail.
    for law,port,dt in [('resolved',0,.05),('resolved',3,.025),('uniform',2,.05)]:
        data=js(f"""
const M=require('./memory')
const k=M.kernel({{count:2,port:{port},interface:'{law}'}},20,{dt})
const xy=z=>[[...z.x],[...z.y]]
const trials=[0,1].map(kind=>{{
 const z={{x:Float64Array.from({{length:264}},(_,i)=>Math.cos(.39*i)/16),
           y:Float64Array.from({{length:264}},(_,i)=>Math.sin(.81*i)/16)}}
 if(!kind)for(let i=0;i<264;i++)if(i%132<128)for(const a of [z.x,z.y])a[i]=a[i&~3]
 const input=k.prepare(z)
 return [xy(z),k.solve(input).map(xy),k.solve(input,0).map(xy)]
}})
console.log(JSON.stringify([trials,[0,1,7,19].map(j=>xy(k.matrices[j]))]))""")
        H=matrix(port,law)
        d,V=eigh(H)
        U=(V*np.exp(-1j*d*dt))@V.T
        impulse=F
        for j in range(20):
            image=U@impulse
            if j in [0,1,7,19]:
                r,i=np.array(data[1].pop(0)).reshape(2,72,72)
                close((r+1j*i).T,F.T@image)
            impulse=Q@image
        for (x,y),run,short in data[0]:
            z=np.array(x)+1j*np.array(y)
            target=(np.exp(-1j*np.outer(np.arange(21)*dt,d))*(V.T@z))@(V.T@F)
            pred=np.asarray(run)[:,0]+1j*np.asarray(run)[:,1]
            cut=np.asarray(short)[:,0]+1j*np.asarray(short)[:,1]
            close(pred,target)
            assert np.linalg.norm(target-cut)>.01
        print('PASS sampled memory, uniform and complex mixed inputs, 4 impulse matrices',law,port,dt)
    # Check the continuous kernel and sign directly by spectral quadrature on a mixed state.
    H=matrix(0,'resolved')
    D=Q@H@Q
    B=F.T@H@Q
    C=B.T
    A=F.T@H@F
    close(B@C,F.T@H@H@F-A@A)
    rng=np.random.default_rng(321)
    z=rng.normal(size=264)+1j*rng.normal(size=264)
    z/=np.linalg.norm(z)
    d,V=eigh(H)
    h,W=eigh(D)
    Bv=B@W
    def field(t):
        return V@(np.exp(-1j*d*t)*(V.T@z))
    times,weights=np.polynomial.legendre.leggauss(48)
    for t in (.1,1,3):
        p=F.T@field(t)
        free=Bv@(np.exp(-1j*h*t)*(W.T@Q@z))
        integral=sum(w*t/2*(Bv@(np.exp(-1j*h*(t-s))*(Bv.T@(F.T@field(s)))))
                     for s,w in zip(t*(times+1)/2,weights))
        close(-1j*A@p-1j*free-integral,-1j*F.T@H@field(t))
    print('PASS continuous memory equation including initial detail and second moment')

def nonlinear():
    # Check the two nonlinear terms against an independently integrated trajectory.
    H=full()
    Q1=np.eye(132)-E@E.T
    B=E.T@H@Q1
    d,V=eigh(Q1@H@Q1)
    pairs=np.vstack([contacts,contacts+64])
    z0=np.r_[np.zeros(64),standard(),np.zeros(4)].astype(complex)
    def N(z):
        a=np.zeros_like(z)
        r=np.sqrt(np.mean(abs(z[pairs])**2,axis=1))
        assert max(r)<1
        a[pairs]=z[pairs]*(r/(1-r))[:,None]
        return a
    def rhs(_,z):
        return -1j*(H@z+N(z))
    T=.75
    solution=solve_ivp(rhs,(0,T),z0,dense_output=True,method='DOP853',atol=2e-14,rtol=2e-13)
    assert solution.success
    z=solution.sol(T)
    nodes,w=np.polynomial.legendre.leggauss(80)
    q=np.zeros_like(z)
    delayed=np.zeros_like(z)
    for s,weight in zip((nodes+1)*T/2,w*T/2):
        v=solution.sol(s)
        prop=-1j*weight*np.exp(-1j*(T-s)*d)
        q+=V@(prop*(V.T@(Q1@H@E@(E.T@v))))
        delayed+=V@(prop*(V.T@(Q1@N(v))))
    close(q+delayed,Q1@z,2e-10)
    pred=E.T@H@E@(E.T@z)+B@(q+delayed)+E.T@N(z)
    close(pred,1j*E.T@rhs(T,z),2e-10)
    assert np.linalg.norm(B@delayed)>1e-3
    assert np.linalg.norm(E.T@N(z))>1e-3
    print('PASS nonlinear Duhamel identity, delayed contact contribution norm',np.linalg.norm(B@delayed))

def stationary():
    H=sp.Matrix((2*full()).astype(int))/2
    basis=sp.Matrix.hstack(*(H-5*sp.eye(132)).nullspace())
    assert basis.cols==6
    assert sp.Matrix((2*E.T).astype(int))*basis==sp.zeros(36,6)
    P=basis*(basis.T*basis).inv()*basis.T
    x,y=P[:,70],P[:,67]
    assert x.dot(x)+y.dot(y)==sp.Rational(35,192)
    loop=[68,70,67,73,72,75,65,78,76,77,66,71]
    # Does the signed Pascal state participate in any stationary face current?
    signed=sp.Matrix(np.r_[chi,-chi,[0]*4])
    assert H*signed==5*signed
    restrictions=[]
    for side in [0,1]:
        for f in range(4):
            cycle=[side*64+((k-64)^(21*f)) for k in loop]
            R=sp.zeros(132)
            for i,j in zip(cycle,cycle[1:]+cycle[:1]):
                R[i,j]=-2*H[i,j]
                R[j,i]=2*H[i,j]
            assert signed.T*R*basis==sp.zeros(1,6)
            restrictions.append(basis.T*R*basis)
            assert restrictions[-1].rank()==4
    rank=sp.Matrix.vstack(*restrictions).rank()
    assert rank==5
    print('PASS exact Pascal sign current cancellation, 8 restricted loop forms of rank 4, joint rank',rank)
    J=sum(-2*H[i,j]*(x[i]*y[j]-x[j]*y[i]) for i,j in zip(loop,loop[1:]+loop[:1]))
    assert J==sp.Rational(7,384) and J/(x.dot(x)+y.dot(y))==sp.Rational(1,10)
    data=js("""const C=require('./circulation'),p=C.pair()
console.log(JSON.stringify([[...p.x],[...p.y],C.circulation[1].run().series[0].values]))""")
    for got,want in zip(data[:2],[x,y]):
        close(got,np.asarray(want,float).flatten())
    z=np.r_[np.asarray(x+sp.I*y,complex).ravel(),np.zeros(132)]
    z/=np.linalg.norm(z)
    H=matrix(0,'resolved')
    d,V=eigh(H)
    Z=(np.exp(-1j*np.outer(np.arange(121)/10,d))*(V.T@z))@V.T
    i,j=np.array(loop),np.roll(loop,-1)
    close(data[2],-2*np.imag((Z[:,i].conj()*H[i,j]*Z[:,j]).sum(1)))
    close(100*np.max(np.linalg.norm(Z[:,132:],axis=1)**2),21.914,.001)
    close(100*np.max(np.linalg.norm(Z@F,axis=1)**2),.832,.001)
    seed=js("""const {Engine}=require('./engine')
const a=new Engine({seed:'hidden',count:2})
const b=Engine.from(a.snapshot()),u=new Engine({seed:'hidden',count:2,interface:'uniform'})
b.step(1);u.step(12)
console.log(JSON.stringify([[...a.x],[...a.y],b.measure().cells[1],u.measure().cells[1]]))""")
    close(np.array(seed[0])+1j*np.array(seed[1]),z)
    close(seed[2],np.linalg.norm(Z[10,132:])**2)
    close(seed[3],0)
    print('PASS exact energy-5 eigenspace, dimension 6, invisible to all parents, normalized current 1/10 and two-cell trace')

def atlas(research):
    rows=js("console.log(JSON.stringify(require('./circulation').pascal()))")
    with (ROOT/'reference/gfd64/atlas.csv').open() as f:
        ref={r['address']:r for r in csv.DictReader(f)}
    assert len(rows)==len(ref)==len(set(r['tile'] for r in rows))==64
    assert [sum(r['bits'].count('1')==i for r in rows) for i in range(7)]==[comb(6,i) for i in range(7)]
    for j,r in enumerate(rows):
        w=r['word']
        a=ref[w]
        assert a['lower_bits']+a['upper_bits']==r['bits']==format(j,'06b')
        assert int(a['chi'])==r['sign']==chi[r['tile']]
        assert r['hits']==4-len(set(w))
        powers=[sum(4>>k for k,v in enumerate(w) if v==str(i)) for i in range(4)]
        assert int(a['C'])==r['weight']==factorial(7)//prod(map(factorial,powers))
    assert sum(r['weight']==105 for r in rows)==24
    close(E.T@np.r_[chi,-chi,np.zeros(4)],0,0)
    if research:
        path=research/'research/exploratory/i-ching/pascal-synthesis/concordance.csv'
        with path.open() as f:
            for r,a in zip(rows,csv.DictReader(f),strict=True):
                assert (r['bits'],r['word'],r['hits'],r['sign'],r['weight'])==(
                    a['lines_bottom_up'],a['word'],int(a['odd_mask_hits']),int(a['chi']),int(a['multinomial']))
        print('PASS upstream I Ching and Pascal concordance')
    print('PASS all 64 addresses, binomial row, 24 signed tiles and exact parent cancellation')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--research',type=Path)
    args=parser.parse_args()
    atlas(args.research)
    stationary()
    history()
    nonlinear()
