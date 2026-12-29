"""TIME-face selection. Run from any working directory with Python, NumPy and SciPy."""
from itertools import permutations
from pathlib import Path
import argparse
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
import cell as c

W = np.array(c.words)
D, E, eq = c.D, c.eye, c.equal
Z = c.M@c.R
V = np.column_stack([c.R@(c.chi*(W[:,2]==t)) for t in D])
P8 = V@V.T
F = np.array([[6,1,1,1],[1,4,2,2],[1,2,4,2],[1,2,2,4]])
G = np.array([[21,2,2,2],[6,11,5,5],[6,5,11,5],[6,5,5,11]])
L = np.array([[-1,1,0,0,0,0],[1,-2,1,0,0,0],[0,1,-1,0,0,-1],
              [0,0,0,0,0,1],[0,0,0,0,1,1],[0,0,-1,1,1,1]])


def perm(xs,p):
    return E(len(xs))[:,[xs.index(tuple(p[i] for i in x)) for x in xs]]


def frame(t):
    lift=np.zeros((60,6),int)
    lift[:24,:4]=c.chi[:,None]*(W==t)
    lift[24:36,4]=lift[36:48,5]=V[:,t]
    return lift


def exact():
    eq(c.v,V[:,0])
    eq(V.T@V,8*E(4)-2)
    eq(P8@P8,8*P8)
    eq(c.rows@V,0*V[:4])
    eq(c.cols@V,0*V[:4])
    eq(c.transpose@V,-V)
    own=np.array([[int(i==w[0] and j==w[3]) for w in W] for i,j in c.pairs])
    eq(own@c.chi,np.zeros(12,int))
    trans=sum(perm(c.words,tuple(i^a for i in D)) for a in D)
    scores=[]
    for p,s in zip(c.words,c.chi):
        U=perm(c.pairs,p)
        eq(U@V,s*V[:,list(p)])
        eq(U@Z,Z@perm(c.words,p))
    for t in D:
        v=V[:,t]
        X=np.outer(v,v)
        rots=[perm(c.pairs,p) for p,s in zip(c.words,c.chi) if p[t]==t and s==1]
        refl=[perm(c.pairs,p) for p,s in zip(c.words,c.chi) if p[t]==t and s==-1]
        eq(sum(rots)@P8,4*X)
        eq(sum(refl)@P8,-4*X)
        J=np.vstack([np.zeros(12,int),E(12)[np.array(c.pairs)[:,1]==t]])
        eq(J@v,np.zeros(4,int))
        eq(V.T@J.T@J@V*16,6*V.T@V-V.T@X@V)
        eq(F@J@V,2*J@V)
        eq(G@J@V,6*J@V)
        face=np.diag((W[:,3]==t).astype(int))
        eq(c.R@face@c.chi,-v)
        eq(Z@face@c.chi,v)
        eq(own@face@c.chi,0*v)
        row=v@Z@face
        scores.append(row)
        eq(row@trans,c.chi)
        Y=frame(t)
        eq(Y.T@Y,6*E(6))
        eq(c.K@Y,Y@L)
        eq(Y@np.r_[np.ones(4,int),0,0],c.signed)
        # A phase change in face t leaves all other signed records untouched.
        eq(face@Y[:24],Y[:24]@np.diag([0,0,0,1,0,0]))
        # Exact block reduction with real, reciprocal, face-dependent gain and detuning.
        modified=c.K.copy()
        modified[24:,:24]=c.link@(2*E(24)+3*face)
        modified[:24,24:]=modified[24:,:24].T
        modified[:24,:24]+=7*face
        small=L.copy()
        small[3,3]=7
        small[2,5]=small[5,2]=-2
        small[3,5]=small[5,3]=5
        eq(modified@Y,Y@small)
        for time in (.02,.32,1.4):
            x=np.array([1,1,1,-1,0,0],float)
            assert np.max(abs(expm(-1j*c.K*time)@(Y@x)-Y@(expm(-1j*L*time)@x))) < 2e-13
    eq(sum(scores),c.chi)
    print("Exact covariance (24 permutations), proper-turn and reflection projections,")
    print("four face visibility kernels, flat/angular ports, signed read, reduced dynamics passed.")
    print("Six-variable and 60-variable propagators agree for all four marks.")



