"""A single physical receiver at the opposite vertex of a six-bond loop."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from records19 import lattice,launch,force,audit,distances,minimum,POWER
from clock18_data import compare

def run(depth=3,cut=None,end=8,rtol=3e-10):
    xyz,_,h,pairs=lattice(depth)
    assert (xyz[[6,9,21]]==[[2,0,2],[2,-2,0],[3,-1,1]]).all()
    if cut is not None:
        assert cut in [6,9]
        q=h.tocoo()
        a,b=q.row//132,q.col//132
        keep=~(((a==cut)&(b==21))|((a==21)&(b==cut)))
        assert not np.all(keep)
        from scipy.sparse import csr_matrix
        h=csr_matrix((q.data[keep],(q.row[keep],q.col[keep])),shape=h.shape)
        assert (h-h.T).nnz==0
    z=launch(depth,range(8))
    times=np.linspace(0,end,20*end+1)
    def rhs(t,y):
        return -1j*force(y.reshape(z.shape),h,pairs).ravel()
    sol=solve_ivp(rhs,(0,end),z.ravel(),t_eval=times,method='DOP853',rtol=rtol,atol=rtol*.001)
    assert sol.success
    for j in range(0,len(times),20):
        audit(sol.y[:,j].reshape(z.shape),h,pairs)
    a=sol.y.T.reshape(len(times),len(xyz),132,8)[:,21,:128]/np.sqrt(POWER)
    b=a.reshape(len(times),32,4,8).sum(axis=2)/2
    result={'t':times.tolist()}
    for k,y in [('child',a),('parent',b)]:
        m=minimum(distances(y),range(8))
        result[k]=m.tolist()
        print(depth,cut,k,'max',m.max(),'first',[next((float(t) for t,v in zip(times,m) if v>2*e),None) for e in (.001,.005,.01)],flush=True)
    return result

def check(data,size):
    # Threshold assertions concern the 0.05 sampling grid through time 8.
    t0=6.2 if size==41 else 6.4
    for key,q in data.items():
        assert max(q['child'])<.02 and max(q['parent'])<.01
        event=next((t for t,x in zip(q['t'],q['child']) if x>.01),None)
        assert event==(t0 if key=='both' else None)
    for level in ('parent','child'):
        assert np.max(abs(np.array(data['cut6'][level])-data['cut9'][level]))<1e-8

if __name__=='__main__':
    which=sys.argv[1]
    if which=='join':
        obj={k:run(cut=c) for k,c in [('both',None),('cut6',6),('cut9',9)]}
        check(obj,41)
        path=Path('junction19_data.js')
        prefix='const Junction19='
        if '--write' in sys.argv:
            path.write_text(prefix+json.dumps(obj,allow_nan=False)+'\n')
        compare(obj,json.loads(path.read_text()[len(prefix):]))
        print('PASS native junction data')
    elif which=='depth':
        obj={k:run(depth=4,cut=c) for k,c in [('both',None),('cut6',6),('cut9',9)]}
        check(obj,83)
        path=Path('junction19_large.js')
        prefix='const JunctionLarge19='
        if '--write' in sys.argv:
            path.write_text(prefix+json.dumps(obj,allow_nan=False)+'\n')
        compare(obj,json.loads(path.read_text()[len(prefix):]))
        print('PASS larger junction data')
    else:
        raise ValueError(which)
