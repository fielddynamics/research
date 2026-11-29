"""Two continuations: full Stage VII linearization, explicit conservative lattice extension.
All times/energies dimensionless. The intercell action in Task 2 is a new candidate.
"""
import numpy as np
from scipy.linalg import eigh, eigvals
from scipy.optimize import brentq
from scipy.sparse import coo_matrix, csr_matrix, kron, eye, block_diag
from scipy.sparse.linalg import eigsh, spsolve, ArpackNoConvergence
import stage_vii as v7
from collective_algebra import neighbours
from flywheel_recruitment import circular
from collections import deque

I=np.eye(33); J=np.kron([[0,1],[-1,0]],I)
def full_jacobian(p,omega):
    """Real Jacobian in rotating frame, derivative of the inherited nonlinear RHS."""
    chi=np.vdot(p,v7.V@p).real/2
    L=v7.H0+v7.gain(chi)*v7.V-omega*I
    w=v7.V@p; d=np.r_[w.real,w.imag]
    K=np.kron(np.eye(2),L)+v7.curvature(chi)/2*np.outer(d,d)
    return J@K,K

def branch_geometry(g):
    """Top collective eigenbranch and its exact differentiated norm criterion."""
    C=v7.R@v7.C@v7.Ri; A=v7.R@v7.A@v7.Ri
    ev,U=eigh(A+g*C); y=U[:,-1]; h=y@C@y/2
    hp=np.sum((U[:,:-1].T@C@y)**2/(ev[-1]-ev[:-1]))
    chi=v7.CHI*g/(2-g); chip=2*v7.CHI/(2-g)**2; n=chi/h
    return dict(g=g,omega=ev[-1],h=h,hp=hp,n=n,nprime=(chip-n*hp)/h,criterion=n*hp/chip,chi=chi)

def full_branch(g,z=None):
    d=v7.branch(g)
    p=d['p'] if z is None else v7.embed(z)@(np.sqrt(d['n'])*d['x'])
    L,K=full_jacobian(p,d['omega']); es=eigvals(L)
    return dict(**branch_geometry(g),max_growth=max(es.real),eigenvalues=es,p=p,K=K,jac=L)

# Native Stage IX port ordering is the apex-indexed ring, plus its base.
# This is not the original-face grouping (which uses the opposite chamber base).
def stage7_ports():
    out=[]
    for a in range(2):
        for i in range(4):
            ids=[v7.outer[a,i,j] for j in range(4) if j!=i]+[v7.inner[a,i]]
            out.append(I[:,ids])
    return np.array(out)
P=stage7_ports()
W=np.array([[0,2,2,1],[2,0,2,1],[2,2,0,1],[1,1,1,6]])/9
Wf=np.outer([1,1,1,6],[1,1,1,6])/54

def keys_at(depth):
    root=(0,(0,0,0)); ds={root:0}; q=deque([root])
    while q:
        k=q.popleft()
        if ds[k]==depth:continue
        for v in neighbours(k):
            if v not in ds: ds[v]=ds[k]+1;q.append(v)
    return list(ds),np.array(list(ds.values()))

def lattice(depth,filtered):
    """All cells use the same Stage VII H0,V. No H36 internal dynamics used."""
    keys,dist=keys_at(depth); ix={k:i for i,k in enumerate(keys)}
    w=Wf if filtered else W; rows=[];cols=[];vals=[]
    for k,i in ix.items():
        if k[0]!=0:continue
        for j,n in enumerate(neighbours(k)):
            if n not in ix:continue
            l=ix[n]; b=-P[j]@w@P[j+4].T; r,c=np.nonzero(b)
            rows.extend((33*i+r).tolist()+(33*l+c).tolist());cols.extend((33*l+c).tolist()+(33*i+r).tolist());vals.extend(b[r,c].tolist()*2)
    E=coo_matrix((vals,(rows,cols)),shape=(33*len(keys),)*2).tocsr()
    H0=kron(eye(len(keys)),csr_matrix(v7.H0),format='csr')
    return keys,dist,H0,E

def rotate_local():
    perm=[int(np.where((v7.S==s[[1,2,0]]).all(1))[0][0]) for s in v7.S]
    r=np.arange(33)
    for (a,i,j),n in v7.outer.items():r[n]=v7.outer[a,perm[i],perm[j]]
    for (a,i),n in v7.inner.items():r[n]=v7.inner[a,perm[i]]
    return r

