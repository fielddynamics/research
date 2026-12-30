from model import *
import sympy as sp
from scipy.optimize import brentq
from stability import blocks, reduce7
from math import log,pi
def mean(n):
    return np.kron(np.eye(n),np.ones((64//n,64//n))/(64//n))
p0,p1,p2,I=map(mean,[1,4,16,64])
D1,D2,D3=p1-p0,p2-p1,I-p2
R=act((0,2,3,1))
Q=(I+R+R@R)/3
N=D2+2*D3
def sweep_tests():
    assert np.array_equal(8*D2,(7*I-(4*p1+2*p2+I))@(4*p1+2*p2))
    assert np.array_equal(N@(2*I-N),D2)
    assert np.all(D3@chi==chi) and np.all(D2@standard()==standard())
    assert np.all(D3@((f==0)*chi)==(f==0)*chi)
    for j,d in enumerate((D1,D2,D3)):
        assert np.array_equal(d@d,d)
        assert np.allclose(Q@d,d@Q)
        assert np.trace(d)==3*4**j and abs(np.trace(Q@d)-4**j)<1e-12
    for s in [-1,0,1]:
        assert abs(np.trace(Q@(D1+s*D2+D3))-(17+4*s))<1e-12
    print('equal-area ranks 3 12 48, invariant 1 4 16, trace 13 17 21')
    # Independent radial solid-angle weights, without equal-child assumption.
    def solid(tri):
        a,b,c0=np.array(tri)/np.linalg.norm(tri,axis=1)[:,None]
        return 2*np.arctan2(abs(np.linalg.det([a,b,c0])),1+a@b+a@c0+b@c0)
    weights=np.array([solid(t) for t in tiles])/(4*pi)
    assert abs(weights.sum()-1)<1e-12
    W=np.diag(weights)
    ps=[p@W/(p@weights)[:,None] for p in (p0,p1,p2,I)]
    assert np.allclose(ps[2]@chi,0) and np.allclose(ps[2]@((f==0)*chi),0)
    for j in range(3):
        d=ps[j+1]-ps[j]
        assert np.allclose(W@d,d.T@W) and np.allclose(d@d,d) and np.allclose(d@Q,Q@d)
        assert abs(np.trace(Q@d)-4**j)<1e-10
    print('radial weights give same ranks and finest signed detail')
    for s in (1,-1):
        h=surface(s)
        print('parity, ranks [H,P1] [H,P2] [H,N]',s,*[sp.Matrix((64*(h@p-p@h)).astype(int)).rank() for p in (p1,p2,N)])
def coupled():
    b=np.array([0,0,0,1,1,1,1])
    d=reduce7((16*D2).astype(int))/16
    assert np.array_equal(d,np.outer(b,b)/4)
    assert np.array_equal(reduce7((16*N).astype(int))/16,2*np.eye(7)-d)
    w,x=sp.symbols('w x')
    a,b=blocks(-1)
    A,B=[sp.Matrix(m.astype(int))-w*sp.Matrix((4*d).astype(int))/4 for m in [a,b]]
    p=sp.cancel((-A*B).charpoly(x).as_expr()/x)
    coeff=sp.Poly(p,x).all_coeffs()
    print('degree-six polynomial coefficients',coeff)
    assert sp.expand(coeff[-1]+6*(17*w+28)*(61*w+332))==0
    assert all(all(y>=0 for y in sp.Poly(y0,w).all_coeffs()) for y0 in coeff[:-1])
    assert all(sp.Matrix(a.astype(int)).charpoly(x).as_expr().coeff(x,i)>0 for i in range(1,8))
    def gamma(w):
        return np.sqrt(max(np.linalg.eigvals(-(a-w*d)@(b-w*d)).real))
    for rate in [0,.5,1,2,3,4]:
        print('rate, growth, bare echo product',rate,gamma(rate),gamma(rate)*pi/rate if rate else '-')
    fit=brentq(lambda t:gamma(t)*pi/t-log(2),2,3)
    print('tuned matching coefficient, NOT predicted',fit)
if __name__=='__main__':
    sweep_tests()
    coupled()
