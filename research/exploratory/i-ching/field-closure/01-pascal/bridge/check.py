"""Run from any directory with Python, NumPy and SciPy. No network or source checkout needed."""
from pathlib import Path
from itertools import product
import numpy as np
from scipy.linalg import expm
from importlib.util import spec_from_file_location, module_from_spec
spec=spec_from_file_location("native_study",Path(__file__).resolve().parents[1]/"native"/"check.py")
native=module_from_spec(spec)
spec.loader.exec_module(native)

def eq(x,y):
    np.testing.assert_array_equal(x,y)

def near(x,y,tol=1e-12):
    np.testing.assert_allclose(x,y,atol=tol,rtol=tol)

D=range(4)
W=2*np.eye(4,dtype=int)-1
W[0,:]=W[:,0]=1
eq(W@W,4*np.eye(4))
near(np.linalg.det(W),-16)
E=np.zeros((4,)*4,dtype=int)
for w,sign in zip(native.words,native.chi):
    E[w]=sign
a3=E.sum(axis=3)
vs=np.array([a3[i,j,:] for i,j in native.pairs])
eq(vs[:,0],native.v)
eq(vs.T@vs,8*np.eye(4)-2)
eq(vs.sum(axis=1),0)
eq(native.rows@vs,0)
eq(native.cols@vs,0)
eq(native.transpose@vs,-vs)
# Check propagation of ALL 4 candidate triangles by the 36-site Hamiltonian.
A,B=np.zeros((2,36,4),dtype=int)
A[:12]=B[12:24]=vs
eq(native.H@A,A+B)
eq(native.H@B,A+B)
near(expm(-1j*np.pi/2*native.H)@B,-A)

def transform(x):
    # Normalized mode product. Integer signs, exact dyadic scaling.
    for _ in range(x.ndim):
        x=np.tensordot(x,W,axes=(0,0))
    return x/2**x.ndim

def load(b):
    rows=b.sum(axis=2)
    return np.array([rows[i,j] for i,j in native.pairs])

def shell(n):
    b=np.zeros((4,)*n,dtype=int)
    for (i,j,k,l),z in zip(native.words,native.chi):
        b[(i,j,k)+(l,)*(n-3)]=z
    return b

def walsh():
    print('depth   addresses   W support   |pool then W then L|²   |W then pool then L|²')
    for n in range(3,10):
        m=n-3
        b=shell(n)
        c=transform(b).reshape(4,4,4,-1)
        pool=b.reshape(4,4,4,-1).sum(axis=3)
        eq(pool,a3)
        out=load(transform(pool))
        eq(out,2*native.v)
        tau=np.zeros(4**m,dtype=int)
        for j in range(m):
            tau^=(np.arange(len(tau))>>(2*j))&3
        eq(c,-(2.**(4-n))*E[:,:,:,tau])
        eq(np.sum(c*c),24)
        pc=c.sum(axis=3)
        if m:
            eq(pc,-(2.**(n-4))*a3)
            eq(load(pc),0)
            for t in D:
                eq(load(c[:,:,:,tau==t].sum(axis=3))/2**(m-1),vs[:,t])
        else:
            eq(load(pc),2*native.v)
        print(f'{n:5d} {b.size:11d} {np.count_nonzero(c):11d} {out@out:21.0f} {load(pc)@load(pc):21.0f}')

