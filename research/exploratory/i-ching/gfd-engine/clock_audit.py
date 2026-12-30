"""Independent certificates for signed tile clocks and high-precision event timing."""
from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path
import subprocess

import numpy as np
from reference.gfd64.model import full, chi, f, c, u, T, contacts

def atan_bracket(d, count):
    # The alternating expansion of atan(1/d) lies between successive partial sums.
    s = sum(Fraction((-1)**j, (2*j+1)*d**(2*j+1)) for j in range(count))
    t = s + Fraction((-1)**count, (2*count+1)*d**(2*count+1))
    return min(s,t), max(s,t)

def timing():
    # The audit alone uses this π identity. The event solver uses no arctangents.
    l, h = atan_bracket(5, 360)
    a, b = atan_bracket(239, 110)
    lower, upper = 16*l-4*b, 16*h-4*a
    src="""
    const flow=require('./native_flow'), bbp=require('./core_clock')
    const roots=[1,16,332,384].map(n=>flow.root(n))
    const decoded=flow.decode(roots[2])
    console.log(JSON.stringify({roots,decoded,walk:bbp.walk().steps,
                                hex:bbp.hex(0,288),events:flow.events({seed:'tile'},3,.04,'signed')}))
    """
    data = node(src)
    reference = ''.join(format(int(d,16),'04b') for d in data['hex'])
    for n,root in zip([1,16,332,384],data['roots'],strict=True):
        S=1<<root['bits']
        assert Fraction(int(root['lower']),S) < lower < upper < Fraction(int(root['upper']),S)
        assert root['rate']==4 and root['integer']==3
        k=int('3'+root['digits'],8)
        assert len(root['digits'])==n and int(lower*8**n)==k==int(upper*8**n)
        assert int(root['digits'],8)==int(reference[:3*n],2)
    assert data['decoded']['closure']==332
    assert len(data['walk'])==len(data['decoded']['steps'])==332
    for r,t in zip(data['decoded']['steps'],data['walk'],strict=True):
        assert all(r[k]==v for k,v in t.items())
    for j,r in enumerate(data['events']):
        assert abs(4*r['time']-float(lower)*j)<1e-11
    print("PASS independent Machin bounds inside brackets, 384 BBP digits in octal and all 332 transitions")
    for n,m in [(4,17),(8,26),(16,53),(156,470),(192,579),(209,629),(332,1000)]:
        q=8**n
        k=int(q*lower)
        # Guaranteed error radius in the dimensionless product for this prefix.
        r1=min(lower-Fraction(k,q),Fraction(k+1,q)-upper)
        r2=min(upper-Fraction(k,q),Fraction(k+1,q)-lower)
        assert Fraction(1,2**m)<r1<=r2<Fraction(1,2**(m-1))
        print('octal places',n,'symmetric angle margin %.11g'%float(r1),'error bound 2^(-%d)'%m)

def node(code):
    return json.loads(subprocess.check_output(['node','-e',code],cwd=Path(__file__).resolve().parent))

def tiles():
    # An independent integer model using triangles at rational coordinates.
    H=full()*2
    assert np.array_equal(H,H.astype(int)) and np.array_equal(H,H.T)
    H=H.astype(int)
    P=np.zeros((132,2),int)
    P[:64,0]=P[64:128,1]=chi
    assert np.array_equal(P.T@H,np.array([[6,-4],[-4,6]])@P.T)
    assert np.array_equal(P.T@P,24*np.eye(2,dtype=int))
    pairs={tuple(sorted(r)) for r in contacts}
    fixed=np.zeros(64,bool)
    for labels in permutations(range(4)):
        p=np.array(labels)
        if np.count_nonzero(p!=np.arange(4))!=2:continue
        i=16*p[f]+4*p[c]+p[u]
        fixed|=i==np.arange(64)
        assert {tuple(sorted(i[r])) for r in contacts}==pairs
        U=np.zeros_like(H)
        ids=np.r_[i,i+64]
        U[ids,np.arange(128)]=1
        U[128,128]=1
        O=T[p].T@T
        assert not np.any(O%4)
        U[129:,129:]=O//4
        assert np.array_equal(U.T@U,np.eye(132))
        assert np.array_equal(U@H,H@U) and np.array_equal(U@P,-P)
    assert np.array_equal(fixed,chi==0)
    data=node("""
    const {Engine}=require('./engine'),flow=require('./native_flow')
    const results=[]
    for(const g of [0,1])for(const side of [0,1])for(let j=0;j<64;j++){
      const e=new Engine({seed:'tile',g})
      e.x.fill(0);e.x[64*side+j]=.75;e.reference=e.measure()
      results.push([0,.17,.7].map(t=>{
        if(t)e.step(t-e.time)
        const q=flow.projection(e,true)
        return [q.power,q.D,q.velocity].map(v=>v/e.reference.norm)
      }))
    }
    console.log(JSON.stringify(results))
    """)
    live=np.array(data).reshape(2,2,64,3,3)
    ts=np.array([0,.17,.7])
    expected=np.stack([np.ones(3),np.cos(4*ts),-4*np.sin(4*ts)],axis=1)/24
    assert np.max(abs(live[:,:,fixed,:,:]))<1e-26
    for side in range(2):
        prediction=expected*np.array([1,(-1)**side,(-1)**side])
        assert np.max(abs(live[0,side,~fixed]-prediction))<1e-12
        assert np.max(abs(live[1,side,~fixed,2,0]*24-.970533387855433))<1e-10
    print("PASS exact signed projection and stabilizers, 256 live launches including nonlinear controls")

if __name__=='__main__':
    tiles()
    timing()
