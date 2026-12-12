"""Dephase between distinct energies. Preserve coherence at equal energies."""
from pathlib import Path
from itertools import product
import sys
import json
import sympy as sp
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parent
sys.path.insert(0,str(LAB/'test-41-tetrahedral-star'))
import verify_star as star
from verify_star import src,signs,S,A,save

if not __debug__:
    raise RuntimeError('Run without -O to enable checks.')

layers=np.array([[float(sum(s)==t) for s in S] for t in [-3,-1,1,3]])
layers=layers/layers.sum(axis=1)[:,None]


def launch():
    z=np.array([1,1j,0])/np.sqrt(2)
    x=np.array(src.raw,float)@z/np.sqrt(192)
    L=np.zeros((180,4),complex)
    for j in range(4):
        L[36*(j+1):36*(j+2),j]=x
    np.testing.assert_allclose(L.conj().T@L,np.eye(4),atol=1e-14)
    return L


def response(k):
    w,V,groups=star.spectrum(k)
    L=launch()
    blocks=np.stack([V[:8,g]@(V[:,g].T@L) for g in groups])
    freqs=np.array([w[g[0]] for g in groups])
    np.testing.assert_allclose(blocks.sum(axis=0),0,atol=1e-11)
    M=np.einsum('gsa,gsb->sab',blocks.conj(),blocks)
    G=np.einsum('ls,sab->lab',layers,M)
    return freqs,blocks,M,G


def read(values):
    a,b,c,d=values.T
    J=(c+d-a-b)/2
    u=b-a
    v=d-c
    variation=J**2+(u**2+v**2)/2
    score=np.divide(J**2,variation,out=np.zeros_like(J),where=variation>1e-28)
    return J,score,variation


def profiles(G,X):
    return np.einsum('ia,lab,ib->il',X.conj(),G,X).real



def exact_response(k):
    # Project the raw neighbor launch onto the two disjoint frequency sets.
    cert=json.loads((LAB/'test-41-tetrahedral-star/certificates.json').read_text())[k]
    H=sp.SparseMatrix(cert['scale']*star.star(k))
    L=sp.SparseMatrix(sp.zeros(36,12).col_join(sp.diag(*[src.raw]*4)))
    Y=[]
    for j in range(cert['vector']['degree']):
        Y.append(L[:8,:].as_mutable())
        L=H*L
    M=[sp.zeros(12) for _ in S]
    P=sp.ones(8,1).row_join(src.cell.p)
    P=P*P.T/8
    for sector,proj in [('scalar',P),('vector',sp.eye(8)-P)]:
        c=cert[sector]['polynomial_ascending'][::-1]
        n=len(c)-1
        assert c[0]==1
        sums=[n]
        for j in range(1,2*n-1):
            sums.append(-sum(c[i]*sums[j-i] for i in range(1,min(j,n+1)))
                        -(j*c[j] if j<=n else 0))
        hankel=sp.Matrix(n,n,lambda i,j:sums[i+j])
        inv=hankel.inv(method='DM')
        data=[proj*y for y in Y[:n]]
        for i in range(8):
            B=sp.Matrix.vstack(*[v[i,:] for v in data])
            M[i]+=B.T*inv*B/192
    return M


def layers_exact(M):
    return [sum((m for s,m in zip(S,M) if sum(s)==h),sp.zeros(12))/n
            for h,n in zip((-3,-1,1,3),(1,3,3,1))]


def PD(matrix,strict):
    # Exact LDL pivots. A zero diagonal in a PSD matrix forces the entire row to vanish.
    count=0
    while matrix.rows:
        t=matrix[0,0]
        assert t.is_real and t>=0 and (not strict or t>0)
        if t==0:
            assert matrix[0,:].is_zero_matrix
            matrix=matrix[1:,1:]
        else:
            count+=1
            matrix=(matrix[1:,1:]-matrix[1:,:1]*matrix[:1,1:]/t).applyfunc(sp.expand)
    return count


def bound(k,M):
    # Embed arbitrary complex neighbor coefficients with common circular polarization.
    z=sp.Matrix([1,sp.I,0])
    L=sp.diag(*[z]*4)
    restricted=lambda A: (L.conjugate().T*A*L/2).applyfunc(sp.expand)
    a,b,c,d=map(restricted,layers_exact(M))
    J=(c+d-a-b)/2
    U=(b-a+d-c)
    D=a-3*b+3*c-d
    assert D==2*(J-U)
    r=sp.Rational(5,8) if k=='full' else sp.Rational(1,2)
    assert PD(U,True)==4
    assert PD(-D,True)==4
    ranks=[PD(r*U+sg*J,False) for sg in [-1,1]]
    e=sp.ones(4,1)
    assert (e.T*J*e)[0].expand()==0
    return dict(kernel=k,ratio=str(r),ceiling=str(4*r*r/(1+4*r*r)),ranks=ranks)


def run():
    summary={}
    rows=[]
    traces=[]
    indexes=np.array([(0,)+t for t in product(range(4),repeat=3)])
    phases=(1j)**indexes/2
    L=np.kron(np.eye(4),np.array([1,1j,0])[:,None]/np.sqrt(2))
    for k in src.kernels:
        M0=exact_response(k)
        f,B,M,G=response(k)
        exact=L.conj().T@np.array([np.asarray(m,float) for m in M0])@L
        np.testing.assert_allclose(exact,M,rtol=0,atol=1e-13)
        summary[k]=bound(k,M0)
        # Supply exact 12-input layer matrices for subsequent independent tests.
        serial=[[[str(v) for v in row] for row in Y.tolist()] for Y in layers_exact(M0)]
        (HERE/(k+'.json')).write_text(json.dumps(serial,indent=1)+'\n')
        mean=profiles(G,phases)
        J,s,v=read(mean)
        D=-profiles(M,phases)@signs
        assert np.max(D)<0
        assert max(s)<float(sp.Rational(summary[k]['ceiling']))
        for i,p in enumerate(indexes):
            rows.append(dict(kernel=k,phase=' '.join(map(str,p)),
                             **{f'g{j+1}':float(r) for j,r in enumerate(mean[i])},
                             J=float(J[i]),score=float(s[i]),bias=float(D[i])))
        best=int(s.argmax())
        summary[k].update(max_grid_score=float(s[best]),best_phase=indexes[best].tolist(),
                          smallest_bias=float(min(D)),largest_bias=float(max(D)))
        # Compare finite pulses with the incoherent sum over frequencies.
        grid=np.linspace(0,8,401)
        for i in [0,best]:
            X=np.einsum('gsa,a->gs',B,phases[i])
            field=np.exp(-1j*np.outer(grid,f))@X
            intensities=abs(field)**2
            jump,score,var=read(intensities@layers.T)
            parity=abs(field@signs)**2/8
            if i==0:
                assert np.max(abs(jump))<1e-12 and np.max(parity)<1e-20
            for j,t in enumerate(grid):
                traces.append(dict(kernel=k,phase=' '.join(map(str,indexes[i])),t=float(t),
                                   core=float(intensities[j].sum()),bias=float(-intensities[j]@signs),
                                   parity=float(parity[j]),J=float(jump[j]),
                                   score=float(score[j]) if var[j]>1e-20 else ''))
    save(HERE/'phases.csv',rows)
    save(HERE/'transients.csv',traces)
    (HERE/'results.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(summary)


if __name__=='__main__':
    run()
