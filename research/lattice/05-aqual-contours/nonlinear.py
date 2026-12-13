"""Independent nonlinear AQUAL solve on 1 <= r <= S.

Real cos(3k phi) harmonics in an azimuthal frame aligned with the drive.
Chebyshev-Lobatto collocation in log radius. No second-order forcing supplied.
"""
from math import factorial
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import lpmv
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.interpolate import BarycentricInterpolator


def coefficients(x,b):
    if b==0:
        return x/(1+x)
    return 2*x/(1+2*x+np.sqrt(1+4*x))

def spherical(l,m,z,phi):
    """Value, latitude derivative and physical azimuth derivative on the unit sphere."""
    c=np.sqrt(1-z*z)
    a=np.sqrt((2*l+1)*(1+(m>0))*factorial(l-m)/factorial(l+m))
    p=a*lpmv(m,l,z)
    pm=0 if l==m else a*lpmv(m,l-1,z)
    dp=((l+m)*pm-l*z*p)/c
    return p*np.cos(m*phi),dp*np.cos(m*phi),-m*p*np.sin(m*phi)/c

def boundary(z,phi,psi):
    # Local azimuth phi = physical azimuth - psi/3.
    return (np.cos(psi)*z*(5*z*z-3)/(6*np.sqrt(3))
            +(1-z*z)**1.5*np.cos(3*phi)/np.sqrt(54))

def radial_grid(n,S):
    t=(1-np.cos(np.pi*np.arange(n)/(n-1)))*np.log(S)/2
    w=(-1.)**np.arange(n)
    w[[0,-1]]*=.5
    D=(w[None,:]/w[:,None])/(t[:,None]-t[None,:]+np.eye(n))
    D-=np.diag(D.sum(axis=1))
    return t,w,D

class Solver:
    def __init__(self,m,b,S=8.,n=36,L=12):
        self.m,self.b,self.S,self.L=m,b,S,L
        self.Q=m*m/(1-m)**(b+1)
        self.t,self.weights,self.D=radial_grid(n,S)
        r=self.r=np.exp(self.t)[:,None]
        self.x=self.slope(r)
        self.mu=coefficients(self.x,b)
        self.A=self.mu*(1+(1-self.mu)/(1+b*self.mu))
        # Fourier nodes on one fundamental sector and Gauss-Legendre latitude.
        z,w=leggauss(2*L+2)
        p=2*L+1
        self.z=np.repeat(z,p)
        self.phi=np.tile(2*np.pi*np.arange(p)/(3*p),len(z))
        self.w=np.repeat(w/(2*p),p)
        self.modes=[(l,k) for l in range(L+1) for k in range(0,l+1,3)]
        self.Y,self.B,self.C=np.array([spherical(l,k,self.z,self.phi)
                                       for l,k in self.modes]).transpose(1,0,2)
        self.linear=[]
        for l in range(L+1):
            M=self.D@((r*self.A)*self.D)-np.diag((l*(l+1)*r*self.mu).ravel())
            M[[0,-1]]=np.eye(n)[[0,-1]]
            self.linear.append(M)
        self.inverse=np.array([np.linalg.inv(self.linear[l]) for l,k in self.modes])

    def slope(self,r):
        z=self.Q/r**2
        if self.b==0:
            return (z+np.sqrt(z*z+4*z))/2
        return z+np.sqrt(z)

    def solve(self,eps,psi=0.,tol=2e-14):
        trace=eps*boundary(self.z,self.phi,psi)
        bc=np.zeros(len(self.modes))
        bc[self.modes.index((3,0))]=eps*np.cos(psi)/(3*np.sqrt(21))
        bc[self.modes.index((3,3))]=-eps/(15*np.sqrt(54*14/720))
        assert np.max(np.abs(bc@self.Y-trace))<2e-14
        v=np.zeros((len(self.r),len(bc)))
        for iteration in range(1,81):
            dr=(self.D@v)@self.Y/self.r
            dt=v@self.B/self.r
            dp=v@self.C/self.r
            x=self.x+dr
            mu=coefficients(np.sqrt(x*x+dt*dt+dp*dp),self.b)
            jr=mu*x
            # Subtract the background and the exact first derivative to precondition.
            residual=(jr-self.mu*self.x-self.A*dr)*self.w
            cross=(mu-self.mu)*self.w
            rhs=-self.D@(self.r**2*(residual@self.Y.T))
            rhs+=self.r**2*((cross*dt)@self.B.T+(cross*dp)@self.C.T)
            rhs[0]=bc
            rhs[-1]=0
            update=np.einsum('mij,jm->im',self.inverse,rhs)
            change=np.max(abs(update-v))
            if change<tol:
                break
            v=update
        else:
            raise RuntimeError('Iteration did not converge')
        self.psi=psi
        self.v=v
        self.interp=BarycentricInterpolator(self.t,v,wi=self.weights)
        flux=(self.r.ravel()**2)*(jr@self.w)
        self.checks=dict(iterations=iteration,update=change,flux_spread=np.ptp(flux)/self.Q,
                trace_error=max(np.max(abs(v[0]@self.Y-trace)),np.max(abs(v[-1]@self.Y))),
                min_radial=float(x.min()))
        return self

    def radius(self,theta,R=2.,z=0.):
        weights=np.array([spherical(l,m,z,theta-self.psi/3)[0] for l,m in self.modes])
        def f(r):
            return quad(self.slope,R,r,epsabs=1e-14)[0]+self.interp(np.log(r))@weights
        return brentq(f,1,self.S,xtol=1e-14)

    def read(self,R=2.):
        angle=self.psi/3
        # Four rays sufficient by threefold periodicity.
        u,v,p,q=[self.radius(angle+a,R) for a in [0,np.pi,np.pi/6,np.pi/6+np.pi]]
        nodal=(p+q)/2
        peak=(u+v)/2
        odd=(u-v)/(2*R)
        gap=(peak-nodal)/R
        return dict(positive=u,negative=v,node1=p,node2=q,odd=odd,
                    gap=gap,kappa=gap/odd**2,**self.checks)

if __name__=='__main__':
    for b in (0,1):
        for psi in (0,np.pi/2):
            print(b,psi,Solver(.5,b).solve(.04,psi).read())
