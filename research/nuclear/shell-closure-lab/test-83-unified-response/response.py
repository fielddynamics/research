"""Test 83. Three levels of nested angular sectors with ideal radial links."""
from pathlib import Path
import sys
from itertools import product
import numpy as np
from scipy.integrate import quad

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'test-82-native-grade-echo'))
from echo import Echo, sv
from core import S, H4, R, Q

WORDS = np.array(list(product(range(4),repeat=3)))
ONES = np.ones(64)
BINS = np.array([1., 2., 4., 8.])


def sub(vertices, face, child):
    # Labels are global tetrahedron vertices. The missing vertex labels
    # the central child. The remaining three labels follow the affine map.
    center = np.mean(list(vertices.values()),axis=0)
    if face == child:
        return {k: center-(p-center)/2 for k,p in vertices.items()}
    return {k:(p+vertices[child])/2 for k,p in vertices.items()}


def weights():
    w=[]
    for i,j,k in WORDS:
        face={t:p.astype(float) for t,p in enumerate(S) if t!=i}
        a,b,c = [x/np.linalg.norm(x) for x in sub(sub(face,i,j),i,k).values()]
        w.append(np.arctan2(abs(a@np.cross(b,c)),1+a@b+b@c+c@a)/(2*np.pi))
    return np.array(w)


def projector(labels, w):
    _,idx = np.unique(labels,return_inverse=True)
    M = np.eye(idx.max()+1)[idx]
    return (M / (w@M)) @ (M.T*w)


def levels(w):
    return [projector(np.arange(64)//4**j,w) for j in (3,2,1,0)]


def drop(rho, a, b, regime=1):
    """Potential drop for constant flux per solid angle. Dimensionless."""
    rho = np.asarray(rho)
    if regime == 1:
        return np.log(b/a)*np.sqrt(rho)+(1/a-1/b)*rho
    def integrate(q):
        def x(r):
            z=q/r**2
            return (z+np.sqrt(z*z+4*z))/2
        return quad(x,a,b,epsabs=1e-12)[0]
    return np.vectorize(integrate,otypes=[float])(rho)


def stiffness(rho,a,b,regime=1):
    if np.min(rho)<=0:
        raise ValueError("The Hessian needs strictly positive sector means")
    if regime == 1:
        return (1/a-1/b)+np.log(b/a)/(2*np.sqrt(rho))
    def integrate(q):
        def dx(r):
            z=q/r**2
            return (1+(z+2)/np.sqrt(z*z+4*z))/(2*r*r)
        return quad(dx,a,b,epsabs=1e-12)[0]
    uniq,idx=np.unique(rho,return_inverse=True)
    return np.array([integrate(q) for q in uniq])[idx]


def action(x,w,radii=BINS):
    total=0.
    for p,a,b in zip(levels(w)[1:],radii,radii[1:]):
        q=p@x
        total+=w@((2/3)*np.log(b/a)*q**1.5 + .5*(1/a-1/b)*q**2)
    return total


def gradient(x,w,radii=BINS,regime=1):
    return sum(drop(p@x,a,b,regime) for p,a,b in zip(levels(w)[1:],radii,radii[1:]))


def response(x,w,radii=BINS,regime=1):
    # Derivative of the potential, self-adjoint in the flux quadrature.
    return sum(stiffness(p@x,a,b,regime)[:,None]*p
               for p,a,b in zip(levels(w)[1:],radii,radii[1:]))


def isolated(x,w,radii=BINS):
    return 2*response(4*x,w,radii)-response(x,w,radii)


def recover(K):
    """Recover weights and prefix projectors from K in an unknown leaf order.

    Off-diagonal nonzeros locate the four faces. All face weights are 1/4.
    Inside each face the smallest normalized overlap separates siblings.
    """
    adjacency=K>1e-12
    faces,idx=np.unique(adjacency,axis=0,return_inverse=True)
    if faces.shape!=(4,64) or not np.all(faces.sum(1)==16):
        raise ValueError('unexpected face partition')
    w=np.zeros(64)
    parents=np.zeros(64,int)
    for i,mask in enumerate(faces):
        ind=np.flatnonzero(mask)
        subK=K[np.ix_(ind,ind)]
        # detailed balance gives w_j/w_0 = K_0j / K_j0
        odds=subK[0,:]/subK[:,0]
        w[ind]=odds/(4*odds.sum())
        common=subK/w[ind]
        same=common>common.min()+1e-10
        groups,key=np.unique(same,axis=0,return_inverse=True)
        if groups.shape!=(4,16) or not np.all(groups.sum(1)==4):
            raise ValueError('unexpected parent partition')
        parents[ind]=4*i+key
    return w, [np.outer(ONES,w),projector(idx,w),projector(parents,w),np.eye(64)]


def spectral(K,w):
    """Quadratic selector from an operator with three distinct response bands."""
    v=np.sqrt(w)
    eig=np.linalg.eigvalsh((v[:,None]*K)/v)
    bands=np.unique(eig.round(9))
    if len(bands)!=3:
        raise ValueError('response is not a three-band operator')
    lo,mid,hi=[np.mean(eig[eig.round(9)==x]) for x in bands]
    I=np.eye(64)
    return (K-lo*I)@(hi*I-K)/((mid-lo)*(hi-mid)), np.array([lo,mid,hi])


def direct_frame(conditional):
    """Shortest proper rotation of sqrt(weights) to the uniform vector, then Hadamard."""
    u=np.sqrt(conditional)
    v=np.ones(4)/2
    L=np.outer(v,u)-np.outer(u,v)
    O=np.eye(4)+L+L@L/(1+u@v)
    return H4.T@O/2


def tree_frame(w):
    rows=[]
    roots=[]
    for size in (64,16,4):
        layer=[]
        for start in range(0,64,size):
            bins=np.arange(start,start+size).reshape(4,-1)
            mass=w[bins].sum(1)
            M=np.zeros((4,64))
            for j,indices in enumerate(bins):
                M[j,indices]=w[indices]/np.sqrt(mass[j])
            L=direct_frame(mass/mass.sum())@M
            if size==64:
                roots.append(L[:1])
            layer.append(L[1:])
        rows.append(np.stack(layer))
    return roots[0][0],rows


def carrier_values(e):
    """The full nonlinear complex return, from three independent unit preparations."""
    out=[]
    for j in range(3):
        z=np.eye(8)[j].astype(complex)
        end=e.evolve(e.analytic(z,0)).y[:,-1]
        out.append(e.bright.T@end*np.exp(1j*e.time)/np.sqrt(e.n))
    return np.column_stack(out)


def return_map(w, step):
    # First available node (deepest) waits two epochs, its parent one,
    # the last available node (root) zero. No list of mode labels is used.
    root,layers=tree_frame(w)
    M=np.outer(root,root)
    for delay,layer in enumerate(layers):
        M=M+sum(B.T@np.linalg.matrix_power(step,delay)@B for B in layer)
    return M/w[:,None]


def physical_echo(x,w):
    """Nonlinear simulation with finite delays and one common carrier correction."""
    root,layers=tree_frame(w)
    e=Echo()
    y=(root@x)*root.astype(complex)
    states=0
    for delay,layer in enumerate(layers):
        for B in layer:
            b=B@x
            if delay:
                z=np.r_[b,np.sqrt(max(0.,1-np.vdot(b,b).real)),np.zeros(4)]
                state=e.analytic(z,0)
                for _ in range(delay):
                    state=e.evolve(state).y[:,-1]
                b=e.bright.T@state*np.exp(1j*delay*e.time)/np.sqrt(e.n)
                states+=1
            y+=B.T@b
    return y/w,states