def common_read():
    # Work on all 64 entries, including repeated digits, and compute cofactors independently.
    from itertools import product
    from math import prod
    from fractions import Fraction
    grid=tuple(product(D,repeat=3))
    embed=E(64)[:,[grid.index(w[:3]) for w in c.words]]
    alt=c.chi[:,None]*E(4)[W[:,3]]
    one=np.ones(4,int)
    port=np.array([3,1,1,1])
    S=1-2*E(4)
    flip=np.diag([-1,1,1,1])
    H=-flip@S@flip
    def det(m):
        return sum((-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])*
                   prod(m[i,j] for i,j in enumerate(p)) for p in permutations(range(len(m))))
    def cofactor(m):
        return np.array([[(-1)**(i+j)*det(np.delete(np.delete(m,i,0),j,1)) for j in D] for i in D])
    print("Shared three-slot map, projected on v_0")
    for name,m,den,expected in [
        ('Identity',E(4),1,0),('Junction',S,2,0),('Walsh',H,2,-2),
        ('Flat',F,9,0),('Angular',G,27,Fraction(-64,2187)),
        ('Angular transpose',G.T,27,0),('Phase',flip,1,2),
        ('Singular control',np.arange(16).reshape(4,4),1,0)]:
        for t in D:
            order=[t]+[a for a in D if a!=t]
            U=E(4)[:,order]
            A=U@m@U.T
            lifted=np.kron(np.kron(A,A),A)
            cof=cofactor(A)
            eq(lifted@embed@alt,embed@alt@cof)
            eq(Z@embed.T@lifted@embed@alt,V@cof)
            out=Z@embed.T@lifted@embed@c.chi
            eq(out*expected.denominator,V[:,t]*(expected.numerator*den**3))
            if name=='Angular':
                simple=np.kron(E(16),A)
                sumall=np.array([[int(w[:2]==p) for w in grid] for p in c.pairs])
                eq(c.M@sumall@simple@embed@c.chi,-16*V[:,t])
                eq(Z@embed.T@simple@embed@c.chi,-14*V[:,t])
                a=U@port
                eq(a@A,den*a)
                eq(den*cof@a,det(A)*a)
                eq(Z@np.diag(a[W[:,2]])@alt@cof@a,0*V[:,t])
        print(f'{name:20} {str(expected):>10}')
    # Generic nonsymmetric and rank-three controls.
    for A in (np.array([[1,2,2,3],[3,-1,0,0],[5,2,0,2],[0,1,-3,4]]),np.diag([0,1,2,3])):
        eq(np.kron(np.kron(A,A),A)@embed@alt,embed@alt@cofactor(A))


def reciprocal_control():
    """Conditional reciprocal link experiment. No sign or triangle in the initial state."""
    from itertools import product
    grid=tuple(product(D,repeat=3))
    embed=E(64)[:,[grid.index(w[:3]) for w in c.words]]
    def evolve(k,nonlinear,rtol):
        radii=[]
        def rhs(_,y):
            f=k@y
            z=y[:24].reshape(-1,2)
            r=np.sqrt(np.mean(abs(z)**2,axis=1))
            radii.append(max(r))
            assert max(r)<1.
            if nonlinear:
                f[:24]+=((r/(1-r))[:,None]*z).ravel()
            return -1j*f
        sol=solve_ivp(rhs,(0,2.),c.initial(0),method='DOP853',rtol=rtol,atol=rtol/100)
        assert sol.success
        y=sol.y[:,-1]
        def energy(x):
            h=(x.conj()@(k@x)).real
            if nonlinear:
                r=np.sqrt(np.mean(abs(x[:24].reshape(-1,2))**2,axis=1))
                h+=4*np.sum(-r-np.log1p(-r)-r*r/2)
            return h
        assert abs(energy(y)-energy(c.initial(0))) < 300*rtol
        assert abs(np.linalg.norm(y)-np.linalg.norm(c.initial(0))) < 300*rtol
        return y,max(radii)
    print('Autonomous reciprocal port controls, standard drive at time 2, full sensitivity')
    print('operator nonlinear |c_t|         |c_max|       selected norm fraction    max radius')
    for name,A in [('Identity',E(4)),('Flat',F/9),('Angular',G/27)]:
        for nonlinear in (False,True):
            for t in D:
                U=E(4)[:,[t]+[a for a in D if a!=t]]
                m=U@A@U.T
                k=c.K.astype(complex)
                k[36:48,:24]=Z@embed.T@np.kron(np.kron(m,m),m)@embed
                k[:24,36:48]=k[36:48,:24].T
                eq(k,k.T)
                y,r=evolve(k,nonlinear,2.e-13)
                y2,_=evolve(k,nonlinear,1.e-11)
                scores=V.T@y[36:48]/6
                assert max(abs(scores-V.T@y2[36:48]/6))<1.e-11
                if not nonlinear or name=='Identity':
                    assert abs(scores[t]) < 1.e-13
                else:
                    assert 1.e-6 < abs(scores[t]) < 5.e-6
                norm=np.linalg.norm(P8@y[36:48]/8)
                fraction=abs(scores[t])*np.sqrt(6)/norm if norm>1.e-12 else float('nan')
                if t==0:
                    frac_text=f'{fraction:.9f}' if norm>1.e-12 else 'undefined'
                    print(f'{name:10} {int(nonlinear):3} {abs(scores[t]):14.8g}  {max(abs(scores)):14.8g}  {frac_text:>16}      {r:.4f}')
                    base=abs(scores[t])
                assert abs(abs(scores[t])-base)<1.e-13



