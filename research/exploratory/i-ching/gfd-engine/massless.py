"""Static infrared susceptibility of the periodic solver. See MASSLESS.md."""
import numpy as np
from scipy.linalg import eigh, solve, eigvals
from scipy.optimize import brentq
from fractions import Fraction

from action_audit import rank_mod
from reference.gfd64.model import chi
from spectral import Lattice, P, ZERO
from mass_audit import matrices as matrix
from metric_test import background


def polynomial(k):
    return 161*k**4+2244*k**3-126180*k**2+648000*k-548208


critical = brentq(polynomial, 1.06, 1.061, xtol=1e-15)


def det(a):
    a=[[Fraction(int(v)) for v in row] for row in a]
    value=1
    for i in range(len(a)):
        pivot=next((j for j in range(i,len(a)) if a[j][i]),None)
        if pivot is None:
            return 0
        if pivot!=i:
            a[i],a[pivot]=a[pivot],a[i]
            value=-value
        value*=a[i][i]
        for j in range(i+1,len(a)):
            m=a[j][i]/a[i][i]
            a[j]=[v-m*w for v,w in zip(a[j],a[i])]
    return value


def certify(L):
    # Face-relabeling invariant coordinates, even under inversion.
    d=np.zeros((264,11),int)
    d[128,10]=1
    for i in range(128):
        f,c,u=(i//16)%4,(i//4)%4,i%4
        cls=0 if f==c==u else 1 if f==c else 2 if f==u else 3 if c==u else 4
        d[i,5*(i//64)+cls]=1
    d+=P.astype(int)@d
    norm=np.diag(d.T@d)
    def restricted(h):
        x=np.rint(36*h).astype(np.int64)
        assert np.array_equal(x,36*h)
        y=d.T@x@d
        assert not (y%norm[:,None]).any()
        assert np.array_equal(x@d,d@(y//norm[:,None]))
        return y
    a,b=restricted(L.h),restricted(L.mat(ZERO).real-L.h)
    # 12 distinct arguments certify equality of polynomials of degree <= 11.
    c=det(a)/polynomial(0)
    assert c!=0 and all(det(a+j*b)==c*polynomial(j) for j in range(-6,6))
    assert polynomial(Fraction(106,100))<0<polynomial(Fraction(1061,1000))
    z=np.r_[3*chi,2*chi,[0]*4,-2*chi,-3*chi,[0]*4]
    assert not np.any(np.rint(36*L.h).astype(int)@z*2+
                      np.rint(36*(L.mat(ZERO).real-L.h)).astype(int)@z*5)


def probes():
    s=np.zeros((264,3))
    s[128,0]=1
    s[64:128,1]=chi**2/24
    s[64:128,2]=chi/np.sqrt(24)
    return s


def scan():
    for law in ('uniform','resolved'):
        L=Lattice(law)
        h=L.mat(ZERO).real
        a=np.rint(36*h).astype(np.int64)
        assert np.array_equal(a,36*h) and rank_mod(a)==264
        assert np.max(np.abs(h-L.h).sum(axis=1))<=1+1e-12
        print(law,'rank 264, gap',min(abs(eigh(h,eigvals_only=True))))
    certify(L)
    mu,z,f,B=background(.25)
    t=z/np.linalg.norm(z)
    s=np.column_stack((probes(),t))
    offset=np.diag(f-mu)
    edge=eigh(h,eigvals_only=True)[0]
    ray=np.array([1.,2.,3.])/np.sqrt(14)
    def check(label,kappa,extra,zero):
        H=lambda k: L.h+kappa*(L.mat(k)-L.h)+extra
        A=H(ZERO).real
        e,v=eigh(A)
        n=abs(e).argmin()
        print(label,'minimum |e|',abs(e[n]))
        assert np.count_nonzero(abs(e)<1e-10)==int(zero)
        R=np.zeros(s.shape[1])
        if zero:
            u=v[:,n]
            drive=np.stack([kappa*L.mat(ZERO,i)@u for i in range(3)],axis=1)
            beta=-drive.conj().T@solve(A+np.outer(u,u),drive)
            beta-=np.eye(3)*(kappa/2*u@(h-L.h)@u)
            b=beta[0,0].real
            assert abs(b)>.005 and np.max(abs(beta-b*np.eye(3)))<1e-10
            R=(s.T@u)**2/b
            print('curvature',b,'residues',R)
        def read(k):
            a=H(k)
            assert np.allclose(a,matrix_resolved(kappa,k)+extra,rtol=0,atol=1e-14)
            return np.diag(s.T@solve(a,s,assume_a='her')).real
        if not zero:
            print('finite static response',read(ZERO))
        for axis in [*np.eye(3),ray]:
            scaled=np.array([q*q*read(q*axis) for q in [.004,.002,.001]])
            # Richardson extrapolation cancels the regular q² term.
            estimate=(4*scaled[-1]-scaled[-2])/3
            assert np.allclose(estimate,R,rtol=2e-6,atol=1e-7)
        if zero:
            return b,R
    matrix_resolved=matrix('resolved')
    check('bare',1,0,False)
    assert abs(check('edge',1,-edge*np.eye(264),True)[1][1]-.041628)<1e-6
    assert abs(check('even crossing',critical,0,True)[1][1]-.116779)<1e-6
    assert check('signed crossing',2.5,0,True)[1][2]<-27
    check('amplitude',1,offset+2*B,False)
    b,R=check('phase',1,offset,True)
    assert abs(R[1])<1e-20 and R[2]>.87
    alpha=t@solve(h+offset+2*B,t)
    print('inverse amplitude weight',alpha,'phase speed',np.sqrt(b/alpha))
    for q in [.01,.002]:
        m=L.mat(q*ray)+offset
        w2=eigvals((m+2*B)@m)
        observed=w2[abs(w2).argmin()]/q**2
        print('q, squared phase speed',q,observed)
        assert abs(observed-b/alpha)<q*q*3
    print('PASS static susceptibility, critical couplings, phase and amplitude distinction')


if __name__=='__main__':
    scan()
