"""Second research pass. Geometry comparators are kept distinct from inherited H36.
All frequencies, positions and amplitudes are dimensionless unless stated otherwise.
"""
import itertools as it
import numpy as np
from scipy import sparse
from scipy.linalg import eigh, null_space
from spatial_algebra import H, S, W, F, bonds, D_r, N_r, polynomial_roots
from geometry import layer_patch, lift_layer
from test_chapter_investigations import cube, lens


def patch_operator(depth, tree=False, filtered=True):
    """Actual diamond ball or its nonbacktracking covering tree; same local blocks."""
    keys=[(0,(0,0,0))]; parents=[-1]; levels=[0]; links=[]; index={keys[0]:0}
    for a in range(depth):
        for j in [i for i,d in enumerate(levels) if d==a]:
            sub,r=keys[j]
            for k,s in enumerate(S):
                q=(1-sub,tuple(np.array(r)+(-1 if sub==0 else 1)*s))
                if tree:
                    if parents[j]>=0 and keys[parents[j]]==q: continue
                    i=len(keys);keys.append(q);parents.append(j);levels.append(a+1)
                else:
                    if q in index: continue
                    i=len(keys);index[q]=i;keys.append(q);parents.append(j);levels.append(a+1)
                if tree: links.append((j,i,k) if sub==0 else (i,j,k))
    if not tree:
        for j,(sub,r) in enumerate(keys):
            if sub: continue
            for k,s in enumerate(S):
                q=(1,tuple(np.array(r)-s))
                if q in index: links.append((j,index[q],k))
    bs=bonds(filtered); rows=[];cols=[];vals=[]
    for i,j,k in links:
        u,v=np.nonzero(bs[k]);w=-bs[k][u,v]
        rows.extend(np.r_[36*i+u,36*j+v]);cols.extend(np.r_[36*j+v,36*i+u]);vals.extend(np.r_[w,w])
    return sparse.kron(sparse.eye(len(keys)),sparse.csr_matrix(H),format='csr')+sparse.csr_matrix((vals,(rows,cols)),shape=(36*len(keys),)*2),keys,links


def root_moments(A, max_order=20, scale=8):
    x=np.zeros((A.shape[0],36));x[:36]=np.eye(36);out=[]
    for n in range(max_order+1):
        out.append(x[:36].copy());x=A@x/scale
    return np.array(out)


def radial_tree(branch,depth,g=.4,t=.3):
    """Scalar nested polygon comparator. Every parent has a ring of children."""
    words=[p for d in range(depth+1) for p in it.product(range(branch),repeat=d)]; ids={p:i for i,p in enumerate(words)};A=np.zeros((len(words),len(words)))
    for p in words:
        if len(p)==depth:continue
        for j in range(branch):
            a,b,c=ids[p],ids[p+(j,)],ids[p+((j+1)%branch,)];A[a,b]=A[b,a]=g;A[b,c]=A[c,b]=t
    J=np.diag([0]+[2*t]*depth)+np.diag([np.sqrt(branch)*g]*depth,1)+np.diag([np.sqrt(branch)*g]*depth,-1)
    return A,J,words


def disk_gram(radius):
    c=radius*np.exp(2j*np.pi*np.arange(6)/6); return np.array([[lens(abs(x-y)) for y in c] for x in c])


def signed_dilation():
    e,U=eigh(W); P=(U*abs(e))@U.T; J=(U*np.sign(e))@U.T; Q=(U*np.sqrt(1-e*e))@U.T
    return P,J,np.block([[W,Q],[Q,-W]])


def projected_cube():
    v,A=cube();h=(np.eye(8)[0]-np.eye(8)[-1])/np.sqrt(2); P0=np.eye(8)-np.outer(h,h)
    return A,h,P0


def finite_read_gram(t):
    A,h,P0=projected_cube(); e,U=eigh(A); V=(U*np.exp(-1j*t*e))@U.T
    return P0+V.conj().T@P0@V


def subdivided(n):
    v,A=cube();edges=np.argwhere(np.triu(A)>0); B=np.zeros((8+12*(n-1),)*2)
    for j,(u,w) in enumerate(edges):
        path=[u,*range(8+j*(n-1),8+(j+1)*(n-1)),w]
        for a,b in zip(path,path[1:]): B[a,b]=B[b,a]=1
    return B,edges


def pole_modes(n,k):
    """At chain pole, solve endpoint cancellation for zero-original-vertex modes."""
    Hs,edges=subdivided(n); lam=2*np.cos(np.pi*k/n); B=np.zeros((8,12));B[edges[:,0],np.arange(12)]=1;B[edges[:,1],np.arange(12)]=(-1)**(k+1)
    Z=null_space(B); X=np.zeros((len(Hs),Z.shape[1]));X[8:]=(Z[:,None,:]*np.sin(np.pi*k*np.arange(1,n)[None,:,None]/n)).reshape(-1,Z.shape[1]);return lam,X,Hs


