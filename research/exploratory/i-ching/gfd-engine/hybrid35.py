"""An explicit real rotation of 19 projective contrasts and a two-mode throat."""
import json
import numpy as np
from scipy.linalg import hadamard, expm
from schur35 import (frames,gate_rotation,act,c,u,k,star,projector,alpha,
                     surface,check,chi,comm)
from singer27 import times


def build():
    F,odd,_=frames()
    G,P,M=np.hsplit(F,3)
    G=G.real
    q,V,_=gate_rotation()
    pair=[q.index(t) for t in [(2,3,1),(3,2,1)]]
    bulk=[i for i in range(21) if i not in pair]
    x=np.array([0,2,1,3])[np.array([c,u,k]).T]
    mul=np.array([[times(i,j) for j in range(4)] for i in range(4)])
    # CYCLIC representatives sum to 1. The three remaining binary doubles
    # sum to 0 and already have canonical representatives. omega accounts for E.
    normals=[]
    for j in bulk:
        a,b,d=q[j]
        total=a^b^d
        if total==0:assert max(q[j])==1
        inverse=mul[total,total] if total else 1
        normals.append(mul[mul[2,inverse],list(q[j])])
    dots=np.bitwise_xor.reduce(mul[x[:,None,:],np.asarray(normals)[None,:,:]],axis=2)
    C=3*(1-2*(dots>>1))-V[:,bulk]
    assert np.array_equal(C.T@C,384*np.eye(19))
    assert not (C.T@V).any()
    E=act((0,2,1,3))
    S=np.eye(64,dtype=int)[:,16*(c^u^k)+4*u+k]
    for g in [E,S]:
        assert np.array_equal(192*g@C,C@(V[:,bulk].T@g@V[:,bulk]))
    Y=C/np.sqrt(384)
    for f in (P,M):check(star(Y)@projector(f)@Y,.5*np.eye(19))
    L=Y@G[:,bulk].T
    throat=projector(G[:,pair])
    D=projector(F[:,np.tile(odd,3)]).real
    check(D@L,L@D)
    check(D@throat)
    # Fixed projective labels. The other 18 labels move in triples. For
    # each fixed label count sigma-invariant rotating partners in its own block.
    fixed={}
    for j,label in enumerate(q):
        if np.array_equal(S@V[:,j],V[:,j]):
            r=np.column_stack([P[:,j],M[:,j]])
            w=star(r)@S@r
            check(S@r,r@w)
            fixed[str(label)]=int(round(np.trace(w+star(w)+np.eye(2)).real/3))
            assert fixed[str(label)]==(0 if j in pair else 2)
    assert len(fixed)==3
    for n,j in enumerate(bulk):
        r=np.column_stack([P[:,j],M[:,j]])
        check(projector(r)@Y[:,n],Y[:,n])
    check((G[:,pair[0]]-G[:,pair[1]])/np.sqrt(2),chi/np.sqrt(24))
    return G,pair,bulk,Y,L,throat,D,E,S,fixed