def helicity_sector(keys,seed):
    """C3 orbit Fourier basis. Select the character actually occupied by the seed."""
    ix={k:i for i,k in enumerate(keys)}; loc=rotate_local(); p=np.concatenate([33*ix[(a,tuple(np.array(r)[[1,2,0]]))]+loc for a,r in keys]); assert np.all(p[p[p]]==np.arange(len(p)))
    rot=np.empty_like(seed);rot[p]=seed; char=np.vdot(seed,rot)/np.vdot(seed,seed)
    assert abs(abs(char)-1)<1e-10 and abs(char-1)>.5
    rows=[];cols=[];vals=[];seen=set();j=0
    for i in range(len(p)):
        if i in seen:continue
        orb=[i,p[i],p[p[i]]];seen.update(orb)
        if p[i]==i:continue
        rows+=orb;cols += [j]*3;vals += [char**(-k)/np.sqrt(3) for k in range(3)];j+=1
    U=coo_matrix((vals,(rows,cols)),shape=(len(p),j)).tocsr()
    return U,p,char

def gain_vector(psi):
    x=psi.reshape(-1,33);return v7.gain(np.einsum('ni,ij,nj->n',x.conj(),v7.V,x).real/2)

def network_matrix(H0,E,g,eta):
    return H0+eta*E+kron(csr_matrix(np.diag(g)),csr_matrix(v7.V),format='csr')

def network_energy(psi,E,eta):
    return sum(v7.energy(p) for p in psi.reshape(-1,33))+eta*np.vdot(psi,E@psi).real

def solve_network(depth,eta,groot,filtered=True,all_nonlinear=True,tol=2e-11,maxiter=70,previous=None):
    """Stationary continuation at prescribed root gain, not fixed total norm.
    All-cell nonlinear fixed point (or root-only comparator). C3 character chosen by seed.
    The returned residual is measured in the full, unprojected space.
    """
    keys,dist,H0,E=lattice(depth,filtered); n=len(keys)
    b=v7.branch(groot);seed=np.zeros(33*n,complex);seed[:33]=v7.embed(circular([1,1,1]))@(np.sqrt(b['n'])*b['x'])
    U,perm,char=helicity_sector(keys,seed);q=U.conj().T@seed;q/=np.linalg.norm(q)
    g=np.zeros(n);g[0]=groot;omega=b['omega'];
    if previous is not None:
        assert previous['filtered']==filtered
        old={k:i for i,k in enumerate(previous['keys'])}; seed2=np.zeros_like(seed)
        for i,k in enumerate(keys):
            if k in old:
                j=old[k];seed2[33*i:33*(i+1)]=previous['p'][33*j:33*(j+1)];g[i]=previous['g'][j]
        q=U.conj().T@seed2;q/=np.linalg.norm(q);g[0]=groot;omega=previous['omega']
    chi_target=v7.CHI*groot/(2-groot)
    hist=[]
    for step in range(maxiter):
        K=network_matrix(H0,E,g,eta);Kr=U.conj().T@K@U
        # small shift avoids exact singularity at zero coupling
        try:
            ev,Y=eigsh(Kr,k=min(3,Kr.shape[0]-2),sigma=omega+1e-5,which='LM',v0=q,tol=1e-11,ncv=min(40,Kr.shape[0]),maxiter=500)
        except ArpackNoConvergence as exc:
            ev,Y=exc.eigenvalues,exc.eigenvectors
            if not len(ev) or max(abs(Y.conj().T@q))<.8: raise
        if max(abs(Y.conj().T@q))<.5: raise ValueError('branch overlap too small')
        j=np.argmax(abs(Y.conj().T@q));omega=float(ev[j]);qn=Y[:,j];phase=np.vdot(q,qn);qn*=phase.conjugate()/abs(phase);q=qn
        p=U@q; h=np.vdot(p[:33],v7.V@p[:33]).real/2
        if h<=0: raise ValueError('branch lost positive root susceptibility')
        p*=np.sqrt(chi_target/h);new=gain_vector(p)
        if not all_nonlinear:new[1:]=0
        new[0]=groot;err=max(abs(new-g));hist.append(err)
        if err<tol:break
        g=.5*g+.5*new
    # actual self-consistency, independent of iteration variables
    actual=gain_vector(p);actual[0]=groot
    if not all_nonlinear:actual[1:]=0
    Ka=network_matrix(H0,E,actual,eta);res=np.linalg.norm(Ka@p-omega*p)/np.linalg.norm(p)
    return dict(keys=keys,dist=dist,p=p,omega=omega,g=actual,iterations=step+1,iteration_error=err,residual=res,eta=eta,filtered=filtered,all_nonlinear=all_nonlinear,energy=network_energy(p,E,eta),norm=np.vdot(p,p).real,root_gain=groot,history=hist,E=E,H0=H0,U=U,char=char)

