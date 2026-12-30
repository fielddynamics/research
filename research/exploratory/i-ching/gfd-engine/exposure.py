"""Build an octal digit detector from the live 528-amplitude chain traces."""
from itertools import permutations, product
import json
from pathlib import Path
import subprocess

import numpy as np
import sympy as sp

def measure():
    js = """
    const clock=require('./core_clock')
    const rows=[]
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++){
      if(i===j||j===k)continue
      rows.push([[i,j,k],clock.chain([i,j,k]).map(v=>[v.x,v.y])])
    }
    console.log(JSON.stringify([rows,clock.walk().steps.map(s=>s.digit)]))
    """
    rows,digits=json.loads(subprocess.check_output(['node','-e',js],cwd=Path(__file__).parent))
    signals=np.zeros((8,8,161),complex)
    assert len(rows)==36 and len(digits)==332
    for triple,trace in rows:
        a,b=(sum(((v>>j)&1)<<(2-i) for i,v in enumerate(triple)) for j in (1,0))
        x,y=np.asarray(trace).T
        signals[a,b]=x+1j*y
    ref=signals[1,2]  # ports 012
    t=int(np.argmax(np.abs(ref)))
    assert abs(ref[t])>.0018
    # Infer signed graph from one complex sample. Check every time separately.
    orientation=np.rint((signals[:,:,t]/ref[t]).real).astype(int)
    assert np.count_nonzero(orientation)==24 and abs(orientation).max()==1
    residual=np.max(abs(signals-orientation[:,:,None]*ref))
    assert residual<1e-13
    print('PASS 36 live chains, reference t =',t/20,'all-time max residual',residual)
    C=sp.Matrix([[int(orientation[a,(a+d)%8]) for d in range(8)] for a in range(8)])
    X=sp.Matrix([[int(orientation[a,a^d]) for d in range(8)] for a in range(8)])
    return C,X,digits,signals,ref

def check():
    C,X,digits,signals,ref=measure()
    b=sp.Matrix([0,4,0,0,-2,-1,-1,0])
    assert C.rank()==5 and X.rank()==2 and X.row_join(b).rank()==3
    # Columns of Z in binary mask order 1,x,y,xy,z,xz,yz,xyz.
    Z=sp.Matrix([[int((d&m)==m) for m in range(8)] for d in range(8)])
    assert C*Z[:,:2]==sp.zeros(8,2)
    L=C*Z[:,[2,4,3,5,6]]
    assert L[1:6,:].det()!=0
    assert L[[6,3,4],:]==sp.Matrix([[0,0,1,0,0],[0,0,0,-1,0],[0,0,0,1,-1]])
    g=sp.Matrix([7,11,0,0,5,9,6,6])
    assert Z.inv()*g==sp.Matrix([7,4,-7,-4,-2,0,8,0])
    assert C*g==4*b
    for parity in (0,1):
        assert min(g[parity::2,0])==0
    raw=np.stack([signals[a,(a+d)%8] for a,d in product(range(8),repeat=2)]).reshape(8,8,-1)
    observed=np.einsum('adt,d->at',raw,np.array(g,dtype=float).ravel())
    err=np.max(abs(observed-4*np.array(b,dtype=float)*ref))
    assert err<1e-12
    print('PASS weighted raw complex read, max residual',err)
    routes=[]
    V=[]
    for i,j,k in permutations((1,2,4)):
        path=(i,j,i+j,7-i)
        v=sp.zeros(8,1)
        for a,n in zip(path,[4,-2,-1,-1]):v[a]=n
        V.append(v)
        fit=L[:,[0,1,2,4]].row_join(v).rank()==4
        assert fit==(v[3]==0)
        if fit:routes.append(''.join(map(str,path)))
    assert routes==['1456','2465']
    assert C.row_join(sp.Matrix.hstack(*V)).rank()==5
    assert sp.Matrix.hstack(*V)*sp.Matrix([1,-1,-1,1,1,-1])==sp.zeros(8,1)
    assert [r for r in routes if list(r)==sorted(r)]==['1456']
    print('PASS six route columns, adjacent interactions select',routes,'increasing 1456')
    R=sp.Matrix(8,8,lambda a,d:int(int(a)==(-int(d))%8))
    P=sp.eye(8)[:,::-1]
    assert P*C==C*R
    assert ((b-P*b)/2).dot((b-P*b)/2)==15 and b.dot(b)==22
    assert C*(g+R*g)/8==(b+P*b)/2
    print('PASS symmetric digit weights have relative error at least sqrt(15/22)')
    hist=sp.Matrix([digits.count(i) for i in range(8)])
    assert C*hist==sp.Matrix([0,21,1,5,-6,-16,-5,0])
    assert C*sp.ones(8,1)==sp.zeros(8,1)
    q=sp.Symbol("q")
    assert sp.expand((C*sp.Matrix([q**j for j in range(8)]))[3]-q**2*(q-1)*(1-q**4))==0
    prefix=sp.zeros(8,1)
    for d in digits:
        prefix+=C[:,d]
        if any(prefix):
            assert b.row_join(prefix).rank()==2
    print('PASS no nonzero proportional read among the first 332 digit histogram prefixes')
if __name__=='__main__':
    check()
