"""First phase crossings in the exact reflection-odd subspace."""
from stability import *
from sweeps import N
from scipy.optimize import brentq
from scipy.linalg import eig
from math import log
def rates(omega):
    a,b=blocks(-1)
    offset=omega*(U.T@N@U/6-2*np.eye(7))
    a,b=a+offset,b+offset
    D=np.block([[0*a,a],[-b,0*b]])
    ex,vec=eig(D)
    signed=U.T@chi/6
    ref=np.zeros(7);ref[0]=-1
    measure=ref-(signed-ref)/3
    source=np.r_[np.zeros(7),ref]
    weights=(np.r_[np.zeros(7),measure]@vec)*np.linalg.solve(vec,source)
    i=np.argmax(ex.real)
    gamma=ex[i].real
    print('gamma, phase coefficient, interval',gamma,weights[i],log(2)/gamma)
    print('gamma times bare transfer, signed orbit period',gamma*np.pi/4,gamma*np.pi/(3+omega))
    # Remove the neutral phase and norm chain by exact rational cancellation.
    a,b=map(lambda x:sp.Matrix((4*x).astype(int))/4,[a,b])
    z=sp.symbols('z')
    row=sp.Matrix(1,7,[int(round(j*3)) for j in measure])/3
    F=sp.factor((row*(z*sp.eye(7)+b*a).inv()*sp.Matrix(ref.astype(int)))[0])
    print('phase transfer in squared spectral parameter:',F)
    num,den=sp.fraction(F)
    roots=sp.nroots(den)
    coeff=np.array([float(num.subs(z,r)/sp.diff(den,z).subs(z,r)) for r in roots])
    roots=np.array([float(r) for r in roots])
    assert np.all(roots[:-1]<0) and abs(roots[-1]-gamma**2)<1e-10
    assert abs(coeff.sum()-1)<1e-10 and coeff[-1]>0
    print('cosine and cosh coefficients',coeff)
    g=lambda t: np.sum(coeff[:-1]*np.cos(np.sqrt(-roots[:-1])*t))+coeff[-1]*np.cosh(gamma*t)
    return gamma,g

def nonlinear(tol,depths,omega):
    h=reduce7(surface(-1))+omega*(U.T@N@U/6-2*np.eye(7))
    # Only representatives 0,1,3,6 belong to aperture. 0 and 6
    # share a radius. Other pairs have equal magnitudes in this symmetry.
    sign=U.T@chi/6
    def fn(t,w):
        r=abs(w)
        r[0]=r[6]=np.hypot(r[0],r[6])/np.sqrt(2)
        r[sign==0]=0
        return -1j*(h@w+(r/(1-r)-6)*w)
    eps=.001
    def stop(t,w):
        a=sign*w
        return np.angle(3*a[0]/(a[1]+a[3]+a[6]))-eps
    stop.terminal=True
    stop.direction=1
    times=[]
    for m in depths:
        w0=.5*sign.astype(complex)
        w0[0]*=np.exp(1j*eps*2.**(-m))
        sol=solve_ivp(fn,(0,70),w0,rtol=tol,atol=tol*.01,method='DOP853',max_step=.08,events=stop)
        assert sol.status==1
        times.append(sol.t[-1])
    return np.array(times)
if __name__=='__main__':
    for omega in (0,1):
        print('clock coefficient',omega)
        g,signal=rates(omega)
        depths=range(4,17)
        t1=nonlinear(2e-10,depths,omega)
        t2=nonlinear(2e-12,depths,omega)
        print('largest change under tolerance refinement',max(abs(t1-t2)))
        print('m linear crossing, nonlinear crossing, gamma times nonlinear interval')
        for i,m in enumerate(depths):
            t=brentq(lambda t:signal(t)-2**m,0,70)
            print(m,round(t,8),round(t2[i],8),round(g*(t2[i]-t2[i-1]),8) if i else '-')
        assert abs(g*(t2[-1]-t2[-2])-log(2))<.001
