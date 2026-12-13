"""Evaluate the candidate contours and the existing AQUAL annulus solver separately."""
import sys
import numpy as np
from scipy.optimize import brentq
from shells import HERE,save

sys.path.insert(0,str(HERE.parents[1]/'aqual/tetrahedral-mode-conversion'))
import tetrahedral_response as aq

FIT=74/27
def sextic(theta,lam):
    return 2*(1+lam*np.sin(3*theta)**2/2)**(-1/6)

def hexagon(theta):
    return np.sqrt(3)/np.cos(theta % (np.pi/3)-np.pi/6)

def channel(theta,h):
    # Normalized radius rho=r/2. Divide the product difference by h^2.
    if h==0:
        return 2.
    if h==1:
        return hexagon(theta)
    def residual(rho):
        return (1-rho**2)*(2-h*h*(1+rho**2))-4*h**4*rho**6*np.sin(3*theta)**2/27
    return 2*brentq(residual,0,min(1,hexagon(theta)/(2*h)),xtol=2e-14)

def gap(branch,share):
    ans=aq.conversion(share,branch,8)
    # Match the normalization of the unit S tensor in Study 03.
    z,v,u=[1.5*ans[k]['potential_at_r2'] for k in (0,4,6)]
    def U(x):
        H4=sum(x**4)-3/5
        H6=np.prod(x)**2+H4/22-1/105
        return z+v*H4+u*H6
    main=np.array([2.,-1,-1])/np.sqrt(6)
    mid=np.array([0.,1,-1])/np.sqrt(2)
    G=U(main)-U(mid)
    np.testing.assert_allclose(G,u/54,atol=1e-14)
    return dict(branch=branch,share=share,c4=v,c6=u,main=U(main),mid=U(mid),gap=G,
                flux_gap=1.5*ans[6]['boundary_flux']/54)

if __name__=='__main__':
    rows=[gap(b,m) for b in [0,1] for m in [.35,.45,.5,.75]]
    save('gaps.csv',rows)
    shapes=[]
    for h in [0,.25,.5,.75,.9,.95,.99,.999,1]:
        shapes.append(dict(h=h,mid=channel(np.pi/6,h),at_15deg=channel(np.pi/12,h)))
    save('contours.csv',shapes)
    print('p=6',sextic(np.pi/6,4/9),'best convex midpoint',sextic(np.pi/6,1))
    print('15 degrees, sextic vs side',sextic(np.pi/12,FIT),hexagon(np.pi/12))