def run():
    G,pair,bulk,Y,L,T,D,E,S,fixed=build()
    I=np.eye(64)
    X=np.array([[0,1],[1,0]])
    y=np.array([[0,-1j],[1j,0]])
    lift=lambda g:np.kron(np.eye(2),g)
    A=np.vstack([G,np.zeros_like(G)])
    Pa=np.diag(np.repeat([1.,0.],64))
    Hi=lift(1j*(L-L.T))
    Ht=np.kron(y,T)
    H=Hi+Ht
    for h in [Hi,Ht,H]:
        check(h,star(h))
        check(h.real)
        for g in [E,S,I-2*D]:check(comm(lift(g),h))
    check(Hi@Ht)
    check(Hi@Hi,lift(projector(G[:,bulk])+projector(Y)))
    check(Ht@Ht,lift(T))
    swap=np.kron(X,I)
    check(swap@Ht@swap,-Ht)
    check(swap@Hi@swap,Hi)
    W=lift(hadamard(64)/8)
    Hw=W@H@W.T
    check(W.T@Hw@W,H)
    check(star(Hw),Hw)
    check(-1j*(H@Pa-Pa@H),np.kron(X,T))
    records=[]
    for gi,gt,t in [(1,1,.37),(1,1,np.arccos(np.sqrt(alpha))),(1,.5,.91),(1,-1,.72),(1,2,2*np.pi/3)]:
        h=gi*Hi+gt*Ht
        phase=.23
        U=expm(-1j*t*h)
        check(U.imag)
        check(U.T@U,np.eye(128))
        check(U,expm(-1j*t*gi*Hi)@expm(-1j*t*gt*Ht))
        check(U,W.T@expm(-1j*t*(W@h@W.T))@W)
        J=-1j*(h@Pa-Pa@h)
        check(J,gt*np.kron(X,T))
        check(J@A[:,bulk])
        check(star(A)@star(U)@J@U@A,gt*np.sin(2*gt*t)*(G.T@T@G))
        # Schur self-energy for the ungraded generator, zero bath energies.
        R=np.eye(128)-projector(A)
        z=1.6+.4j
        B=R@h@A
        Sigma=star(B)@np.linalg.solve(z*np.eye(128)-R@h@R,B)
        check(Sigma,(gi**2*np.eye(21)+(gt**2-gi**2)*(G.T@T@G))/z)
        ci,ct=np.cos(gi*t),np.cos(gt*t)
        slopes=[]
        for s in [1,0,-1,.41]:
            grade=lift(I+(s-1)*D)
            check(comm(h,grade))
            unitary=expm(-1j*(t*h+phase*grade))
            check(unitary,U@expm(-1j*phase*grade))
            a=A.T@unitary@A
            da=-1j*A.T@grade@unitary@A
            expected=ci**19*ct**2*np.exp(-1j*phase*(17+4*s))
            check(np.linalg.det(a)/expected,1)
            slope=-np.trace(np.linalg.solve(a,da)).imag
            check(slope,17+4*s)
            slopes.append(slope)
        records.append(dict(gi=gi,gt=gt,t=t,bulkPower=ci**2,throatPower=ct**2,
                            detPower=abs(np.linalg.det(a))**2,speeds=slopes,
                            signedCurrent=gt*np.sin(2*gt*t)))
    # Compare direct native cross-chamber bonds only. Starting with A populated
    # the first derivative of B amplitude is -i V_BA x. Its power starts at t².
    B=surface[64:128,:64]@G
    leading=np.linalg.norm(B[:,bulk],axis=0)**2
    sym=B[:,pair].sum(axis=1)/np.sqrt(2)
    signed=(B[:,pair[0]]-B[:,pair[1]])/np.sqrt(2)
    check(sym)
    check(np.linalg.norm(signed)**2,4)
    # Spectra from integer Gram matrices. Polynomial annihilation and the
    # first five exact moments determine the listed multiplicities.
    V=gate_rotation()[1].astype(object)
    direct=surface[64:128,:64]
    assert np.array_equal(direct,direct.astype(int))
    C=direct.astype(int)@V
    Z=V.T@C
    assert all(abs(z)==192 for z in Z.diagonal())
    assert set((Z//192).ravel())=={-1,0,1} and not (Z%192).any()
    assert np.array_equal(Z[np.ix_(pair,pair)],192*np.array([[-1,1],[1,-1]]))
    assert np.linalg.norm(Z[np.ix_(bulk,pair)].astype(float))==0
    off=Z.copy()
    np.fill_diagonal(off,0)
    off_count=int(np.count_nonzero(off))
    off_fraction=float((off*off).sum()/(Z*Z).sum())
    assert off_count==80
    spectra=[]
    for gram,scale,x in [(C.T@C,192,18),(Z.T@Z,192**2,9)]:
        eig=[0]*13+[4]*2+[12]*4+[x,36]
        eye=np.eye(21,dtype=int).astype(object)
        product=power=eye
        for d,value in enumerate(sorted(set(eig))):
            assert power.trace()==sum((scale*i)**d for i in eig)
            power=power@gram
            product=product@(gram-scale*value*eye)
        assert not product.any()
        assert all(gram[i,i]>0 for i in bulk)
        spectra.append(eig)
    assert leading.min()>0
    # A grade applied just to the input contributes the same phase slope
    # for an arbitrary invertible return. A simultaneous noncommuting drive need not.
    from transfer31 import U as iso,W as links,Q,J as corner,K
    from scipy.linalg import expm_frechet
    b=iso@links+Q@corner
    h=np.block([[surface,b.T],[b,K]])
    odd=np.zeros_like(h)
    odd[:128,:128]=lift(D)
    G0=np.vstack([G,np.zeros((70,21))])
    assert comm(h,odd)>1
    tests=[]
    for t in [.37,1.,1.5]:
        u,du=expm_frechet(-1j*t*h,-1j*odd)
        a=G0.T@u@G0
        assert np.linalg.cond(a)<1e4
        w=np.trace(np.linalg.solve(a,G0.T@du@G0)).imag
        post=np.trace(np.linalg.solve(a,-1j*G0.T@u@odd@G0)).imag
        check(post,-4)
        tests.append(dict(time=t,effectiveOdd=-w,ratio=(21+w)/(21+2*w)))
    assert abs(tests[1]['ratio']-17/13)>.001
    return dict(fixed=fixed,nativeOffCount=off_count,nativeOffFraction=off_fraction,
                directGateMatrix=(Z//192).astype(int).tolist(),pascalIndices=pair,samples=records,spectra=spectra,nativeGrade=tests,nativeRank=int(np.linalg.matrix_rank(B,tol=1e-10)),
                nativeBulkNonzero=int(sum(leading>1e-10)),nativeBulkWeight=float(leading.sum()),
                nativePairWeight=float(np.linalg.norm(B[:,pair])**2),nativeBulk=leading.tolist())


if __name__=='__main__':print(json.dumps(run(),indent=2))
