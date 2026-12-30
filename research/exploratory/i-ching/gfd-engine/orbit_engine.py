"""Exact Walsh and engine visibility for the seven oriented binary planes."""
import json
from pathlib import Path
import subprocess
import numpy as np
import sympy as sp
from folded import X, G, H, even
from core_team import tile
from memory_audit import E
from reference.gfd64.model import chi

def dot(a,b):
    return (a & b).bit_count() % 2

def rank(M):
    return sp.Matrix(M).rank()

def orbit_register():
    pairs=[(a,b) for a in range(8) for b in range(8)]
    atlas=np.array([tile(a,b) for a,b in pairs])
    assert sorted(atlas)==list(range(64))
    U=np.array([bool({a,b,a^b} & {0,7}) for a,b in pairs])
    assert U.sum()==40 and np.array_equal(~U,chi[atlas]!=0)
    R=[8*b+(a^b) for a,b in pairs]
    J=[8*b+a for a,b in pairs]
    W=np.array([[(-1)**(dot(a,d)+dot(b,c)) for c,d in pairs] for a,b in pairs])
    assert np.array_equal(W@W,64*np.eye(64))
    Y=np.zeros((64,8),int)  # zero index is unused
    for n in range(1,8):
        v=[j for j in range(1,8) if not dot(j,n)]
        for a,b in zip(v,v[1:]+v[:1]):
            Y[8*a+b,n]=1
            Y[8*b+a,n]=-1
        if Y[:,n]@chi[atlas]<0:
            Y[:,n]*=-1
    assert np.array_equal(Y[R],Y) and np.array_equal(Y[J],-Y)
    assert np.array_equal(Y[:,1:].T@Y[:,1:],6*np.eye(7))
    # Orbit representatives, including the fixed zero.
    reps=[min(i,R[i],R[R[i]]) for i in range(64)]
    O=np.array([[int(i==j) for j in sorted(set(reps))] for i in reps])
    assert O.shape==(64,22) and rank(O+O[J])==15
    assert rank(np.vstack((O[U],(W@O)[U])))==20
    shell=Y[:,[1,2,4,7]]
    q=chi[atlas]
    x0=X[atlas,0]
    assert np.array_equal(shell.sum(axis=1),q)
    assert np.array_equal(Y[:,7],x0)
    assert rank(np.hstack((X[atlas],shell)))==6
    assert np.array_equal(W@q,-16*x0) and np.array_equal(W@x0,-4*q)
    print('PASS 22 orbit directions, seven oriented planes, four shell planes, two shared-read null directions')
    return Y[np.argsort(atlas)]

def live(launches):
    script="""
    const {Engine}=require('./engine'),{project,norm}=require('./memory')
    const samples=JSON.parse(require('fs').readFileSync(0,'utf8')).map(row=>{
      const e=new Engine()
      e.x.set(row); e.y.fill(0); e.reference=e.measure()
      return [0,.0001,.5,1].map(t=>{
        e.step(t-e.time)
        return norm(project(e))
      })
    })
    console.log(JSON.stringify(samples))
    """
    data=json.dumps([(x/np.linalg.norm(x)).tolist() for x in launches])
    actual=np.array(json.loads(subprocess.check_output(['node','-e',script],input=data.encode(),
                          cwd=Path(__file__).resolve().parent)))
    values,basis=np.linalg.eigh(H)
    for j,t in enumerate([0,.0001,.5,1]):
        x=np.array(launches,dtype=float).T
        x/=np.linalg.norm(x,axis=0)
        obs=(E.T@basis)@(np.exp(-1j*values*t)[:,None]*(basis.T@x))
        np.testing.assert_allclose(actual[:,j],np.sum(abs(obs)**2,axis=0),atol=2e-13,rtol=0)
    np.testing.assert_allclose(actual[:2,1]/1e-8,4/3,rtol=1e-6)
    assert np.max(actual[2:])<1e-24
    print('PASS live parent power at t=1, even contrast, odd contrast, folded column and signed mode',actual[:,3])

def check():
    Y=orbit_register()
    A=(2*H).astype(int)
    P=(2*E.T).astype(int)
    assert np.array_equal(A,2*H) and np.array_equal(P,2*E.T)
    q=X.sum(axis=1)
    contrast=4*X[:,0]-q
    assert np.array_equal(G.sum(axis=1),2*q)
    assert np.array_equal(G[:,0],even(Y[:,[3,4]])@np.array([1,2]))
    assert np.array_equal(A@G[:,0],10*G[:,0]-4*q)
    assert np.array_equal(A@q,2*q)
    assert not np.any(P@G)
    projection=q-2*G[:,0]  # four times the folded projection of the contrast
    assert not np.any(G.T@(4*contrast-projection))
    assert 12*(projection@projection)==16*(contrast@contrast)
    launches=[]
    for sign in [1,-1]:
        z=even(Y)
        z[64:128]*=sign
        total=z[:,[1,2,4,7]].sum(axis=1)
        assert np.array_equal(A@total,(2 if sign==1 else 10)*total)
        diff=4*z[:,7]-total
        launches.append(diff)
        assert not np.any(P@diff)
        v=P@A@diff
        assert 3*(v@v)==4*16*(diff@diff)
        rows=[]
        ranks=[]
        for k in range(6):
            rows.append(P@z)
            ranks.append(rank(np.vstack(rows)[:,1:]))
            z=A@z
        assert ranks==[1,2,3,4,5,5 if sign==1 else 6]
        assert rank(np.vstack(rows)[:,[1,2,4,7]])==3
        print('PASS cumulative parent ranks, chamber sign',sign,ranks)
    live(launches+[G[:,0],q])

if __name__=='__main__':
    check()
