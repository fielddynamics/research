"""Chapters 14–15: constrained energy geometry and fixed-inventory exterior response.
Inherited Stage VII onsite energy and candidate lattice action unchanged.
"""
from pathlib import Path
import numpy as np
from scipy.linalg import eigh, null_space
from scipy.optimize import brentq
from scipy.sparse import eye
from scipy.sparse.linalg import spsolve
import continuation as c
import stage_vii as v
A=v.R@v.A@v.Ri; C=v.R@v.C@v.Ri
ROOT=Path(__file__).parent

def eigbranch(g):
    e,U=eigh(A+g*C); return e,U

def effective_energy(N,g):
    """Energy along the normalized upper eigenvector family, at fixed inventory N."""
    b=c.branch_geometry(g); x=N*b['h']; return N*(b['omega']-2*g*b['h'])+4*(x-v.CHI*np.log1p(x/v.CHI))

def energy_slope(N,g):
    b=c.branch_geometry(g); return 2*N*b['hp']*(v.gain(N*b['h'])-g)

def fold():
    return brentq(lambda g:c.branch_geometry(g)['nprime'],.8,.9,xtol=1e-14)

def two_branches(N):
    f=fold(); fun=lambda g:c.branch_geometry(g)['n']-N
    return brentq(fun,.6,f,xtol=1e-14),brentq(fun,f,1.5,xtol=1e-14)

def constrained_blocks(g):
    b=c.branch_geometry(g); e,U=eigbranch(g); y=U[:,-1]; L=np.diag(e[:-1]-e[-1]); a=U[:,:-1].T@C@y
    K=L+v.curvature(b['chi'])/2*b['n']*np.outer(a,a)
    D=np.diag(np.sqrt(-np.diag(L))); return L,K,D@K@D

def collective_embedding():
    return np.column_stack([v.embed(z)@v.Ri for z in np.eye(3)])

def collective_rhs(X):
    """Columns label orientation. One shared gain, no imposed rank-one ansatz."""
    chi=np.trace(X.conj().T@C@X).real/2
    return -1j*(A+v.gain(chi)*C)@X

def load_state(filtered,depth=5):
    f='filtered' if filtered else 'full'; a=np.load(ROOT/'results'/f'{f}-depth-{depth}-state.npz');keys,dist,H0,E=c.lattice(depth,filtered)
    assert keys==[(int(s),tuple(r)) for s,r in zip(a['sublattice'],a['positions'])]
    return dict(keys=keys,dist=dist,H0=H0,E=E,p=a['state'],g=a['gains'],omega=float(a['omega']),eta=float(a['eta']),filtered=filtered,all_nonlinear=True)

def equal_norm(N,filtered,depth=3):
    """Root solve on the continued upper branch; target total norm, not root gain."""
    seed=load_state(filtered,depth); history=[]
    def fun(g):
        nonlocal seed
        g0=seed['g'][0]
        for gg in np.linspace(g0,g,max(2,int(np.ceil(abs(g-g0)/.015))+1))[1:]:
            seed=c.solve_network(depth,1,float(gg),filtered,previous=seed)
        if seed['residual']>1e-9 or seed['iteration_error']>2e-11:raise ValueError('unconverged stationary state')
        history.append((g,seed['norm'],seed['omega']))
        return seed['norm']-N
    g=brentq(fun,1.20,1.42,xtol=2e-11); fun(g)
    seed['root_gain']=g;seed['root_history']=history; return seed

def exterior_bound(sol,radius=0):
    """Frozen-state exterior gap and weighted l2 tail estimate.
    D is compressed exterior Hamiltonian. Bound uses background edge plus max gain*||V||.
    Disjoint port coordinates make the intercell operator a direct sum of edge blocks.
    """
    p=sol['p'].reshape(-1,33);dist=sol['dist'];g=sol['g'];eta=sol['eta'];w=sol['omega'];f=sol['filtered'];
    edge=c.background_edge(eta,f);gap=w-edge-np.max(abs(g[dist>radius]))*np.linalg.norm(v.V,2)
    beta=eta*np.linalg.norm(c.Wf if f else c.W,2)
    alpha=np.log1p(gap/(2*beta));src=(eta*sol['E']@np.where(np.repeat(dist<=radius,33),sol['p'],0)).reshape(-1,33)[dist>radius];
    # source only at distance radius+1; weighted resolvent gives 2/gap times source norm
    coeff=2*np.linalg.norm(src)/gap
    shells=np.arange(radius+1,dist.max()+1); actual=np.array([np.linalg.norm(p[dist>=l]) for l in shells]);bound=coeff*np.exp(-alpha*(shells-radius-1))
    return dict(gap=gap,alpha=alpha,coeff=coeff,shells=shells,actual=actual,bound=bound)

