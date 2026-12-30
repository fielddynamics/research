"""Check the exceptional directions of the staggered carrier at zero frequency."""
import numpy as np
from scipy.linalg import eigvalsh,solve
from scipy.optimize import brentq
from energy17 import Response

def audit():
    r=Response('pattern')
    A=r.M[:264,:264]
    B=r.M[264:,264:]
    u=r.e[264:]
    gap=min(abs(eigvalsh(A)))
    assert gap>.019 and np.linalg.norm(r.w[264:])==0
    print('Amplitude absolute gap',gap)
    # Find the null cone of the quadratic phase stiffness.
    def stiffness(theta):
        n=np.array([np.sin(theta),np.cos(theta),0])
        def ray(k):
            D=r.change(n*k)[264:,264:]
            j=D.imag@u/k
            return (u@D.real@u)/k**2-j@solve(B+np.outer(u,u),j,assume_a='sym')
        return (4*ray(.0005)-ray(.001))/3
    theta=brentq(stiffness,0,np.pi/2)
    print('Angle from y (radians)',theta)
    w=r.w[:264]
    e0=2*r.mu*w
    E0=e0@solve(A,e0,assume_a='sym')
    for a in (0.,theta-.001,theta,theta+.001,np.pi/2):
        n=np.array([np.sin(a),np.cos(a),0])
        for k in [.001,.0001,.00001]:
            D=r.change(n*k)
            assert np.max(abs(D[:264,264:]))==0
            E=e0+D[:264,:264]@w
            val=np.vdot(E,solve(A+D[:264,:264],E,assume_a='her')).real
            if k==.001:
                assert abs(val-r.sample(k,n)['energy'])<1.e-6
            if k==.00001:
                assert abs(val/E0-1)<1e-7
        print('Angle, energy near zero',a,val)
    print('PASS phase cone and amplitude-only response, limit',E0)

if __name__=='__main__':
    audit()
