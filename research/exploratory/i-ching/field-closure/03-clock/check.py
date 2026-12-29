"""Clock contrast at GFD incidences. Run python -B check.py [--upstream PATH]."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import argparse
from pathlib import Path
from math import pi, sqrt, asin
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
import cell as c

E,eq,D=c.eye,c.equal,c.D
I,J,K,L=np.array(c.words).T
W=-c.T
V=np.column_stack([c.R@(c.chi*(K==t)) for t in D])
Z=c.M@c.R
F=np.array([[6,1,1,1],[1,4,2,2],[1,2,4,2],[1,2,2,4]])
A=np.array([[21,2,2,2],[6,11,5,5],[6,5,11,5],[6,5,5,11]])
maps={'raw':np.eye(4),'flat':F/9,'angular':A/27}
P=V@V.T/8
# Incoming word -> B-side lateral tile. The opposite tile across this
# interface would be k on the same face, not i on the other face.
read=np.array([[int((i,l)==(a,d)) for i,j,k,l in c.words] for a,d in c.pairs])
def test_exact():
    eq(Z@c.chi,0*c.v)
    eq(read@c.chi,0*c.v)
    eq(read@read.T,2*E(12))
    eq(A@np.ones(4,int),27*np.ones(4,int))
    eq(np.diag([3,1,1,1])@A,A.T@np.diag([3,1,1,1]))
    eq(A-3*F,np.tile([3,-1,-1,-1],(4,1)))
    for i,j,k,l in c.words:
        ind=[l]+[a for a in D if a!=l]
        assert A[ind.index(i),ind.index(k)]==5
        eq(2*W[i]+W[j],-2*W[l]-2*W[k]-W[j])
    # Pair-common gains, arbitrary row gains, all omitted-face gains.
    B=Z@np.diag(c.chi)
    eq(B@c.R.T, np.zeros((12,12),int))
    eq(B@E(4)[L],V)
    eq(B@E(4)[K],-V)
    eq(B@E(4)[I],0*V)
    # A projection identity for completely arbitrary incoming tile gains.
    eq(V@V.T@B@read.T,V@(3*c.cols+c.rows))
    pos=(4*W[I]+2*W[J]+W[K])
    eq(B@pos,-V@W)
    # Independent four-visit sequences and the TIME-completion gate.
    for t in D:
        eq(B@(L==t),V[:,t])
        eq(B@np.where(L==t,3,4),-V[:,t])
        assert np.sum((L==t)|(K==t))==12
        eq(V[:,t]@Z@np.diag((L==t).astype(int)),c.chi*(L==t))
        eq(V[:,t]@Z@np.diag((K==t).astype(int)), -c.chi*(K==t))
        eq(V[:,t]@Z@np.diag((J==t).astype(int)),np.zeros(24,int))
        eq(V[:,t]@Z@np.diag((I==t).astype(int)),np.zeros(24,int))
        # Last two slot masks both recover alpha with opposite signs for V4-invariant inputs.
        tr=sum(E(24)[:,[c.words.index(tuple(q^a for q in w)) for w in c.words]] for a in D)
        for digit in (K,L):
            eq((c.chi*(digit==t))@tr,c.chi)
    print("Exact: pair/face maps, vertex geometry, angular balance, all TIME marks, clock gates passed.")

def moments():
    m=6/pi*(pi/4-asin(sqrt(2/3))/sqrt(2))
    p=(1.5-m)/2
    h=2/(pi*sqrt(3))
    q=(2/pi-h)/2
    return [(0,0,0),((m+p)/2/sqrt(3),(m-p)/2/sqrt(3),-.5/sqrt(3)),
            ((h+q)/2,(h-q)/2,2/(3*pi))]

def coeffs(a,b,d):
    return [4*b,4*(d-2*a+8*b)/9,4*(6*d-5*a+21*b)/27]

def onset():
    from sympy import Matrix, diag, symbols, simplify
    L0=np.array([[-1,1,0,0,0,0],[1,-2,1,0,0,0],[0,1,-1,0,0,-1],
               [0,0,0,0,0,1],[0,0,0,0,1,1],[0,0,-1,1,1,1]])
    for t in D:
        embed=np.zeros((60,6),int)
        embed[:24,:4]=c.chi[:,None]*(np.array(c.words)==t)
        embed[24:36,4]=embed[36:48,5]=V[:,t]
        eq(c.K@embed,embed@L0)
    a,b,d,e=symbols('a b d e')
    mat=Matrix(L0)+diag(a,b,d,e,0,0)
    state=Matrix([1,1,1,1,0,0])
    derivatives=[]
    for power in range(1,5):
        state=mat*state
        derivatives.append(state[5].expand())
    assert derivatives[0]==0
    assert simplify(derivatives[1]-(e-d))==0
    assert simplify(derivatives[2].subs(e,d)-(d-b))==0
    assert simplify(derivatives[3].subs({e:d,b:d})-(d-a))==0
    print('Exact: signed-start triangular response at orders two, three and four.')

def potential(r):
    # R_M/R=1. Divide Phi by GM/R, choose reference at r=1.
    def f(x):
        return np.arcsinh(2*x)-(1+np.sqrt(1+4*x*x))/(2*x)
    return f(r)-f(1.)

def sphere_read(raw):
    print('First variation of lapse in units GM/(R c^2), transition radius R_M=R.')
    print('Source     projected scores (0,1,2,3)                           non-cycle norm')
    for j,name in enumerate(('center','axis +','axis -','Study 22')):
        g=tile_rates(0,j+3,maps['angular'],raw)
        z=Z@(g*c.chi)
        scores=V.T@z/6
        if j==0:
            assert max(abs(z))<1e-12
        if j in (1,2):
            assert max(abs(z-scores[0]*V[:,0]))<1e-12
            x=(2*W[I]+W[J])/3
            atpoint=potential(np.linalg.norm(x-sources[j],axis=1))
            assert max(abs(Z@(c.chi*atpoint)))<1e-13
            ids=[np.where(idx==0)[0][0] for idx in (I,J,K,L)]
            a,b,d,e=atpoint[ids]
            assert abs(d-e)<1e-13 and abs(d-b)>1.e-4
            if j==1: print('Point clock rates by TIME position:', *(f'{v:.9g}' for v in (a,b,d,e)))
        if j==3: assert np.linalg.norm(z-P@z)>1e-5
        print(f'{name:10}',*(f'{v:12.8f}' for v in scores),f'          {np.linalg.norm(z-P@z):.7g}')
    # j of the source distinguishes time axis vs an arbitrary offset.
    for r in (0.35,0.5,1,1.4,2.):
        g=(1+np.sqrt(1+4*r*r))/(2*r*r)
        assert abs(g*g/(1+g)-1/r**2)<1e-12
        assert abs((potential(r+1e-6)-potential(r-1e-6))/2e-6-g)<1e-8

sources=np.array([[0,0,0],W[0]/sqrt(3)/4,-W[0]/sqrt(3)/4,[.5,.25,0]])


def basis16(n):
    # Restrictions to the unit sphere through degree three. Eliminate z^2
    # using 1-x^2-y^2 so each monomial contains z to power at most one.
    x,y,z=np.moveaxis(n,-1,0)
    return np.stack([x**a*y**b*z**d for d in (0,1)
                     for a in range(4-d) for b in range(4-d-a)],axis=-1)

def recovery(mat):
    import scipy.linalg as la
    forward=la.block_diag(*([A/27]*4))@mat
    assert np.linalg.matrix_rank(forward)==16
    pts=2*W[I]+W[J]
    directions=pts/np.linalg.norm(pts,axis=1)[:,None]
    read=basis16(directions)
    end=read@np.linalg.solve(forward,la.block_diag(*([A/27]*4))@numerical_patches(40)[1])
    assert abs(read-end).max()<1e-12
    assert abs(Z@np.diag(c.chi)@end).max()<1e-12
    print(f'Recovered common clocks: rank 16, condition number {np.linalg.cond(forward):.4f}, all signed loads zero.')

def numerical_patches(order):
    # Independently integrate over original flat triangular tiles. The solid
    # angle Jacobian is the area projection factor / |x|^3.
    x,w=leggauss(order)
    x,w=(x+1)/2,w/2
    u=x[:,None,None]
    v=x[None,:,None]
    basis=np.stack([W[t]/sqrt(3) for t in D])
    data=np.zeros((4,4,4,7))
    mat=np.zeros((16,16))
    for l in D:
        corners=[i for i in D if i!=l]
        for i in D:
            if i==l:
                a,b,d=[sum(W[j] for j in corners if j!=k)/2 for k in corners]
            else:
                a=W[i]
                b,d=[(W[i]+W[j])/2 for j in corners if j!=i]
            y=a+u*(b-a)+(1-u)*v*(d-a)
            rho=np.linalg.norm(y,axis=2)
            weights=(w*(1-x))[:,None]*w[None,:]*abs(a@np.cross(b-a,d-a))/rho**3
            area=pi/2 if i==l else pi/6
            assert abs(weights.sum()-area)<1e-12
            idx=4*l+([l]+corners).index(i)
            mat[idx]=(weights[:,:,None]*basis16(y/rho[:,:,None])).sum(axis=(0,1))/area
            dot=(y@basis.T)/rho[:,:,None]
            for degree,harmonic in enumerate((np.ones_like(dot),dot,(3*dot**2-1)/2)):
                data[:,i,l,degree]=(weights[:,:,None]*harmonic).sum(axis=(0,1))/area
            for j,src in enumerate(sources):
                n=y/rho[:,:,None]
                data[:,i,l,j+3]=(weights*potential(np.linalg.norm(n-src,axis=2))).sum()/area
    return data,mat

def tile_rates(t,deg,opp,raw):
    g=np.zeros((4,4))
    for l in D:
        ix=[l]+[i for i in D if i!=l]
        g[ix,l]=opp@raw[t,ix,l,deg]
    return g[I,L]

def angular_tests():
    raw,mat=numerical_patches(48)
    raw2,mat2=numerical_patches(60)
    assert abs(raw-raw2).max()<2e-13
    assert abs(mat-mat2).max()<2e-13
    recovery(mat)
    print("Spherical harmonics: contrast per unit perturbation")
    for deg,coef in enumerate(moments()):
        a,b,d=coef
        vals=coeffs(*coef)
        print(f"degree {deg}, raw, flat, angular: ", *(f"{k:+.10f}" for k in vals))
        for t in D:
            z=W@W[t]
            theory=a*z[:,None]+b*z[None,:]
            np.fill_diagonal(theory,d*z)
            if deg==0: theory+=1
            assert abs(raw[t,:,:,deg]-theory).max()<1e-13
            for opp,val in zip(maps.values(),vals):
                g=tile_rates(t,deg,opp,raw)
                assert max(abs(Z@(c.chi*g)-val*V[:,t]))<2e-13
                # The two rates may differ on exactly six of the twelve contacts.
                assert np.sum(abs(g[::2]-g[1::2])>1e-11)==(6 if deg else 0)
                # A clock accumulating differential phase over unit duration.
                y=np.exp(-.1j*g)
                out=Z@(y*c.chi)
                assert abs(out@V[:,t]/6).round(12)==round(2*abs(np.sin(.05*val)),12)
    return raw

def clock_evolution(g,eta,init,times,rtol):
    # A test extension only. The common clock has been removed. A differential
    # frequency offset g on the aperture represents the retained clock phase.
    H=c.K.astype(complex)
    H[:24,:24]+=np.diag(g)
    def nonlinear(y):
        z=y[:24].reshape(-1,2)
        m,d=(z[:,0]+z[:,1])/2,(z[:,0]-z[:,1])/2
        r=np.sqrt(abs(m)**2+eta*abs(d)**2)
        assert max(r)<1
        return r,np.column_stack((m+eta*d,m-eta*d))
    def rhs(t,y):
        f=H@y
        r,b=nonlinear(y)
        f[:24]+=(r[:,None]*b/(1-r[:,None])).ravel()
        return -1j*f
    def energy(y):
        r,_=nonlinear(y)
        return np.vdot(y,H@y).real+4*np.sum(-r-np.log1p(-r)-r*r/2)
    sol=solve_ivp(rhs,(0,times[-1]),init.astype(complex),method='DOP853',rtol=rtol,
                  atol=rtol/100,t_eval=times)
    assert sol.success
    for y in sol.y.T:
        assert abs(energy(y)-energy(init))<500*rtol
        assert abs(np.linalg.norm(y)-np.linalg.norm(init))<100*rtol
    return sol.y

def dynamic(raw):
    for t in D:
        vt=V[:,t]
        g=tile_rates(t,1,maps['angular'],raw)
        delta=coeffs(*moments()[1])[2]
        # Exact second derivative for a signed start in the linear extension.
        h=c.K.astype(float)
        h[:24,:24]+=np.diag(g)
        assert abs((h@h@c.signed)[36:48]-delta*vt).max()<2e-13
        # The nonlinear correction on a signed preparation has no initial mean.
        x=.1*c.signed
        sol=clock_evolution(.1*g,1,x,[.0001,.0002,.5],2e-13)
        z=vt@sol[36:48]/6
        assert abs(2*z[0]/.0001**2+.01*delta)<1e-6
        assert np.max(abs(P@sol[36:48]-vt[:,None]*z))<1e-12
        if t==0:
            print(f"Signed start 0.1 chi, dipole 0.1, at 0.5: |c_t|={abs(z[-1]):.10g}")
    print('No sign injected. Study 22 real initial load, rate perturbation 0.1, time 1.')
    print('degree   map     eta      |c_t|          |alpha|      aligned norm fraction')
    for deg in (0,1,2):
        for name,op in maps.items():
            if deg==0 and name!='angular': continue
            for eta in (0.,1.):
                for t in D:
                    g=.1*(tile_rates(t,deg,op,raw)-(deg==0))
                    if deg==0: assert max(abs(g))<1e-13
                    y=clock_evolution(g,eta,c.initial(0),[1.],2e-13)[:,-1]
                    v=V[:,t]
                    ct=v@y[36:48]/6
                    alpha=c.chi@y[:24]/24
                    if t==0:
                        y2=clock_evolution(g,eta,c.initial(0),[1.],1e-11)[:,-1]
                        assert abs(y-y2).max()<2e-10
                        full=np.linalg.norm(P@y[36:48])
                        share=f"{sqrt(6)*abs(ct)/full:.6g}" if full>1e-13 else 'undefined'
                        print(f"{deg} {name:>10}     {eta:.0f}   {abs(ct):14.8g} {abs(alpha):14.8g}   {share:>10}")
                        ref=ct
                    assert abs(ct-ref)<1e-12
                    if deg==0: assert abs(ct)<1e-13
                    # No linear generation of v_t under this reflection-even clock.
                    h=c.K.astype(float)
                    h[:24,:24]+=np.diag(g)
                    yl=expm(-1j*h)@c.initial(0)
                    assert abs(v@yl[36:48])<1.e-12
    print('All checks passed.')


def switched(raw):
    # At the switch y is the identical, translation-invariant state. No kick.
    print("Switch at 0.32, rates per unit clock strength. No injected sign.")
    print("eta   choice          |alpha|     |curvature jump|    finite-time check")
    for eta in (0.,1.):
        init=clock_evolution(np.zeros(24),eta,c.initial(0),[.32],1.e-13)[:,-1]
        alpha=c.chi@init[:24]/24
        t0=0
        point=(2*W[I]+W[J])/3
        options={'axis dipole':tile_rates(t0,1,A/27,raw),'axis tide':tile_rates(t0,2,A/27,raw),
                 'axis sphere':tile_rates(t0,4,A/27,raw),
                 'same vertex':potential(np.linalg.norm(point-sources[1],axis=1))}
        times=np.array([.002,.004,.008])
        control=clock_evolution(np.zeros(24),eta,init,times,1.e-13)
        for key,g in options.items():
            coeff=c.v@Z@(g*c.chi)/6
            jump=-c.v@Z@(g*init[:24])/6
            assert abs(jump+coeff*alpha)<1.e-13
            assert abs((c.K@init)[36:48]@c.v)<1.e-12
            y=clock_evolution(g,eta,init,times,1.e-13)
            approx=2*c.v@(y-control)[36:48]/(6*times**2)
            extrap=approx@np.array([8,-6,1])/3
            assert abs(jump-extrap)<2.e-8
            print(f'{eta:2.0f}    {key:12} {abs(alpha):.8g}  {abs(jump):16.8g}  {abs(extrap):16.8g}')

def source_evolution(raw):
    print('Axial sphere rates, no sign start, eta=1, time 1.')
    print('rate scale     |c_t| patch       |c_t| vertex')
    point=(2*W[I]+W[J])/3
    for amp in (.01,.001,.0001):
        z=[]
        for g in (tile_rates(0,4,A/27,raw),potential(np.linalg.norm(point-sources[1],axis=1))):
            y=clock_evolution(amp*g,1,c.initial(0),[1.],2e-13)
            z.append(abs(c.v@y[36:48,-1]/6))
        print(f'{amp:8g}    {z[0]:14.8g}  {z[1]:14.8g}')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--upstream',type=Path)
    args=parser.parse_args()
    if args.upstream: c.upstream(args.upstream)
    test_exact()
    onset()
    raw=angular_tests()
    sphere_read(raw)
    switched(raw)
    source_evolution(raw)
    dynamic(raw)
