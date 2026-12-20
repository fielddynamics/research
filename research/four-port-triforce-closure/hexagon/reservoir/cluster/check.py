"""Run python check.py with numpy, scipy and sympy. No random sampling."""
import csv
from collections import Counter
from itertools import permutations, product
from fractions import Fraction
import numpy as np
from scipy.linalg import solve_discrete_lyapunov
from scipy.special import hyp1f1, i0e
from scipy.integrate import quad
import model as m


def save(name, rows):
    with open(name+'.csv','w',newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def sphere(n,x):
    a=n/2
    def raw(j):
        pref=np.prod([(i+1)*a/(a+i) for i in range(j)])
        return pref*hyp1f1(j+1,a+j,-x*a)
    mean=raw(1)/raw(0)
    return 1-mean,raw(2)/raw(0)-mean**2


def finite():
    rows=[]
    for n in [4,21,42,63,126,189]:
        a=n/2
        kl=np.log1p(-1/a)+1/(a-1)
        for x in [0,.01,.1,.5,1,2,5]:
            b,h=sphere(n,x)
            eps=1e-5
            assert abs(h-(sphere(n,x+eps)[0]-sphere(n,x-eps)[0])/(2*eps))<1e-8
            if x==0:
                assert np.isclose(h,(n-2)/(n+2))
            if n==4 and x==1:
                assert np.isclose(b,1/np.tanh(x)-1/x)
            rows.append(dict(n=n,N=a,x=x,KL=kl,b=b,Hperp=b/x if x else h,
                             Hparallel=h,target_perp=1/(1+x),target_parallel=1/(1+x)**2))
            if x==1:
                print("sphere",n,kl,b,h)
    save('sphere',rows)


def jumps():
    # Positive continuous jump rates yield uniform product permutations at equilibrium.
    gc=np.log(9/5)/4
    gl=np.log(3645/16)/12
    assert np.allclose([4*gc,gc+3*gl],np.log([9/5,9/2]))
    Q=np.zeros((4,4))
    for i in range(4):
        for j in range(i+1,4):
            v=np.eye(4)[i]-np.eye(4)[j]
            Q-=(gc if i==0 else gl)*np.outer(v,v)
    from scipy.linalg import expm
    assert np.allclose(expm(Q),np.array(m.F,float))
    field=np.array(m.U*m.v,int)
    P=np.array(m.U[:,[0,7,14]],int)
    idx=np.arange(64).reshape(4,4,4)
    hist=Counter()
    for a,b,c in product(permutations(range(4)),repeat=3):
        z=field[idx[np.ix_(a,b,c)].ravel()].ravel()@P
        hist[Fraction(int(3*(z@z)-z.sum()**2),6*192**2)]+=1
    assert sum(hist.values())==24**3
    print("swap orbit",sorted(hist.items()))
    save("jump", [dict(u=str(u),count=h) for u,h in sorted(hist.items())])


def gaussian_kl(e):
    # Density divided by unit exponential. Integrate q*(r log r-r+1).
    d=abs(e[1]-e[0])/sum(e)
    if d<1e-12:
        return 0.
    def integrand(u):
        ell=-.5*np.log1p(-d*d)+u*d/(1+d)+np.log(i0e(u*d/(1-d*d)))
        g=(ell**2*(.5+ell/3+ell**2/8+ell**3/30) if abs(ell)<1e-3
           else np.exp(ell)*ell-np.expm1(ell))
        return g*np.exp(-u)
    return quad(integrand,0,120,epsabs=1e-23,epsrel=1e-8)[0]


def networks():
    H=np.eye(21)[:,[0,7,14]]@np.array([[0,2],[1,-1],[-1,-1]])/np.sqrt([2,6])
    U=np.array(m.U,float)/np.sqrt(192)
    d=np.array([3,-1,-1,-1])
    B=np.ones((4,4))/4+np.outer(d,d)/12
    bright=U.T@np.kron(B,np.kron(B,B))@U
    assert np.isclose(bright.trace(),7)
    dark=np.eye(21)-bright
    assert np.allclose(np.linalg.eigvalsh(H.T@dark@H),[2/9,2/3])
    rows=[]
    covs={}
    for name,local in [('CM',m.C*m.M),('CSM',m.T)]:
        T=np.array(local,float)
        assert np.isclose(np.linalg.norm(T,2),5/9)
        for k in (1,2,3):
            for g in (0,.25,.5,1):
                if k==1 and g!=0:
                    continue
                mix=(1-g)*np.eye(k)+g*np.ones((k,k))/k
                A=np.kron(mix,T)
                I=np.eye(21*k)
                assert np.isclose(np.linalg.norm(A,2),5/9)
                for key,Q in [('white',I),('circulation',np.kron(np.eye(k),dark)),
                              ('balanced',I-A@A.T)]:
                    S=solve_discrete_lyapunov(A,Q)
                    assert np.linalg.norm(S-A@S@A.T-Q)<1e-10
                    assert np.linalg.eigvalsh(S).min()>-1e-11
                    covs[f'{name}_{k}_{int(100*g)}_{key}']=S
                    probe=H.T@S[:21,:21]@H
                    e=np.linalg.eigvalsh(probe)
                    assert min(e)>0
                    kl=gaussian_kl(e)
                    weights=e/sum(e)
                    b=1-sum(weights/(1+2*weights))
                    h=2*sum((weights/(1+2*weights))**2)
                    if key=='balanced':
                        assert np.allclose(S,I) and kl==0
                    if key=='circulation':
                        assert kl>.001
                    rows.append(dict(step=name,cells=k,mixing=g,drive=key,
                         N_PR=np.trace(S)**2/(2*np.sum(S*S)),small=e[0],large=e[1],
                         KL=kl,b1=b,Hparallel1=h))
                    if name=='CM' and (k==1 or g==.5):
                        print(rows[-1])
    save("networks",rows)
    np.savez_compressed('covariances.npz',**covs)


if __name__=='__main__':
    finite()
    jumps()
    networks()
