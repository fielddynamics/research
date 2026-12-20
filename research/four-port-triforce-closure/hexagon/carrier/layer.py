"""Normal incidence with variable index and impedance. All variables dimensionless."""
import csv
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp, quad

ROOT=Path(__file__).resolve().parent
E=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
W=np.diag([1.,-1.])
SEED=np.array([-1,0,1,1,0,-1],complex)
A=[(0,5),(2,1),(4,3)]
B=[(0,1),(2,3),(4,5)]

def profile(name,u):
    if name=='ramp':
        return u*u*(3-2*u),6*u*(1-u)
    if name=='bump':
        return 16*u*u*(1-u)**2,32*u*(1-u)*(1-2*u)
    raise ValueError(name)

def integrate(rhs,y,tol):
    sol=solve_ivp(rhs,(0,1),y.ravel(),method='DOP853',rtol=tol,atol=tol*0.01)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y[:,-1].reshape(y.shape)

def to_scatter(C):
    # C maps forward/back power amplitudes from left to right.
    a,b,c,d=C.ravel()
    return np.array([[-c,a*d-b*c],[1.,b]])/d

def layer(name,delta,w,m=2,tol=2e-12):
    # Local wave basis. Scaling the off-diagonals avoids subtracting
    # nearly equal numbers in the weak solar case.
    scale=delta if delta else 1.
    def rhs(u,y):
        f,df=profile(name,u)
        p=1j*w*np.exp(-delta*f)
        g=m*delta*df/2
        a,b,c,d=y
        return [p*a-g*scale*c,p*b-g*d/scale,-p*c-g*a/scale,-p*d-g*scale*b]
    C=integrate(rhs,E.astype(complex),tol)
    C[0,1]*=scale
    C[1,0]*=scale
    return C,to_scatter(C)

def basis(Z):
    return np.array([[Z**0.5,Z**0.5],[Z**-0.5,-Z**-0.5]])

def fields(name,delta,w,m=2,tol=2e-12):
    def rhs(u,y):
        phi=delta*profile(name,u)[0]
        n,Z=np.exp(-phi),np.exp(m*phi)
        return (1j*w*n*np.array([[0,Z],[1/Z,0]])@y.reshape(2,2)).ravel()
    M=integrate(rhs,E.astype(complex),tol)
    return M,np.linalg.solve(basis(np.exp(m*delta*profile(name,1)[0])),M@basis(1))

def moments(name,delta,m=2):
    # Coefficients of the ordered exponential M = I + iw P - w^2 Q ...
    def rhs(u,y):
        phi=delta*profile(name,u)[0]
        n,Z=np.exp(-phi),np.exp(m*phi)
        K=n*np.array([[0,Z],[1/Z,0]])
        return np.stack((K,K@y[:4].reshape(2,2))).ravel()
    P,Q=integrate(rhs,np.zeros((2,2,2)),2e-13)
    GL=basis(1)
    GR=basis(np.exp(m*delta*profile(name,1)[0]))
    C0,C1,C2=[np.linalg.solve(GR,M@GL) for M in (E,1j*P,-Q)]
    a,b,c=[C[1,0] for C in (C0,C1,C2)]
    d,e,f=[C[1,1] for C in (C0,C1,C2)]
    r0=-a/d
    r1=-(b+e*r0)/d
    r2=-(c+e*r1+f*r0)/d
    return P,Q,r0,r1,r2,float(abs(r1)**2+2*r0*r2.real)

def stage(pairs,S):
    M=np.zeros((6,6),complex)
    for i,j in pairs:
        M[np.ix_([i,j],[i,j])]=S
    return M

def cycle(S,opposite=False):
    first=stage(A,X@S@X if opposite else S)
    last=stage(B,S)
    v=SEED.copy()
    values=[]
    for j in range(4):
        a=abs((last.conj().T@v)[0])**2
        b=abs(v[0])**2
        values.append(13+8*a/(a+b))
        if j<3:
            v=last@first@v
    overlap=np.vdot(SEED,v)/np.vdot(SEED,SEED)
    return np.array(values),np.linalg.norm(v-overlap*SEED)/np.linalg.norm(SEED)

