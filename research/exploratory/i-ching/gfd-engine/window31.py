"""Reproduce and independently decompose all 12 bond currents on a common grid."""
import sys, subprocess, json
from pathlib import Path
from itertools import combinations
import numpy as np

def run(folder, regenerate):
    folder.mkdir(parents=True,exist_ok=True)
    edges=[(i,j) for i,j in combinations(range(6),2) if j-i!=3]
    B=np.array([np.eye(6)[i]-np.eye(6)[j] for i,j in edges])
    P=np.eye(12)-B@np.linalg.pinv(B)
    assert np.linalg.matrix_rank(P,tol=1e-10)==7
    out={}
    for model in ['native','lift','oct','corner']:
        for seed in ['base','off']:
            key=model+'-'+seed
            path=folder/(key+'.csv')
            if regenerate:
                with path.open('w') as f:
                    subprocess.run(['node','observe31.js',model,seed,'8000','.01'],check=True,stdout=f)
            x=np.genfromtxt(path,names=True,delimiter=',')
            np.testing.assert_allclose(x['t'],np.arange(8001)*.01,atol=1e-9,rtol=0)
            for col in x.dtype.names:
                if col!='winding':assert np.all(np.isfinite(x[col]))
            J=np.stack([x['J%d%d'%(i,j)] for i,j in edges],axis=1)
            np.testing.assert_allclose(np.linalg.norm(J@P,axis=1),x['cycle'],atol=2e-13,rtol=0)
            np.testing.assert_allclose(x['corePower'],x['scalar']+x['vector']+x['dark'],atol=1e-13)
            drift=lambda col: float(np.max(abs(x[col]-x[col][0])))
            peak=lambda col: float(np.max(abs(x[col])))
            n=x[:-1]
            row=dict(normError=drift('power'),energyError=drift('energy'),peakCycle=peak('cycle'),
                     peakCore=peak('corePower'),peakDark=peak('dark'),peakDrive=peak('drive'),
                     meanCycle=float(np.mean(n['cycle'])),windingCount=int(np.sum(n['positive']+n['negative']>0)),
                     cycleCount=int(np.sum(n['cycle']>1e-8)),peakTimeLoop=max(peak('loopA'),peak('loopB')))
            out[key]=row
            assert row['normError']<1e-9 and row['energyError']<1e-5
    return out

if __name__=='__main__':
    source=Path(sys.argv[2]) if '--from-runs' in sys.argv else Path('../scratch/core31')
    print(json.dumps(run(source,'--from-runs' not in sys.argv),indent=2))