def cross_check():
    """Use exact Pascal counts in the coherent lift and test the full cell at several depths."""
    import importlib.util
    spec=importlib.util.spec_from_file_location('pascal',Path(__file__).resolve().parents[1]/'inventory/verify.py')
    pascal=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pascal)
    rng=np.random.default_rng(12)
    y=.065*(rng.normal(size=60)+1j*rng.normal(size=60))
    for n in (3,5,7,9):
        _,w=pascal.weights(n)
        a=np.sqrt([i/sum(w) for i in w])
        # Suffixes within each branch are ordered by relabeling 0123 to that word.
        def lift(x):
            return np.r_[np.outer(x[:24],a).ravel(),x[24:]]
        def read(x):
            return np.r_[x[:-36].reshape(24,-1)@a,x[-36:]]
        big=lift(y)
        assert np.max(abs(read(big)-y))<1.e-14
        assert abs(np.vdot(big,lift(c.K@read(big)))-np.vdot(y,c.K@y))<1.e-13
        for t in D:
            mask=np.repeat(W[:,3]==t,len(a))
            sign=lift(c.signed)
            sign[:-36]*=mask
            assert max(abs(Z@read(sign)[:24]-V[:,t]))<1.e-13
            assert max(abs(Z@read(lift(c.signed))[:24]))<1.e-13
            after=big.copy()
            after[:-36]*=1-2*mask
            target=y.copy()
            target[:24]*=1-2*(W[:,3]==t)
            assert max(abs(read(after)-target))<1.e-13
    print('Coherent Pascal lift, quadratic energy and TIME masks passed at depths 3, 5, 7, 9.')


def simulate(eta,stop=.32,rtol=1.e-12):
    k=c.K.astype(complex)
    radii=[]
    def rhs(_,y):
        f=k@y
        z=y[:24].reshape(-1,2)
        a,d=(z[:,0]+z[:,1])/2,(z[:,0]-z[:,1])/2
        r=np.sqrt(abs(a)**2+eta*abs(d)**2)
        radii.append(max(r))
        assert max(r)<1.
        f[:24]+=((r/(1-r))[:,None]*np.column_stack((a+eta*d,a-eta*d))).ravel()
        return -1j*f
    y0=c.initial(0)
    sol=solve_ivp(rhs,(0,stop),y0,method='DOP853',rtol=rtol,atol=rtol*.01)
    assert sol.success
    y=sol.y[:,-1]
    assert abs(np.linalg.norm(y)-np.linalg.norm(y0))<1e-10
    alpha=c.chi@y[:24]/24
    assert np.max(abs(V.T@y[36:48]))<1e-12
    for t in D:
        v=V[:,t]
        for phase in (1,1j,-1):
            y2=y.copy()
            y2[:24][W[:,3]==t]*=phase
            delta=(rhs(0,y2)-rhs(0,y))[36:48]
            assert abs(v@delta/6+1j*(phase-1)*alpha)<1e-13
            avg=sum(perm(c.pairs,p)@delta for p,s in zip(c.words,c.chi) if p[t]==t and s==1)/3
            assert np.max(abs(P8@avg/8+1j*(phase-1)*alpha*v))<1e-13
        # Check a uniform phase intervention, projected on the same axis.
        y2=y.copy()
        y2[:24]*=-1
        assert abs(v@(rhs(0,y2)-rhs(0,y))[36:48])<1e-13
    return alpha, max(abs(V.T@y[36:48]/6)),max(radii)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--upstream',type=Path)
    args=parser.parse_args()
    if args.upstream:
        c.upstream(args.upstream)
    c.exact_checks()
    exact()
    common_read()
    reciprocal_control()
    cross_check()
    print("Study 22 drive. Time 0.32. Phase flip applied after the preparation.")
    print("eta    |alpha|      max pre |c|     |slope jump|      max sampled radius")
    for eta in (0,.25,.5,1):
        alpha,err,r=simulate(eta)
        assert abs(simulate(eta,rtol=1.e-10)[0]-alpha)<1e-11
        if eta==0: assert abs(alpha)<1e-13
        print(f'{eta:4.2f}   {abs(alpha):.9g}   {err:.3g}           {2*abs(alpha):.9g}      {r:.4f}')
    print('Phase changes 0, pi/2 and pi verified against full derivative for each face.')