def contact_probes():
    # 4q are integer centered third-slot weights.
    probes=4*np.eye(4,dtype=int)-1
    eq(probes,native.T@native.T.T)
    eq(probes.sum(axis=0),0)
    obs=np.array([native.R*(probes[t,[k for i,j,k,l in native.words]]) for t in D])
    eq(obs@native.chi,4*vs.T)
    # Identity for every input in the full 24-dimensional space.
    eq(np.einsum('it,tij->j',vs,obs),4*native.chi)
    flip=native.chi*np.array([-1 if i==0 else 1 for i,j,k,l in native.words])
    b=np.zeros((4,)*3,dtype=int)
    for w,x in zip(native.words,flip):
        b[w[:3]]=x
    eq(load(b),0)
    eq(load(transform(b)),2*native.v)
    print('Four centered probes, each normalized by 6, for signed and six-flip inputs')
    for z in [native.chi,flip]:
        scores=np.einsum('it,tij,j->t',vs,obs,z)/24
        near(scores.mean(),native.chi@z/24)
        print(scores,'mean',scores.mean())
    for t in range(4):
        toggled = native.chi * [(-1 if i==t else 1) for i,j,k,l in native.words]
        scores = np.einsum('it,tij,j->t',vs,obs,toggled)/24
        near(scores,(1+2*np.eye(4)[t])/3)
    # An independent change to the generator is necessary for this probe.
    # Modulate the 12x24 link by each scaled centered mask and reverse its sign.
    slopes=[]
    for p in obs:
        link=np.zeros((60,60),int)
        link[36:48,:24]=native.M@p
        link[:24,36:48]=link[36:48,:24].T
        plus=native.K+link
        minus=native.K-link
        eq(plus.T,plus)
        eq(minus.T,minus)
        slopes.append((plus-minus)[36:48,:24]//2)
    eq(np.einsum('it,tij->j',vs,slopes),-4*native.chi)
    # One generic weighting plus ordinary contact sums has full column rank.
    z=np.array([-3,-1,1,3])
    projection=native.R*z[[k for i,j,k,l in native.words]]
    eq(np.linalg.matrix_rank(np.vstack([native.R,projection])),24)
    print('Reciprocal probe derivative recovers chi projection for every input.')
    print('All four triangles transfer exactly. Their sum vanishes and their Gram matrix is 8I - 2J.')

def contact_geometry():
    # Convention w_i = sign vectors, tetrahedron centred at zero.
    tips=native.T
    for n in [3,4,5,8,12,18]:
        for (i,j,k,l),z in zip(native.words,native.chi):
            def point(w):
                return sum(2.**(-r)*tips[d] for r,d in enumerate(w,1))
            a=point((i,j,k)+(l,)*(n-3))
            b=point((i,j,l)+(k,)*(n-3))
            eq(a-b,2.**(-n)*(tips[k]-tips[l]))
            eq(2**n*(a-b),tips[k]-tips[l])
            near((4*tips[i]+2*tips[j]+tips[k]+tips[l])/8,a+2.**(-n)*tips[l])
            # For h=1,2,4,... the sorted multiplicities of the limiting shell differ by one.
            h=2**(n-3)
            eq(2**n*a,4*h*tips[i]+2*h*tips[j]+h*tips[k]+(h-1)*tips[l])
    print('Pair spacing, direction and limit verified on six depths.')

def energy():
    # q is the four-face corrective response. The two specified entries are b/2.
    T=native.T/2
    near(T.T@T,np.eye(3))
    for s,d,t in product((-.1,0,.12),repeat=3):
        q=np.array([s+d,s-d,-s+t,-s-t])/2
        near(T@(T.T@q),q)
        near(q@q,s*s+(d*d+t*t)/2)
        # Real affine source-free equilibrium realizing this local value.
        u=T.T@q/(1-np.linalg.norm(q))
        near(T@u/(1+np.linalg.norm(u)),q)
    # Extra energy ratio under the work postulate. Use a stable series for W-r²/2.
    def extra(x):
        return sum(x**k/k for k in range(3,60))
    for a in (.01,.0001,.000001):
        print('record amplitude, excess ratio',a,extra(a/np.sqrt(2))/extra(a))
    near(extra(a/np.sqrt(2))/extra(a),1/np.sqrt(8),1e-7)
    # Study 22 unit-coupling trajectory with the candidate rescaling.
    print('  eps  eta   |alpha|.32      |cB|.32      |cA|.32    Im alpha/t4       Im cB/t4')
    native.simulate(0,.5)
    print('Expected Im(alpha)/t^4 limit',1/48)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    walsh()
    contact_geometry()
    contact_probes()
    energy()
    print('PASS')
