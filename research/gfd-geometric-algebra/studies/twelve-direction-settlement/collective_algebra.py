"""Exact collective read and native multi-shell recruitment (dimensionless)."""
from collections import deque
from math import factorial
import numpy as np
import sympy as sp
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import expm_multiply
from flywheel_recruitment import collective, circular, axial, M9, rho, H, S, F, bonds
from spatial_algebra import s, r, z as spectral_z
T=sp.Matrix([[1,sp.Rational(1,3),0],[0,1,0],[0,0,1]])
M=T.inv()*sp.Matrix(M9)*T
Gm=sp.diag(sp.Rational(9,8),1,sp.Rational(3,8))
h=sp.Matrix([[3,0,6]])
Oread=sp.Matrix.vstack(h,h*M,h*M*M)
late=sp.Matrix([-2,sp.Rational(57,28),1])
Hvec=np.array([1,1,1,6])

def quadratures(z):
    """Density and orientation in a unit pure complex triplet."""
    z=np.asarray(z); Q=np.outer(z.real,z.real)+np.outer(z.imag,z.imag)
    return Q,axial(z),abs(S@z)**2

def offdiagonal_read(I,C):
    """Three independent off-diagonal complex coherences of zz†, yz,zx,xy."""
    return S.T@I/8-0.5j*C

def reconstruct_generic(I,C):
    """Invert generic rank-one triplet when all three coherences nonzero."""
    yz,zx,xy=offdiagonal_read(I,C)
    d=np.array([abs(xy*zx/yz),abs(xy*yz/zx),abs(yz*zx/xy)])
    return np.array([[d[0],xy,zx.conjugate()],[xy.conjugate(),d[1],yz],[zx,yz.conjugate(),d[2]]])

def prep(a,orientation=None):
    """Collective state in m,v,w, with unit norm."""
    m,v,w=np.asarray(a,complex).reshape(3);z=circular([1,2,3]) if orientation is None else orientation
    x=collective(z,m+v/3,v,w);return x/np.linalg.norm(x)

def neighbours(key):
    a,R=key;R=np.array(R)
    return [(1-a,tuple(R+(-1 if a==0 else 1)*si)) for si in S]

def patch(depth,filtered):
    """Open diamond ball, with exact graph distances and native 36x36 links."""
    root=(0,(0,0,0));dist={root:0}; todo=deque([root])
    while todo:
        k=todo.popleft()
        if dist[k]==depth:continue
        for j in neighbours(k):
            if j not in dist:dist[j]=dist[k]+1;todo.append(j)
    keys=list(dist); ix={k:i for i,k in enumerate(keys)}; A=lil_matrix((36*len(keys),)*2,dtype=float); B=bonds(filtered)
    for k,i in ix.items():
        sl=slice(36*i,36*(i+1)); A[sl,sl]=H
        if k[0]==0:
            for j,n in enumerate(neighbours(k)):
                if n in ix:
                    l=ix[n];sr=slice(36*l,36*(l+1));A[sl,sr]=-B[j];A[sr,sl]=-B[j].T
    return A.tocsr(),keys,np.array([dist[k] for k in keys])

def initial(A,x):
    a=np.zeros(A.shape[0],complex);a[:36]=x;return a

def first_arrivals(A,dist,x,max_power):
    """First nonzero shell Taylor coefficient; reports cancellations too."""
    a=initial(A,x); results={}
    for p in range(max_power+1):
        norms=np.linalg.norm(a.reshape(-1,36),axis=1)
        for d in range(1,dist.max()+1):
            n=np.linalg.norm(norms[dist==d])
            if d not in results and n>1e-8:results[d]=(p,n*n/factorial(p)**2)
        a=A@a
    return results

def shortest_amplitudes(keys,dist,x,filtered,delay=0):
    """Independent path recurrence. Initial H^delay then two internal steps per transit.
    Returns unscaled H^(3d-2+delay) coefficients, not time amplitudes.
    """
    B=bonds(filtered); ix={k:i for i,k in enumerate(keys)}
    current={keys[0]:np.linalg.matrix_power(H,delay)@x}; out={}
    for d in range(1,dist.max()+1):
        nxt={}
        for k,a in current.items():
            if d>1:a=H@H@a
            for j,n in enumerate(neighbours(k)):
                if n in ix and dist[ix[n]]==d:
                    b=-((B[j].T if k[0]==0 else B[j])@a)
                    nxt[n]=nxt.get(n,0)+b
        out[d]=nxt;current=nxt
    return out

def check_path(A,keys,dist,x,filtered,delay):
    pred=shortest_amplitudes(keys,dist,x,filtered,delay);a=initial(A,x);errors=[]
    for p in range(3*dist.max()-1+delay):
        for d in pred:
            if p==3*d-2+delay:
                ref=np.array([pred[d].get(k,np.zeros(36)) for k in keys if dist[keys.index(k)]==d]);act=a.reshape(-1,36)[dist==d]
                errors.append(np.linalg.norm(act-ref)/max(1,np.linalg.norm(ref)))
        a=A@a
    return errors

def path_counts(keys,dist):
    """Count shortest paths by launch port and arrival port, retaining interference."""
    ix={k:i for i,k in enumerate(keys)};current={(keys[0],-1):np.zeros(4,dtype=int)};out={}
    for d in range(1,dist.max()+1):
        nxt={}
        for (k,arr),counts in current.items():
            for j,n in enumerate(neighbours(k)):
                if n not in ix or dist[ix[n]]!=d:continue
                c=np.eye(4,dtype=int)[j] if d==1 else counts
                nxt[n,j]=nxt.get((n,j),0)+c
        out[d]=nxt;current=nxt
    return out

def filtered_path_lift(counts,x,delay=0):
    """Factorization of shortest paths into geometric counts and 49/27 transit gain."""
    h0=np.array([Hvec@F[i].T@np.linalg.matrix_power(H,delay)@x for i in range(4)])
    out={}
    for d,records in counts.items():
        result={}
        for (key,j),n in records.items():
            a=(-1)**d*(98/54)**(d-1)/54*(n@h0)*(F[j+4*key[0]]@Hvec)
            result[key]=result.get(key,0)+a
        out[d]=result
    return out

def branch_recruitment(gain):
    """Inherited nonlinear isolated branch used as a trial Flower launch, not coupled equilibrium."""
    import stage_vii as v7
    u,v,w=v7.branch(gain)['x'];m=u-v/3
    xi=3*abs(4*m+w)**2+abs(3*m+6*w)**2-16/3*abs(v)**2
    return xi