def two_layer_cycles():
    """Find two elementary six-edge loops sharing one edge in inherited layer."""
    keys,edges,B=layer_patch(1); adj=[[] for _ in keys]
    for e,(a,b,i) in enumerate(edges):adj[a].append((b,e,1));adj[b].append((a,e,-1))
    loops={}
    def visit(start,u,path,es):
        if len(es)==6:
            if u==start:
                f=np.zeros(len(edges));
                for e,sg in es:f[e]=sg
                key=tuple(np.flatnonzero(f));loops[key]=f
            return
        for v,e,sg in adj[u]:
            if v==start and len(es)!=5:continue
            if v in path and v!=start:continue
            visit(start,v,path+[v],es+[(e,sg)])
    for a in range(len(keys)):visit(a,a,[a],[])
    for f,g in it.combinations(loops.values(),2):
        if np.count_nonzero(f*g)==1:
            if f@g<0:g=-g
            return keys,edges,B,f,g
    raise RuntimeError('no adjacent rings')


def lifted_pair():
    keys,edges,B,f,g=two_layer_cycles(); omega=float(sorted(polynomial_roots(D_r-N_r).real)[-1]);a=lift_layer(keys,edges,f,1,omega);b=lift_layer(keys,edges,g,1,omega)
    X=np.stack([np.array(list(a.values())),np.array(list(b.values()))]);X/=np.linalg.norm(X.reshape(2,-1),axis=1)[:,None,None]
    return keys,edges,B,f,g,omega,X


def cycle_load(B,f): return abs(B)@(abs(f)**2)


def address_representations(d=3):
    """Proof 23 simultaneous action; selected axis 0 fixed, S3 permutes 1,2,3."""
    words=list(it.product(range(4),repeat=d));index={w:i for i,w in enumerate(words)}
    R=np.eye(len(words))[:,[index[tuple((0,2,3,1)[i] for i in w)] for w in words]]
    M=np.eye(len(words))[:,[index[tuple((0,2,1,3)[i] for i in w)] for w in words]]
    pointing=np.array([(-1)**sum(x==w[0] for x in w[1:]) for w in words]);return R,M,pointing


def gradient_symbol(k,a=1): return S.T@np.exp(1j*a*S@k)/(4*a)


def tangent(g,a0=1):
    R=np.linalg.norm(g)/a0
    return R/(1+R)*np.eye(3)+np.outer(g,g)/(a0*a0*R*(1+R)**2)


def flux(g,a0=1):
    R=np.linalg.norm(g)/a0;return R/(1+R)*g


def current_optimum(X,j,k):
    """Orthonormalize actual native degenerate states, then maximize signed bond current."""
    V=X.reshape(len(X),-1).T; U,_=np.linalg.qr(V);C=np.zeros((2,2),complex);C=1j*H[j%36,k%36]*(np.outer(U[j],U[k])-np.outer(U[k],U[j]))
    return U,C


def disk_occupancies():
    """Area of one particular exactly-single region, exactly-pair region, all three."""
    pair=lens(1);triple=(np.pi-np.sqrt(3))/2;return np.pi-2*pair+triple,pair-triple,triple


def trefoil_energy(a,power=4):
    single,pair,triple=disk_occupancies();a=np.asarray(a)
    return single*np.sum(abs(a)**power)+pair*sum(abs(a[i]+a[j])**power for i,j in it.combinations(range(3),2))+triple*abs(a.sum())**power


def modular_moments(A,order=18,p=1000003):
    """Exact residues of integer-scaled H^n. Entries and sums fit int64."""
    B=A.copy(); B.data=np.rint(54*B.data).astype(np.int64); B=B.astype(np.int64)
    x=np.zeros((A.shape[0],36),dtype=np.int64);x[:36]=np.eye(36,dtype=np.int64);out=[]
    for _ in range(order+1):out.append(x[:36].copy());x=(B@x)%p
    return np.array(out)


def native_residual(cells,omega):
    from test_chapter_investigations import apply_realspace_complex
    z=np.zeros(36); out=apply_realspace_complex(cells)
    return np.sqrt(sum(np.linalg.norm(v-omega*cells.get(k,z))**2 for k,v in out.items()))


def projected_nonlinear_residual(keys,X,g,omega):
    from test_chapter_investigations import apply_realspace_complex
    cells=dict(zip(keys,X)); out=apply_realspace_complex(cells); z=np.zeros(36)
    return np.sqrt(sum(np.linalg.norm(v+g*np.linalg.norm(cells.get(k,z))**2*cells.get(k,z)-omega*cells.get(k,z))**2 for k,v in out.items()))


def quartic_symbol(k,M):
    x,y,z=k;w=np.array([y*z,z*x,x*y]);t=k*(3*(k@k)-2*k*k)
    return w@M@w-k@M@t/3


def trefoil_quadrature(a):
    """Independent interval quadrature of piecewise-constant |sum a_i 1_Di|^4."""
    from scipy.integrate import quad
    centers=np.array([[0,0],[1,0],[.5,np.sqrt(3)/2]])
    def line(x):
        ev=[]
        for i,(cx,cy) in enumerate(centers):
            if abs(x-cx)<1:
                h=np.sqrt(1-(x-cx)**2);ev.extend([(cy-h,a[i]),(cy+h,-a[i])])
        ev.sort(key=lambda v:v[0]); val=0.;amp=0j
        for j,(y,c) in enumerate(ev):
            amp+=c
            if j+1<len(ev):val+=abs(amp)**4*(ev[j+1][0]-y)
        return val
    return quad(line,-1,2,epsabs=1e-8,points=[-.5,0,.5,1,1.5],limit=300)[0]