def padded_residual(sol):
    """Embed state into one more shell; zero exterior gives exact infinite-support residual.
    All exterior nodes that can couple to support are included.
    """
    keys,dist,H0,E=lattice(int(sol['dist'].max())+1,sol['filtered']);ix={k:i for i,k in enumerate(keys)};p=np.zeros(33*len(keys),complex)
    for k,a in zip(sol['keys'],sol['p'].reshape(-1,33)):p[33*ix[k]:33*(ix[k]+1)]=a
    g=gain_vector(p)
    if not sol['all_nonlinear']:g[1:]=0
    r=network_matrix(H0,E,g,sol['eta'])@p-sol['omega']*p
    return np.linalg.norm(r)/np.linalg.norm(p),np.linalg.norm(r.reshape(-1,33)[dist==dist.max()])/np.linalg.norm(p)

def background_edge(eta,filtered):
    """Uniform g=0 background upper spectral edge, exact reduction to k=0.
    Bound follows from 2|x†W y| <= x†|W|x+y†|W|y; it is attained
    in a parity sector at k=0 (checked, including contrast sector).
    """
    w=Wf if filtered else W;e,u=eigh(w);a=(u*abs(e))@u.T
    return eigh(v7.H0+eta*sum(p@a@p.T for p in P[:4]),eigvals_only=True)[-1]

def background_bloch(k,eta,filtered):
    w=Wf if filtered else W
    b=-eta*sum(np.exp(1j*s@k)*(P[i]@w@P[i+4].T) for i,s in enumerate(v7.S))
    return np.block([[v7.H0,b],[b.conj().T,v7.H0]])

def perturbative_coefficients(groot,filtered):
    """Second-order frequency shift and exterior norm at prescribed root gain.
    No assumed tail: use a single-cell resolvent on the four incident bonds.
    """
    b=v7.branch(groot);p=v7.embed(circular([1,1,1]))@b['x'];w=Wf if filtered else W
    R=np.linalg.inv(b['omega']*I-v7.H0)
    v=np.array([-P[i+4]@w@P[i].T@p for i in range(4)])
    y=np.array([R@a for a in v]);return np.vdot(v,y).real,np.vdot(y,y).real

def schur_residual(sol):
    """Independent block elimination of all exterior coordinates at converged frequency."""
    K=network_matrix(sol['H0'],sol['E'],sol['g'],sol['eta']);A=K[:33,:33].toarray();C=K[33:,:33].toarray();D=K[33:,33:];w=sol['omega'];p=sol['p'];Z=spsolve(w*eye(D.shape[0],format='csc')-D.tocsc(),C);sigma=C.T@Z
    return np.linalg.norm(Z@p[:33]-p[33:])/np.linalg.norm(p),np.linalg.norm((A+sigma-w*I)@p[:33])/np.linalg.norm(p),sigma

def network_rhs(p,H0,E,eta):
    return -1j*(network_matrix(H0,E,gain_vector(p),eta)@p)

def network_jacobian(sol):
    """Dense full real linearization for small patches, including all gain derivatives."""
    p=sol['p'];n=len(p);K=network_matrix(sol['H0'],sol['E'],sol['g'],sol['eta']).toarray()-sol['omega']*np.eye(n)
    hess=np.kron(np.eye(2),K)
    for i,x in enumerate(p.reshape(-1,33)):
        v=v7.V@x;chi=np.vdot(x,v).real/2;idx=np.r_[np.arange(33*i,33*(i+1)),n+np.arange(33*i,33*(i+1))];a=np.r_[v.real,v.imag]
        hess[np.ix_(idx,idx)]+=v7.curvature(chi)/2*np.outer(a,a)
    return np.vstack((hess[n:],-hess[:n]))

# Unloaded background has a row-difference sector and a 2-coordinate
# symmetric sector per ring. Eliminate every inactive ring and active dimer.
RING=np.array([[-2,-2*np.sqrt(3)],[-2*np.sqrt(3),-9.9]])
QSYM=np.array([[1/np.sqrt(3),0],[1/np.sqrt(3),0],[1/np.sqrt(3),0],[0,1]])

def unloaded_scalar_response(omega,eta,filtered):
    """Exact scalar Origin equation after eliminating the g=0 ring/dimer blocks.
    Frequencies at internal block poles are excluded. Row-difference modes are separate.
    Returns on-site stiffness d and nearest-neighbour transfer b.
    """
    W2=QSYM.T@(Wf if filtered else W)@QSYM
    Z=omega*np.eye(2)-RING;u=np.array([0.,-1.]);
    d0=u@np.linalg.solve(Z,u)
    plus=u@np.linalg.solve(Z+eta*W2,u);minus=u@np.linalg.solve(Z-eta*W2,u)
    a=(plus+minus)/2;b=(plus-minus)/2
    return omega-4*d0-4*a,b

def background_origin_schur(k,omega,eta,filtered):
    K=omega*np.eye(66)-background_bloch(k,eta,filtered);O=[32,65];I2=[i for i in range(66) if i not in O];X=K[np.ix_(I2,O)];return K[np.ix_(O,O)]-K[np.ix_(O,I2)]@np.linalg.solve(K[np.ix_(I2,I2)],X)
