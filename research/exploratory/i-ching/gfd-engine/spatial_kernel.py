"""3D static Green functions of the acoustic branch, with no prescribed inverse Laplacian."""
from itertools import permutations
import numpy as np
from scipy.linalg import solve, cholesky
from acoustic import background, H, zero
from spectral import Lattice
from reference.gfd64.model import T
from invariant16 import sample as midpoint, b as curvature

Q=6.
P=np.array(list(permutations(range(4))))
D=T[1:]-T[0]


class Kernel:
    def __init__(self):
        u,mu,L,F,s=background(Q)
        self.u,self.F,self.s=u,F,s
        lat=Lattice('resolved')
        self.m=lat.m
        self.H0=lat.h+L
        z=u*np.sqrt(Q)
        self.left=2*(lat.m@z[132:]).T
        self.right=-2*(lat.m.transpose(0,2,1)@z[:132]).T
        rows=np.sum(abs(lat.m),axis=0)
        assert max(rows.sum(0).max(),rows.sum(1).max())<=1+1e-12

    def sample(self,p,margin=0.):
        # p_j is the phase of hopping to S_j, relative to S_0.
        a=np.exp(1j*p)
        w=np.einsum('i,ijk->jk',a,self.m)
        B=self.H0.astype(complex)
        B[:132,132:]=w
        B[132:,:132]=w.conj().T
        A=B+self.F
        if margin:
            cholesky(A-margin*np.eye(264),check_finite=False)
        scalar=(self.s@solve(A,self.s,assume_a='pos')).real
        J=np.vstack((self.left,self.right*a.conj()))
        if not np.any(p):
            assert np.linalg.norm(self.u@J)<1e-12
            B+=np.outer(self.u,self.u)
        current=J.conj().T@solve(B,J,assume_a='pos')
        return scalar,current

    def grid(self,N,certify=False):
        s=np.full((N,N,N),np.nan)
        cur=np.empty((N,N,N,4,4),complex)
        count=0
        for address in np.ndindex(s.shape):
            if np.isfinite(s[address]):
                continue
            p=np.array((0,*address))
            val,r=self.sample(2*np.pi*p/N,np.pi/N if certify else 0.)
            count+=1
            perm=p[P]
            t=(perm[:,1:]-perm[:,0:1])%N
            loc=tuple(t.T)
            block=r[P[:,:,None],P[:,None,:]]
            s[loc]=val
            cur[loc]=block
            neg=tuple((-t%N).T)
            s[neg]=val
            cur[neg]=block.conj()
        print('Grid',N,'distinct solves',count,'minimum tested margin',np.pi/N if certify else 0.,flush=True)
        # Direct solves at generic non-representative points check the unfolding.
        for xyz in np.random.default_rng(31415).integers(0,N,size=(9,3)):
            q=tuple(xyz)
            v,r=self.sample(2*np.pi*np.r_[0,xyz]/N)
            assert abs(s[q]-v)<1e-9 and np.linalg.norm(cur[q]-r)<1e-8
        scalar=np.fft.ifftn(s)
        real=np.fft.ifftn(cur,axes=(0,1,2))
        assert max(abs(scalar.imag).max(),abs(real.imag).max())<1e-11
        # Independently constructed site-centered currents, compared at a tilted momentum.
        q=(1,2,3)
        k=np.linalg.solve(D,2*np.pi*np.array(q)/N)
        _,ref=midpoint(np.linalg.norm(k),k,centered=True)
        assert np.linalg.norm(T.T@cur[q]@T-ref)<1e-9
        return scalar.real,real.real


def calculate(N=40,certify=False):
    a,b=Kernel().grid(N,certify)
    out=[]
    for j in range(1,N//4+1):
        h=(j,-j,-j)
        assert np.array_equal(h@D,[4*j,0,0])
        v=T.T@b[h]@T
        out.append(dict(r=4*j,contact=float(a[h]),longitudinal=float(v[0,0]),
                        transverse=float(v[1,1])))
    return out


def metadata():
    small=calculate(16)
    large=calculate(40,True)
    for i,r in enumerate(small):
        assert abs(r['contact']-large[i]['contact'])<2e-13
    limit=4*Q*curvature*abs(np.linalg.det(D))/(4*np.pi)
    for i,r in enumerate(large[:6]):
        assert r['longitudinal']<0<r['transverse']
        assert r['contact']>0
        if i:
            assert r['contact']<large[i-1]['contact']/40
        if 4<=i<=5:
            fit=r['r']**3*(r['transverse']-r['longitudinal'])/3
            assert abs(fit/limit-1)<.04
    return dict(limit=limit,rows=large[:6])


if __name__=='__main__':
    for n in (16,40):
        for r in calculate(n,n==40):
            print(r,flush=True)
