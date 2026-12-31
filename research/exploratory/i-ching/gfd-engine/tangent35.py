"""Independent time integration of the exact real-linear response to the A012 source."""
import json
import sys
from pathlib import Path
from subprocess import check_output
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import csr_matrix

root=Path(__file__).resolve().parent
tiles=[1,6,7]
times=np.array([2.,4.,6.,8.])

def test(count,active,h=.004):
    raw=check_output(['node','-e',"""
    const e=require('./core31').launch(6,Number(process.argv[1]),1,'corner')
    const active=Number(process.argv[2])
    for(let i=0;i<e.length;i++)for(let k=e.H.ptr[i];k<e.H.ptr[i+1];k++){
      const j=e.H.j[k],n=Math.floor(i/134)
      if(n>=2&&n<=4&&i!==j&&i%134>=128&&j%134>=128&&!(active&(1<<(n-2))))e.H.v[k]=0
    }
    console.log(JSON.stringify([Array.from(e.H.ptr),Array.from(e.H.j),Array.from(e.H.v),e.pairs,e.cells.sites]))
    """,str(count),str(active)],cwd=root)
    ptr,j,v,pairs,sites=json.loads(raw)
    n=count*134
    H=csr_matrix((v,j,ptr),shape=(n,n))
    assert (H-H.T).nnz==0
    pairs=np.asarray(pairs)
    assert len(np.unique(pairs))==pairs.size
    # Simultaneous source, six tangent vectors and six vacuum solutions.
    initial=np.zeros((n,13),complex)
    initial[[6,13,11],0]=.75/np.sqrt(3)
    for k,tile in enumerate(tiles):
        initial[134+tile,1+2*k:3+2*k]=[1,1j]
    initial[:,7:]=initial[:,1:7]
    def rhs(t,flat):
        z=flat.reshape(n,13)
        f=H@z
        q=z[pairs,0]
        r=np.sqrt(np.sum(abs(q)**2,axis=1)/2)
        assert r.max()<1
        dq=z[pairs,1:7]
        dr=np.sum((q.conj()[:,:,None]*dq).real,axis=1)/np.maximum(2*r[:,None],1e-100)
        u=r/(1-r)
        f[pairs,0]+=q*u[:,None]
        f[pairs,1:7]+=dq*u[:,None,None]+q[:,:,None]*dr[:,None,:]/(1-r)[:,None,None]**2
        return -1j*f.ravel()
    grid=(times[:,None]+h*np.arange(-2,3)).ravel()
    sol=solve_ivp(rhs,(0,grid[-1]),initial.ravel(),t_eval=grid,method='DOP853',rtol=2e-12,atol=1e-14)
    assert sol.success
    u=sol.y.reshape(count,134,13,-1)
    drift=np.max(abs((abs(u[:,:,0])**2).sum(axis=(0,1))-.75**2))
    assert drift<1e-10
    power=(abs(u[:,:,1:])**2).sum(axis=1).reshape(count,2,3,2,-1).mean(axis=3)
    pos=1-np.asarray(sites).sum(axis=1)/3
    sets=[[0],[1],[2],[1,2],[0,1,2]]
    out=[]
    for ix in sets:
        sums=power[:,:,ix].sum(axis=2)
        cent=np.einsum('i,ijk->jk',pos,sums)/sums.sum(axis=0)
        d=(cent[0]-cent[1]).reshape(4,5)
        out.append(d@np.array([-1,16,-30,16,-1])/(12*h*h))
    return np.array(out)

def run():
    records=[]
    for n in (5,17):
        response={i:test(n,i) for i in (range(8) if n==5 else [0,7])}
        total=response[7]-response[0]
        print(n,'combined',total,flush=True)
        row=dict(cells=n,combined=total.tolist(),cases={str(i):a.tolist() for i,a in response.items()})
        if n==5:
            third=sum((-1)**(3-bin(i).count('1'))*a for i,a in response.items())
            row['interaction']=third.tolist()
            print('triple difference',third,flush=True)
            refined={i:test(n,i,.002) for i in range(8)}
            fine=refined[7]-refined[0]
            third2=sum((-1)**(3-bin(i).count('1'))*a for i,a in refined.items())
            row['interactionStencil']=float(np.max(abs(third2-third)))
            assert row['interactionStencil']<2e-9
            row['stencil']=float(np.max(abs(total-fine)))
            assert row['stencil']<1e-7
        records.append(row)
    return records
if __name__=='__main__':
    rows=run()
    path=root/'data35/tangent.json'
    if '--write' in sys.argv:path.write_text(json.dumps(rows,indent=2)+'\n')
    saved=json.loads(path.read_text())
    assert len(rows)==len(saved)==2
    for r,s in zip(rows,saved):
        np.testing.assert_allclose(r['combined'],s['combined'],atol=1e-8)
        if r['cells']==5:np.testing.assert_allclose(r['interaction'],s['interaction'],atol=2e-9)
