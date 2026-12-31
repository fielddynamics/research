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
times=np.array([.5,1.,1.5,2.])

def test(count,model='corner',mask=15,*,source=None,probes=None,h=.002):
    raw=check_output(['node','-e',"""
    const e=require('./core31').launch(6,Number(process.argv[1]),1,process.argv[2])
    const mask=Number(process.argv[3])
    for(let i=0;i<e.length;i++)for(let k=e.H.ptr[i];k<e.H.ptr[i+1];k++){
      const a=i%134,b=e.H.j[k]%134
      if((a<128)!==(b<128) && !(mask&(1<<(Math.min(a,b)>>4&3)))) e.H.v[k]=0
    }
    console.log(JSON.stringify([Array.from(e.H.ptr),Array.from(e.H.j),Array.from(e.H.v),e.pairs,e.cells.sites]))
    """,str(count),model,str(mask)],cwd=root)
    ptr,j,v,pairs,sites=json.loads(raw)
    n=count*134
    H=csr_matrix((v,j,ptr),shape=(n,n))
    assert (H-H.T).nnz==0
    pairs=np.asarray(pairs)
    assert len(np.unique(pairs))==pairs.size
    # Simultaneous source, six tangent vectors and six vacuum solutions.
    initial=np.zeros((n,13),complex)
    if source is None: initial[6,0]=.75
    else: initial[:64,0]=source
    for k,tile in enumerate(tiles):
        if probes is None: initial[134+tile,1+2*k:3+2*k]=[1,1j]
        else: initial[134:198,1+2*k:3+2*k]=probes[k,:,None]*np.array([1,1j])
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
    centroid=np.einsum('a,abcd->bcd',pos,power)/power.sum(axis=0)
    delta=(centroid[0]-centroid[1]).reshape(3,4,5)
    acc=delta@np.array([-1,16,-30,16,-1])/(12*h*h)
    if source is None and probes is None and model=='corner' and mask==15:assert acc[0,1]>0>acc[1,1] and acc[0,2]<0<acc[1,2]
    free_error=float(np.max(np.abs(centroid[1,1]-centroid[1,2])))
    if probes is None: assert free_error<1e-11
    if source is None and probes is None and mask==1:assert acc[1,1]<0<acc[2,1]
    return {'matchedVacuumError':free_error,'count':count,'model':model,'mask':mask,'drift':float(drift),'acc':acc.tolist()}

if __name__=='__main__':
    meta=json.loads((root/'data33/acceleration.json').read_text())
    expected=np.array([[r['acc'] for r in meta['rows'] if r['tile']==tile] for tile in tiles[:2]]+
                      [[r['acc'] for r in meta['mirror']]])
    small=test(5)
    err=float(np.max(np.abs(np.array(small['acc'])-expected)))
    print('5 cells, maximum acceleration residual',err,small,flush=True)
    assert err<1e-6
    large=test(17)
    print('17 cells',large)
    controls=[test(5,'lift'),test(5,'corner',1),test(5,'corner',14)]
    for r in controls: print(r['model'],r['mask'],[v[1] for v in r['acc']])
    te=np.array([[r['acc'] for r in rows] for rows in meta['timeOnly']])
    control_err=float(np.max(np.abs(te-np.array(controls[1]['acc'])[1:])))
    assert control_err<1e-6
    print('TIME-only maximum residual',control_err)
    data={'timeOnlyError':control_err,'tiles':tiles,'times':times.tolist(),'h':.002,'maxError':err,'runs':[small,large,*controls]}
    path=root/'data33/tangent.json'
    if '--write' in sys.argv:
        path.write_text(json.dumps(data,indent=2)+'\n')
    saved=json.loads(path.read_text())
    assert len(saved['runs'])==len(data['runs'])
    for a,b in zip(data['runs'],saved['runs']):
        np.testing.assert_allclose(a['acc'],b['acc'],rtol=1e-5,atol=2e-9)
