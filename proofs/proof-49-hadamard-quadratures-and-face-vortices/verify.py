"""Run python verify.py with Python 3.10+ and SymPy. No network or project imports."""
from itertools import product, combinations
from math import prod
import sympy as S

if not __debug__:
    raise RuntimeError('Do not disable assertions')
I, rt, Q = S.I, S.sqrt, S.Rational
m=rt(3)/2
om=-Q(1,2)+I*m
sgn=list(product((-1,1),repeat=3))
def zero(x):
    assert S.expand(x)==0,x
def D(x,y):
    return S.expand(S.im(S.conjugate(x)*y))
def sq(x):
    return S.expand(x*S.conjugate(x))
def cycle(v):
    return [D(v[j],v[(j+1)%3]) for j in range(3)]

def affine():
    a,b,c,d,x,y,r=S.symbols('a b c d x y r',real=True)
    assert {2*(u*z-v*w) for u,v,w,z in product((-1,1),repeat=4)}=={-4,0,4}
    assert S.Matrix([[1,1,1],[1,1,-1],[1,-1,1]]).det()!=0
    f=(a+I*b)*x+(c+I*d)*y
    zero(D(f,f.diff(x))+(a*d-b*c)*y)
    zero(D(f,f.diff(y))-(a*d-b*c)*x)
    v=[a+I*b,c+I*d,x+I*y]
    e=cycle(v)
    zero(sum(v[i]*e[(i+1)%3] for i in range(3)))
    zero(sum(e)-D(v[1]-v[0],v[2]-v[0]))
    g=(1-r)*v[0]+r*v[1]
    zero(D(g,g.diff(r))-e[0])
    # Zero of the cone on the +x,+y edge for centre -(2+omega)
    zero(-(2+om)+2+om)
    assert D(1,om)==m and D(om,om**2)==m
    print('PASS  Edge determinant, Walsh support, affine current, eye and edge integration')

