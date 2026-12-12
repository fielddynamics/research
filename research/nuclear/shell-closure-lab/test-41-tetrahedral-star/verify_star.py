"""Four independent neighbors of one receiver on the native diamond graph."""
from pathlib import Path
import sys
import json
import numpy as np
import sympy as sp

HERE=Path(__file__).resolve().parent
LAB=HERE.parent
sys.path.insert(0,str(LAB/'test-38-facing-ports'))
import verify_ports as src
from verify_ports import A,S,H,signs,link,save
if not __debug__:
    raise RuntimeError('Run without -O for exact checks.')


def star(k):
    M=sp.diag(*[H]*5)
    for i,s in enumerate(A,1):
        idx=slice(36*i,36*(i+1))
        M[idx,:36]=-link(s,k)
        M[:36,idx]=M[idx,:36].T
    assert M.T==M
    return M


def spectrum(k):
    M=np.array(star(k),float)
    w,V=np.linalg.eigh(M)
    cuts=np.where(np.diff(w)>1e-8)[0]+1
    blocks=np.split(np.arange(len(w)),cuts)
    assert all(np.ptp(w[g])<1e-12 for g in blocks)
    assert np.max(abs(M@V-V*w))<1e-10
    return w,V,blocks

def certificate(k):
    """Exact integer moment method. A polynomial is verified on each actual column."""
    scale={'full':9,'filtered':54}[k]
    M=sp.SparseMatrix(scale*star(k))
    assert all(t.is_Integer for t in M.values())
    columns=sp.ones(8,1).row_join(src.cell.p)
    for j in range(3):
        v=src.cell.S[:,j]
        columns=columns.row_join(v).row_join(sp.diag(*src.cell.p)*v)
    assert columns.T*columns==8*sp.eye(8)
    B=columns.col_join(sp.zeros(172,8))
    powers=[sp.SparseMatrix(B)]
    for i in range(56):
        powers.append(M*powers[-1])
    moments=[]
    for U in powers:
        Y=columns.T*U[:8,:]
        assert Y==sp.diag(Y[:2,:2],*[Y[2:4,2:4]]*3)
        moments.append(Y)
    x=sp.Symbol('x')
    polys=[]
    report=dict(scale=scale)
    for start,n,label in [(0,17,'scalar'),(2,28 if k=='full' else 19,'vector')]:
        seq=[Y[start:start+2,start:start+2] for Y in moments]
        gram=sp.Matrix(n+1,n+1,lambda i,j:seq[i+j].trace())
        basis=gram.nullspace()
        assert len(basis)==1 and basis[0][-1]==1
        coeff=basis[0]
        target=slice(0,2) if start==0 else slice(2,8)
        assert sum((a*U[:,target] for a,U in zip(coeff,powers)),
                   sp.zeros(180,2 if start==0 else 6)).is_zero_matrix
        q=sp.Poly(sum(a*x**i for i,a in enumerate(coeff)),x)
        assert q.sqf_part().degree()==n
        # Residue of (xI-M)^(-1) between the two columns in a block is N(root)/q'(root).
        N=sum((sum((coeff[i+j+1]*seq[j] for j in range(n-i)),sp.zeros(2))*x**i
               for i in range(n)),sp.zeros(2))
        assert sp.Poly(N.det(),x).rem(q).is_zero
        assert q.gcd(sp.Poly(N.trace(),x)).degree()==0
        assert q.gcd(sp.Poly(x**3-4*scale*x**2-scale**2*x+8*scale**3,x)).degree()==0
        polys.append(q)
        report[label]=dict(degree=n,polynomial_ascending=[int(a) for a in coeff],
                           projection_rank_per_root=1 if start==0 else 3)
    assert polys[0].gcd(polys[1]).degree()==0
    return report


def check_modes(k,cert):
    w,V,groups=spectrum(k)
    rows=[]
    for g in groups:
        core=V[:8,g]
        if np.linalg.norm(core)<1e-8:
            continue
        scalar=np.c_[np.ones(8),signs].T@core/8
        directions=np.array(S).T@core/8
        cross=np.array(S).T@(signs[:,None]*core)/8
        if np.linalg.norm(scalar)>1e-8:
            assert len(g)==1 and np.linalg.norm(directions)+np.linalg.norm(cross)<1e-9
            kind='scalar'
            best=0.
        else:
            assert len(g)==3 and np.linalg.matrix_rank(directions)==3
            kind='vector'
            ratio=np.vdot(directions,cross)/np.vdot(directions,directions)
            assert np.linalg.norm(cross-ratio*directions)<1e-9
            a,b=(1-ratio)**2,(1+ratio)**2
            best=(a-b)**2/(2*(a-b)**2+(a+b)**2)
            assert best<=1/3
        rows.append(dict(kernel=k,frequency=float(w[g[0]]),sector=kind,
                         core_norm_per_mode=float(np.linalg.norm(core)**2/len(g)),
                         maximum_intensity_score=float(best)))
    for sector in ('scalar','vector'):
        assert sum(r['sector']==sector for r in rows)==cert[sector]['degree']
    return rows


def run():
    report={}
    modes=[]
    for k in src.kernels:
        report[k]=certificate(k)
        rows=check_modes(k,report[k])
        modes+=rows
        print(max(rows,key=lambda r:r['maximum_intensity_score']))
    save(HERE/'modes.csv',modes)
    (HERE/'certificates.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    run()