def verify():
    err=lambda M:np.max(np.abs(M))
    ideal=np.array([13.,17.,21.,13.])
    for phase in (0,.41,2.2):
        v,res=cycle(np.exp(1j*phase)*X)
        assert err(v-ideal)<1e-12 and res<1e-12
    print("Pure phase control passes")
    for name in ['ramp','bump']:
        assert profile(name,0)==(0,0) and profile(name,1)[1]==0
        delta=.2
        P,Q,r0,r1,r2,R2=moments(name,delta)
        assert abs(np.trace(Q)-P[0,1]*P[1,0])<1e-11
        print(name,"delta",delta,"P",P.ravel(),"Q",Q.ravel())
        print("r0,r1,r2",r0,r1,r2,"R0,R2",r0**2,R2)
        for w in (0,.001,.1,1,8,40):
            C,S=layer(name,delta,w)
            M,Cb=fields(name,delta,w)
            assert err(C-Cb)<2e-9 and abs(np.linalg.det(M)-1)<2e-9
            assert err(C.conj().T@W@C-W)<2e-9
            assert err(S.conj().T@S-E)<2e-9 and err(S-S.T)<2e-9
            if name=='bump':
                # For a mirror-symmetric lossless layer r/t is imaginary.
                h=-1j*S[0,0]/S[1,0]
                assert abs(h.imag)<1e-9
                spring=(X+1j*h.real*E)/(1+1j*h.real)
                assert err(cycle(S)[0]-cycle(spring)[0])<2e-8
                den=(2*h.real**2+1)*(h.real**10+8*h.real**8+9*h.real**6+5*h.real**4+3*h.real**2+1)
                defect=8*h.real**4*(3*h.real**2+2)**2/den
                vals,_=cycle(S)
                assert abs(vals[3]-vals[0]-defect)<2e-8
            if w<=.001:
                assert err(M-E-1j*w*P+w*w*Q)<3e-10
                assert abs(S[0,0]-r0-w*r1-w*w*r2)<3e-10
                assert abs(abs(S[0,0])**2-r0*r0-w*w*R2)<2e-12
            if w==0:
                assert abs(r0-np.tanh(delta*profile(name,1)[0]))<1e-13
            if w in (0,.1,1):
                print("w",w,"cycle and field defect",cycle(S))
        for m in (-1,0,1,2):
            for w in (0,1,5):
                C,S=layer(name,delta,w,m)
                assert err(C-fields(name,delta,w,m)[1])<1e-9
                if m==0:
                    assert abs(S[0,0])<1e-13
        # Real response symmetry under frequency reversal for real drive
        for w in (.05,.2):
            S=layer(name,delta,w)[1]
            assert err(layer(name,delta,-w)[1]-S.conj())<1e-10
        base=cycle(layer(name,delta,0)[1])[0]
        shifts=[cycle(layer(name,delta,w)[1])[0]-base for w in (.002,.001)]
        assert err(shifts[0]-4*shifts[1])<1e-9
        print("cycle limit",base,"quadratic coefficients (estimate)",shifts[1]*1e6)
        assert (err(base-ideal)<1e-10)==(name=='bump')
    print("Transfer, power, reciprocity and small-frequency tests passed")

def tables():
    c=299792458.
    a0=1.2e-10
    ell=c*c/a0
    rj=1.44*3.085677581491367e16
    print("ell_a in m",ell,"rJ/ell_a",rj/ell,"c/rJ",c/rj,"c/ell_a",c/ell)
    with (ROOT/'sweep.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('shape scale x delta m w R T R_over_T T_over_R P0 P1 P2 P3 field_defect reversed_A_P3'.split())
        for name in ('ramp','bump'):
            for scale,length in [('solar',rj),('transition',ell)]:
                for x in (.1,1.,2.):
                    d=x*length/ell
                    for m in (2,1,-1):
                        for w in (0,.01,.1,1.,10.,50.):
                            C,S=layer(name,d,w,m)
                            if name=='bump' and w==0:
                                # Equal endpoints give an exact identity at zero.
                                assert np.max(abs(S-X))<1e-10
                                S=X
                            R,T=abs(S[:,0])**2
                            assert abs(R+T-1)<1e-8
                            assert R<=np.tanh(abs(m*d)*(.5 if name=='ramp' else 1))**2*(1+1e-7)
                            vals,res=cycle(S)
                            out.writerow([name,scale,x,d,m,w,R,T,R/T,T/R if R else 'inf',
                                          *vals,res,cycle(S,True)[0][3]])
                            if x==1 and m==2 and w in (0,1,50):
                                print(name,scale,"w",w,"R",R)
    # Independent tolerance check on both scales, including very weak scattering.
    for name in ('ramp','bump'):
        for d in (rj/ell,1.):
            for w in (.1,1.,50.):
                r=layer(name,d,w)[1][0,0]
                tighter=layer(name,d,w,tol=2e-13)[1][0,0]
                assert abs(r-tighter)<1e-7*abs(tighter)
    print("Selected reflection amplitudes agree at tighter tolerance")
    # Leading endpoint WKB term for a smoothstep with nonzero end curvature.
    d=.2
    path=quad(lambda u:np.exp(-d*profile('ramp',u)[0]),0,1)[0]
    for w in (50,100,200):
        r=layer('ramp',d,w)[1][0,0]
        leading=-6*d*(np.exp(2*d+2j*w*path)+1)/(4*w*w)
        print("WKB w",w,"absolute amplitude error",abs(r-leading))
        assert abs(r-leading)<12/w**3

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
    tables()