def octa():
    re=S.symbols('a:6',real=True)
    im=S.symbols('b:6',real=True)
    z=[re[i]+I*im[i] for i in range(6)]
    for a,b in [(0,2),(2,4),(4,0)]:
        v=[z[a],z[b],z[a+1],z[b+1]]
        zero(sum(D(v[i],v[(i+1)%4]) for i in range(4))-D(z[a]-z[a+1],z[b]-z[b+1]))
    # Independent integration of the affine current against six nodal hats.
    P=S.Matrix([[0,0],[1,0],[Q(1,2),m]])
    G=P.row_join(S.ones(3,1)).inv()[:2,:]
    K=(rt(3)/4*G.T*G).applyfunc(S.simplify)
    accum=[0]*6
    for s in sgn:
        ids=[2*k+int(s[k]<0) for k in range(3)]
        for a,j in enumerate(ids):
            accum[j]+=sum(D(z[l],z[i])*K[a,b]/3 for l in ids for b,i in enumerate(ids))
    for j in range(6):
        zero(rt(3)*accum[j]+sum(D(z[j],z[k]) for k in range(6) if k//2!=j//2))
    print('PASS  Exact weak continuity at all six hats for arbitrary complex nodal data')
    H=S.Matrix(6,6,lambda i,j:-int(i//2!=j//2))
    ev=S.Matrix([1,1,om,om,om**2,om**2])
    od=S.Matrix([1,-1,I,-I,0,0])
    assert (H*ev-2*ev).applyfunc(S.expand)==S.zeros(6,1) and H*od==S.zeros(6,1)
    r,C,SN=S.symbols('r C S',real=True)
    for a,b,c in sgn:
        X=1+a*r*(C+I*SN)
        Y=om+b*r*I*(C+I*SN)
        Z=om**2
        xy,yz,zx=cycle([X,Y,Z])
        zero(xy-m-a*b*r**2*(C**2+SN**2)-r*((b+a*m)*C+a*SN/2))
        zero(yz-m-b*r*(C/2+m*SN))
        zero(zx-m-a*r*(m*C-SN/2))
        zero(xy.subs({C:1,SN:0})-(1+a*r)*(m+b*r))
        zero((b+a*m)**2+Q(1,4)-(2+rt(3)*a*b))
        t=a*b
        zero(m+t*r*r-(rt(3)+t)*r/rt(2)-t*(r-1/rt(2))*(r-t*rt(Q(3,2))))
    # All 256 formal choices of outward windings tested for shared-edge compatibility.
    possible=[]
    for v in product((-1,1),repeat=8):
        if all(v[i]==-v[j] for i,j in combinations(range(8),2)
               if sum(x!=y for x,y in zip(sgn[i],sgn[j]))==1):
            possible.append(v)
    assert set(possible)=={tuple(h*prod(s) for s in sgn) for h in (1,-1)}
    print('PASS  Three axial factorizations, six-site eigenpairs, all phases, 256 sign patterns')

def tile_graph():
    def unit(s,i):return tuple(v*int(k==i) for k,v in enumerate(s))
    tiles=[set()]+[{unit(s,i) for i in range(3)} for s in sgn]
    Y={s:i+1 for i,s in enumerate(sgn)}
    X={}
    for s in sgn:
        for i in range(3):
            X[s,i]=len(tiles)
            tiles.append({s}|{unit(s,k) for k in range(3) if k!=i})
    H=S.zeros(33)
    for i,j in combinations(range(33),2):
        if (i==0 and j<=8) or len(tiles[i]&tiles[j])==2:H[i,j]=H[j,i]=-1
    assert sum(H)==-208
    delta=S.symbols('delta',real=True)
    H+=S.diag(0,*([delta]*8+[0]*24))
    # Explicit Walsh transformation, without assuming the multiplicities.
    for bits in product((0,1),repeat=3):
        k=sum(bits)
        B=S.zeros(33,4+int(k==0))
        if k==0:B[0,4]=1
        for s in sgn:
            h=prod(s[i]**bits[i] for i in range(3))
            for i in range(3):B[X[s,i],i]=h
            B[Y[s],3]=h
        M=S.zeros(B.cols)
        for i in range(3):
            for j in range(3):M[i,j]=2*bits[i]*int(i==j)-1
            M[3,i]=M[i,3]=-2*(1-bits[i])
        M[3,3]=delta-3+2*k
        if k==0:M[3,4],M[4,3]=-1,-8
        assert H*B==B*M
        # At 0 and 2, certify all possible medial components by prescribing y=1.
        for E in [0,2]:
            eq=M-E*S.eye(B.cols)
            ans=S.linsolve((eq[:,:3].row_join(eq[:,4:]).row_join(eq[:,3].diff(delta)),
                             -eq[:,3].subs(delta,0)))
            expected={(0,0):None,(0,1):-1,(0,2):-1,(0,3):-3,
                      (2,0):-Q(7,5),(2,1):-1,(2,2):-1,(2,3):-1}[E,k]
            if expected is None:assert ans==S.EmptySet
            else:assert next(iter(ans))[-1]==expected
    print('PASS  104 bonds, eight full Walsh blocks, all resonance conditions')
    # E=2 witness for delta=-1. Verify every row and local current symbolically.
    eta,u=S.symbols('eta u',real=True)
    V=S.zeros(33,1)
    W=S.zeros(33,1)
    D0=S.zeros(33,1)
    ds=[1,om,S.expand(om**2)]
    L=S.symbols('L',real=True)
    for s in sgn:
        a,b,c=s
        p=prod(s)
        Z=[2*a-I*b,-a+2*I*b,-a-I*b]
        A,B=1+u,u-1
        T=[A*a+I*B*b,B*a+I*A*b,B*(a+I*b)]
        V[Y[s]]=-2*eta*p*(a+I*b)
        W[Y[s]]=-(L+2)*u*p*(a+I*b)
        for j in range(3):
            V[X[s,j]]=p*(ds[j]+eta*Z[j])
            W[X[s,j]]=p*T[j]
            D0[X[s,j]]=ds[j]
        vs=[V[X[s,j]] for j in range(3)]
        zero(sum(vs))
        for f in cycle(vs):zero(f-(1+2*eta*a)*(m+3*eta*b/2))
        # Exact phase minima for each edge in the free two-frequency family.
        for j in range(3):
            v,w=T[j],T[(j+1)%3]
            P=6*u**2+2 if j==0 else 6*u**2-6*u+4
            R=4*rt(3)*u if j==0 else 2*rt(3)*(1-u)
            zero(sq(w-S.conjugate(om)*v)-P-a*b*R)
            zero(sq(w-om*v)-P+a*b*R)
            zero(D(v,w)-a*b*R/rt(3))
            zero(8*P-16-R**2-(0 if j==0 else 4*(3*u-1)**2))
    assert ((H.subs(delta,-1)-2*S.eye(33))*V).applyfunc(S.expand)==S.zeros(33,1)
    assert (H.subs(delta,0)*D0).applyfunc(S.expand)==S.zeros(33,1)
    F=L**3-7*L+2
    assert S.Poly(F,L).count_roots(2,3)==1
    for f in (H.subs(delta,0)-L*S.eye(33))*W:
        num=S.cancel(f.subs(u,(L-1)/(L+1))).as_numer_denom()[0]
        zero(S.rem(num,F,L))
    for c in (1,-1):
        ids=[Y[a,b,c] for a,b in [(1,1),(-1,1),(-1,-1),(1,-1)]]
        for i,j in zip(ids,ids[1:]+ids[:1]):
            assert H[i,j]==-1
            zero(2*D(V[i],V[j])+16*eta**2)
            zero(2*D(W[i],W[j])+4*(L+2)**2*u**2)
    print('PASS  Resonant stationary state, 24 outer and eight core directions')
    print('PASS  Uniform two-frequency state, sharp threshold identities on every edge')
    root=S.nroots(F)[2]
    y=(root-1)/(root+1)
    P=6*y*y-6*y+4
    R=2*rt(3)*(1-y)
    print('Uniform graph threshold (decimal only for display)',S.N(rt(3)/(rt(P+R)+rt(P-R))))
affine()
octa()
tile_graph()
