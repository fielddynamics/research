"""Invariance under the native nonlinear contact and independent trajectory test."""
import json
from pathlib import Path
import subprocess
from fractions import Fraction
import numpy as np
from scipy.integrate import solve_ivp
from transfer31 import pairs
from hybrid35 import check


def rational_rank(rows):
    pivots={}
    for row in rows:
        a=list(map(Fraction,row))
        for k in range(len(a)):
            if not a[k]:continue
            if k not in pivots:
                pivots[k]=[x/a[k] for x in a]
                break
            a=[x-a[k]*y for x,y in zip(a,pivots[k])]
    return len(pivots)


def certify(columns,signs):
    # Last row is the coefficient of the unit scalar core.
    B=np.column_stack(columns)
    assert rational_rank(B)==13
    supports=[]
    for chamber in (0,1):
        ij=pairs[12*chamber:12*(chamber+1)]
        block=np.zeros((129,2),dtype=int)
        block[ij.ravel(),0]=1
        block[ij.ravel(),1]=signs[ij.ravel()%64]
        assert np.array_equal(block[ij,1].sum(axis=1),np.zeros(12))
        assert np.array_equal(block.T@block,24*np.eye(2))
        # Each restriction lies in the two-column span and the columns
        # themselves already belong to the exact cyclic space.
        projection=block@(block.T@B)
        assert np.array_equal(projection[ij.ravel()],24*B[ij.ravel()])
        assert rational_rank(np.column_stack([B,block]))==13
        supports.append(block)
    return supports


def experiment(columns,signs,frame,h,x,y):
    supports=certify(columns,signs)
    U=[]
    for a in supports:
        v=frame[:128].T@a[:128]/np.sqrt(24)
        check(v.T@v,np.eye(2))
        U.append(v)
    def rhs(t,q):
        f=h@q
        for v in U:
            pair=v.T@q
            r=np.linalg.norm(pair)/np.sqrt(24)
            assert r<1
            f=f+r/(1-r)*(v@pair)
        return -1j*f
    code="""
    const e=require('./core31').launch(6,1,1,'corner')
    const [x,y]=JSON.parse(process.argv[1])
    e.x.set(x);e.y.set(y)
    const rows=[]
    for(let j=1;j<=400;j++){
      e.step(.02)
      if(j%50===0)rows.push([Array.from(e.x),Array.from(e.y)])
    }
    console.log(JSON.stringify(rows))
    """
    times=np.arange(1.,9.)
    records=[]
    for name,a,b in [('signed',.75,0.),('symmetric',0.,.75),('mixed',.45,.60j)]:
        u=np.zeros(134,complex)
        u[:64]=(a*x+b*y)/np.sqrt(384)
        q=frame.T@u
        check(frame@q,u)
        sol=solve_ivp(rhs,[0,8],q,method='DOP853',t_eval=times,atol=1e-14,rtol=1e-12)
        assert sol.success
        full=np.array(json.loads(subprocess.check_output(['node','-e',code,
            json.dumps([u.real.tolist(),u.imag.tolist()])],cwd=Path(__file__).resolve().parent)))
        fields=full[:,0]+1j*full[:,1]
        err=np.linalg.norm(fields-(frame@sol.y).T,axis=1)
        assert err.max()<1e-8
        assert np.max(np.abs(fields[:,128:]-fields[:,128,None]))<1e-11
        frac=np.sum(abs(fields[:,64:128])**2,axis=1)/.75**2
        records.append(dict(test=name,maxError=err.max(),B=frac.tolist()))
    return records


def spatial(frame,x,y,columns):
    """Test whether direct sums of the isolated reduction survive assembly."""
    code="""
    const s=require('./sectors34')
    const e=require('./core31').launch(6,5,1,'corner')
    e.x.fill(0);e.y.fill(0);e.x.set(JSON.parse(process.argv[1]))
    const {v,j,ptr}=e.H
    const launch=Array.from(e.x,(_,i)=>{
      let a=0
      for(let k=ptr[i];k<ptr[i+1];k++)a+=v[k]*e.x[j[k]]
      return a
    })
    const interfaceWeights=e.interfaces.flat().map(([a,b,v])=>[a,b,Math.round(9*v)])
    if(!e.interfaces.flat().every(([a,b,v])=>Math.abs(9*v-Math.round(9*v))<1e-12)) throw Error('noninteger link')
    const loops=[0,0,0,0,0]
    for(let k=0;k<400;k++){
      e.step(.02)
      for(let i=0;i<5;i++)if(s.loopCount(e,i))loops[i]++
    }
    console.log(JSON.stringify({launch,loops,interfaceWeights}))
    """
    # Orthogonalize in exact rational arithmetic. The final scalar coordinate
    # replaces the six equal axial amplitudes in the isolated subspace.
    basis=[]
    for q in columns:
        r=np.array(list(map(Fraction,q)),dtype=object)
        for u in basis:r-=u*((u@r)/(u@u))
        basis.append(r)
    rows=[]
    for label,z in [('signed',x),('symmetric',y)]:
        init=(.75*z/np.sqrt(384)).tolist()
        out=json.loads(subprocess.check_output(['node','-e',code,json.dumps(init)],
                         cwd=Path(__file__).resolve().parent))
        v=np.array(out['launch']).reshape(5,134)[1:]
        residual=v-(v@frame)@frame.T
        exact=np.zeros((4,134),int)
        for i,j,w in out['interfaceWeights']:
            if i>j:i,j=j,i
            assert i<134<=j
            if i<64:exact[j//134-1,j%134]+=w*z[i]
        check(v,exact*.75/(9*np.sqrt(384)))
        assert not exact[:,128:].any()
        total=Fraction(int(np.sum(exact**2)),81*384)
        kept=Fraction(0)
        for raw in exact:
            for u in basis:
                kept+=(u@raw[:129].astype(object))**2/(u@u*81*384)
        assert total==Fraction(4,9) if label=='signed' else total==Fraction(1,12)
        assert kept/total==Fraction(1,4)
        check(np.sum(residual**2)/.75**2,float(total-kept))
        assert not any(out['loops'])
        rows.append(dict(test=label,loops=out['loops'],escapeCoeff=np.sum(residual**2)/.75**2,
                         neighborCoeff=np.sum(v**2)/.75**2))
    return rows