def effective_source(sol):
    """Exact scalar source of the saved nonlinear state, after unloaded ring elimination.
    Pad by one shell; include residual in source so identity holds for zero extension.
    Open-ball Schur operator is used (boundary diagonal differs from bulk).
    """
    keys,dist,H0,E=c.lattice(int(sol['dist'].max())+1,sol['filtered']);ix={k:i for i,k in enumerate(keys)};n=len(keys);p=np.zeros((n,33),complex)
    for k,x in zip(sol['keys'],sol['p'].reshape(-1,33)):p[ix[k]]=x
    p=p.ravel();g=c.gain_vector(p);w=sol['omega'];K=w*eye(33*n,format='csr')-H0-sol['eta']*E;source=(g[:,None]*(p.reshape(-1,33)@v.V.T)).ravel();res=K@p-source;source+=res
    O=np.arange(32,33*n,33);I=np.setdiff1d(np.arange(33*n),O);F=K[O,:][:,I];D=K[I,:][:,I].tocsc();f=source[O]-F@spsolve(D,source[I]);o=p[O];sch=K[O,:][:,O]@o-F@spsolve(D,K[I,:][:,O]@o)
    coords=np.array([k[1] for k in keys]);d,b=c.unloaded_scalar_response(w,sol['eta'],sol['filtered']);ix2={k:i for i,k in enumerate(keys)};adj=np.array([sum(o[ix2[j]] for j in c.neighbours(k) if j in ix2) for k in keys]);bulk=d*o-b*adj
    return dict(f=f,o=o,coords=coords,dist=dist,keys=keys,residual=np.linalg.norm(f-sch),bulk_residual=np.linalg.norm((f-bulk)[dist<dist.max()]),monopole=abs(f.sum()),dipole=coords.T@f,source_norm=np.linalg.norm(f),d=d,b=b,padded=np.linalg.norm(res)/np.linalg.norm(p))

def second_neighbour_symbol(k,w,eta,filtered):
    d,b=c.unloaded_scalar_response(w,eta,filtered);q=np.array([s-t for i,s in enumerate(v.S) for j,t in enumerate(v.S) if i!=j]);return d*d-4*b*b-b*b*np.exp(1j*q@k).sum()

def fold_constants():
    g=fold(); b=c.branch_geometry(g);N=b['n'];h=1e-5
    n2=(c.branch_geometry(g+h)['nprime']-c.branch_geometry(g-h)['nprime'])/(2*h)
    F=2*N*b['hp']*v.curvature(b['chi'])/2*b['h'];a=np.sqrt(2/n2)
    slope=(np.linalg.eigvalsh(constrained_blocks(g+h)[2])[-1]-np.linalg.eigvalsh(constrained_blocks(g-h)[2])[-1])/(2*h)
    return dict(g=g,N=N,n2=n2,branch_coefficient=a,barrier_coefficient=4*F*a/3,rate_coefficient=np.sqrt(-slope*a),soft_squared_slope=slope)

def fixed_norm_weak_coefficients(g,filtered):
    """Analytic derivative of the second-order shift, then fixed-norm compensation.
    The local eigenvector is normalized; all four receiving cells are unloaded at leading order.
    """
    e,U=eigbranch(g);y=U[:,-1];yp=U[:,:-1]@((U[:,:-1].T@C@y)/(e[-1]-e[:-1]));omega=e[-1];op=y@C@y
    from flywheel_recruitment import circular
    B=v.embed(circular([1,1,1]))@v.Ri;u=B@y;up=B@yp;R=np.linalg.inv(omega*np.eye(33)-v.H0);W=c.Wf if filtered else c.W
    coupling=[-c.P[i+4]@W@c.P[i].T for i in range(4)];f=np.array([Q@u for Q in coupling]);fp=np.array([Q@up for Q in coupling]);q=np.array([R@x for x in f]);kap=np.vdot(f,q).real;ell=np.vdot(q,q).real;kprime=2*np.vdot(fp,q).real-op*ell
    b=c.branch_geometry(g);dn=-b['n']*kprime/(2*b['h']);dg=-dn/b['nprime'];dw=kap+op*dg
    return dict(kappa=kap,kappa_prime=kprime,exterior_fraction=ell,norm_shift=dn,gain_shift=dg,frequency_shift=dw)
