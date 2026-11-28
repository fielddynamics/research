"""Idealized geometry, not photogrammetric reconstruction. Lengths dimensionless."""
import itertools as it
import numpy as np
from spatial_algebra import S, bloch, compact_loop, polynomial_roots, D_r, N_r, P, Q, H, apply_realspace

n=S[0]/np.sqrt(3)
e1=(S[1]-S[2])/np.sqrt(8); e2=np.cross(n,e1)
plane=np.column_stack([e1,e2]); projection=plane@plane.T
roots=np.array([a-b for i,a in enumerate(S) for j,b in enumerate(S) if i!=j])

def second_neighbour(k):
    return np.cos(roots@k).mean()

def incidence(k,inds=(0,1,2,3)):
    """Oriented Bloch incidence, up to edge/sublattice phase conventions."""
    return np.vstack([np.ones(len(inds)), -np.exp(1j*S[list(inds)]@k)])

def line_graph(k,inds=(0,1,2,3)):
    # Sign on second row cancels; two ends per edge. Hermitian adjacency.
    B=incidence(k,inds); return B.conj().T@B-2*np.eye(len(inds))

def layer_patch(radius=2):
    """Honeycomb patch on three directions; retain all bonds in an index box."""
    a,b=S[2]-S[1],S[3]-S[1]
    A={tuple(i*a+j*b) for i,j in it.product(range(-radius,radius+1),repeat=2)}
    B={tuple(np.array(p)-s) for p in A for s in S[1:]}
    keys=sorted([(0,p) for p in A]+[(1,p) for p in B]); index={p:i for i,p in enumerate(keys)}
    edges=[(index[(0,p)],index[(1,tuple(np.array(p)-S[i]))],i) for p in sorted(A) for i in (1,2,3)]
    D=np.zeros((len(keys),len(edges)))
    for j,(a,b,i) in enumerate(edges): D[a,j]=1;D[b,j]=-1
    return keys,edges,D

def lift_layer(keys,edges,f,eps,w):
    """Use the inherited rank-one filtered interface, including fourth-port exterior."""
    x=np.zeros((len(keys),36),dtype=np.result_type(f,float))
    RP=np.linalg.solve(w*np.eye(36)-H,P); RQ=np.linalg.solve(w*np.eye(36)-H,Q)
    for j,(a,b,i) in enumerate(edges):
        x[a]+=RP[:,i]*f[j];x[b]-=eps*RQ[:,i]*f[j]
    return dict(zip(keys,x))

def ring_mode():
    w=float(polynomial_roots(D_r+N_r).real[np.argmin(abs(polynomial_roots(D_r+N_r).real+1.37))]);return w,compact_loop(-1,w,(1,2,3))

def current_residual(cells,w):
    out=apply_realspace(cells); return np.sqrt(sum(np.linalg.norm(v-w*cells.get(k,0))**2 for k,v in out.items())/sum(np.linalg.norm(v)**2 for v in cells.values()))
