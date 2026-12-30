"""Four alternating cells in an open chain assembled from engine pair blocks."""
from itertools import product
from fractions import Fraction
from math import factorial
import json
from pathlib import Path
import subprocess
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from reference.gfd64.model import f,c,u,chi,parity

def pair_blocks(routing):
    script="""
    const {Engine}=require('./engine')
    const blocks=[0,1,2,3].map(port=>{
      const e=new Engine({count:2,port,interface:process.argv[1]})
      const {ptr,j,v}=e.H
      return [[...v],[...j],[...ptr]]
    })
    console.log(JSON.stringify(blocks))
    """
    data=json.loads(subprocess.check_output(['node','-e',script,routing],
                                             cwd=Path(__file__).resolve().parent))
    pairs=[sparse.csr_matrix(tuple(x),shape=(264,264)) for x in data]
    H=pairs[0][:132,:132]
    for p in pairs:
        assert (p-p.T).nnz==(p[:132,:132]-H).nnz==(p[132:,132:]-H).nnz==0
    return H,[p[:132,132:] for p in pairs]

def chain(blocks,ports):
    h,v=blocks
    a,b,c=ports
    return sparse.bmat([[h,v[a],None,None],[v[a].T,h,v[b].T,None],
                        [None,v[b],h,v[c]],[None,None,v[c].T,h]],format='csr')

def run():
    base=(f==c)*(1+2*(u==f))
    read=np.r_[base,-base,np.zeros(4,int)]
    seed=np.r_[np.zeros(64,int),chi,np.zeros(400,int)]
    for kind in ['resolved','uniform']:
        blocks=pair_blocks(kind)
        for ports in [(0,1,2),(0,1,0)]:
            H=chain(blocks,ports)
            z=expm_multiply(-1j*H,seed/np.sqrt(24),start=0,stop=8,num=161)
            assert np.max(abs(np.linalg.norm(z,axis=1)-1))<1e-10
            result=abs(z.reshape(161,4,132)@read)/np.sqrt(96)
            print(kind,ports,result.max(axis=0))
            code="console.log(JSON.stringify(require('./core_clock').chain(JSON.parse(process.argv[1]),process.argv[2])))"
            live=json.loads(subprocess.check_output(['node','-e',code,json.dumps(ports),kind],
                                                    cwd=Path(__file__).resolve().parent))
            actual=np.array([s['x']+1j*s['y'] for s in live])
            np.testing.assert_allclose(actual,z[:,-132:]@read/np.sqrt(96),atol=1e-13,rtol=0)
            if kind=='resolved' and ports[-1]==2:
                assert .00184<result.max()<.00185
            else:
                assert result.max()<1e-12
        checks=0
        for ports in product(range(4),repeat=3):
            a,b,d=ports
            if a==b or b==d:continue  # immediate backtrack revisits an existing site
            orientation=parity((a,b,d,a^b^d))
            H=chain(blocks,ports)
            M=36*H
            assert np.max(abs(M.data-M.data.round()))<1e-11
            M.data=np.rint(M.data)
            M=M.astype(np.int64).tocoo()
            edges=list(zip(M.row.tolist(),M.col.tolist(),M.data.tolist()))
            def times(x):
                y=[0]*len(x)
                for i,j,v in edges:y[i]+=v*x[j]
                return y
            z=seed.tolist()
            out=[None]*4
            for n in range(16):
                for i in range(4):
                    val=sum(int(v)*w for v,w in zip(read,z[132*i:132*(i+1)]))
                    if val and out[i] is None: out[i]=(n,val)
                if n<=8:
                    signed=sum(int(v)*(z[396+i]-z[460+i]) for i,v in enumerate(chi))
                    expected=Fraction(256,27) if n==8 and kind=='resolved' and orientation else 0
                    if orientation:
                        assert Fraction(signed,36**n)==expected
                z=times(z)
            if kind=='resolved' and orientation:
                assert [item[0] for item in out]==[15,12,9,8]
                assert Fraction(out[3][1],36**8*48*factorial(8))==orientation*Fraction(2,229635)
            else:
                assert out==[None]*4
            checks+=1
        assert checks==36
        print('PASS',kind,checks,'non-backtracking triples through order 15')
    print('PASS end amplitude C2 = (2/229635) chi t^8 + O(t^9), C2/S5 tends to 16 chi/(9 sqrt(2)) on every resolved distinct triple')
if __name__=='__main__':run()
