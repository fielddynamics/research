"""Exact 31/33/77-site checks. Python 3.10+ and SymPy, assertions enabled."""
from itertools import product, permutations, combinations
from math import prod
from collections import defaultdict
import sympy as S

if not __debug__:
    raise RuntimeError('Enable assertions')
I,root=S.I,S.sqrt
sgn=list(product((-1,1),repeat=3))
def axis(s,j):
    return tuple(s[k] if k==j else 0 for k in range(3))
def turn(s):
    a,b,c=s
    return (-b,a,c)
def det(z,w):
    return S.expand(S.im(S.conjugate(z)*w))
def eq(a,b=0):
    assert S.cancel(S.expand(a-b))==0,(a,b)
def check_zero(x):
    for v in x:eq(v)
def layout(n):
    Y,X={},{}
    cells=[frozenset()]
    if n==31:
        for j in range(3):
            for a in (-1,1):
                v=axis((a,a,a),j)
                Y[v]=len(cells)
                cells.append(frozenset([v]))
    else:
        for s in sgn:
            Y[s]=len(cells)
            cells.append(frozenset(axis(s,j) for j in range(3)))
    for s in sgn:
        for i in range(3):
            X[s,i]=len(cells)
            cells.append(frozenset([s]+[axis(s,j) for j in range(3) if j!=i]))
    assert len(set(cells))==n
    return cells,X,Y

def hybrid():
    cells,X,Y=layout(31)
    eta,g=S.symbols('eta g',positive=True)
    delta=2-4*g*g
    H=S.zeros(31)
    for i in Y.values():H[i,i]=delta
    for i,j in combinations(range(31),2):
        value=0
        if i==0:value=-int(j<=6)
        elif j<=6:value=-int(sum(x*y for x,y in zip(next(iter(cells[i])),next(iter(cells[j]))))==0)
        elif i<=6:value=-g if cells[i]<=cells[j] else 0
        else:value=-int(len(cells[i]&cells[j])==2)
        H[i,j]=H[j,i]=value
    assert sum(H[i,j]!=0 for i,j in combinations(range(31),2))==102
    for signs in sgn:
        for perm in permutations(range(3)):
            def act(u):return tuple(signs[i]*u[perm[i]] for i in range(3))
            ix=[cells.index(frozenset(map(act,x))) for x in cells]
            assert H.extract(ix,ix)==H
    v=S.zeros(31,1)
    m=root(3)/2
    d=[1,-S.Rational(1,2)+I*m,-S.Rational(1,2)-I*m]
    for s in sgn:
        a,b,c=s
        p=a*b*c
        zs=(-2*a+I*b,a-2*I*b,a+I*b)
        t=[p*d[i]+eta*zs[i] for i in range(3)]
        eq(sum(t))
        for j in range(3):
            v[X[s,j]]=t[j]
            eq(det(t[j],t[(j+1)%3]),(1-2*eta*p*a)*(m-3*eta*p*b/2))
    for (x,y,z),j in Y.items():v[j]=-2*eta*(x+I*y)/g
    for s in [(1,0,0),(0,1,0),(-1,0,0),(0,-1,0)]:
        eq(2*det(v[Y[s]],v[Y[turn(s)]]),8*eta**2/g**2)
    check_zero(H*v-2*v)
    eq(delta.subs(g,1),-2)
    eq(delta.subs(g,1/root(2)),0)
    print('PASS  31 sites, 102 bonds, 48 symmetries, parameterized eigenstate and 28 currents')

def lift():
    cells,X,Y=layout(33)
    groups=defaultdict(list)
    for j,T in enumerate(cells):
        for edge in combinations(T,2):groups[frozenset(edge)].append(j)
    rows=list(groups.values())+[[0,j] for j in Y.values()]
    assert len(rows)==44
    B=S.zeros(44,33)
    pair={}
    for k,g in enumerate(rows):
        for i in g:B[k,i]=1
        for i,j in combinations(g,2):
            assert (i,j) not in pair
            pair[i,j]=pair[j,i]=k
    assert len(pair)==208 and sum(B)==112
    r=S.symbols('r',positive=True)
    w=2-r
    lam=1+2*r
    gamma=(1-2*r)**2
    weight=[gamma if 0 in row else r if len(row)==4 else 1 for row in rows]
    G=B.T*S.diag(*weight)*B
    v=S.zeros(33,1)
    U=w-2*I
    V=-2+I*w
    f=1-2*r
    for s in sgn:
        a,b,c=s
        v[Y[s]]=a+I*b
        x=[-a+V*b,U*a-I*b,(f-U)*a+(f*I-V)*b]
        for j in range(3):v[X[s,j]]=x[j]
        d=[det(x[j],x[(j+1)%3]) for j in range(3)]
        target=[9-w*w,(3+w)*(3-w-2*r)] if a*b==1 else [w*w-1,(w-1)*(w+1+2*r)]
        eq(d[0],target[0])
        for val in d[1:]:eq(val,target[1])
    check_zero(G*v-lam*v)
    L=B*v
    for s in sgn:
        a,b,c=s
        for j in range(3):
            k,i=X[s,j],X[s,(j+1)%3]
            h=pair[k,i]
            assert len(rows[h])==2
            eq(det(v[k],L[h]),det(v[k],v[i]))
            eq(det(L[h],v[i]),det(v[k],v[i]))
        k,i=Y[s],Y[turn(s)]
        h=pair[k,i]
        assert len(rows[h])==4
        eq(v[i],I*v[k])
        eq(det(v[k],v[i]),2)
        eq(det(v[k],L[h]),2*(w+3 if a*b==1 else w-1))
        eq(det(L[h],v[i]),2*(w-1 if a*b==1 else w+3))
    # The spoke sum of v is v_Y because v_O = 0. Verify the incidence lift
    # without square-root simplification by using real signed spoke factors.
    C=S.diag(*[1-2*r if 0 in row else root(r) if len(row)==4 else 1 for row in rows])*B
    check_zero(C.T*C-G)
    H=S.zeros(77); H[:33,33:]=-C.T;H[33:,:33]=-C
    phi=(root(lam)*v).col_join(C*v)
    check_zero(H*phi+root(lam)*phi)
    # Also test both intervals using strictly positive carrier couplings.
    for ratio in (S.Rational(1,4),S.Rational(3,4)):
        C0=S.diag(*[root(a.subs(r,ratio)) if hasattr(a,'subs') else 1 for a in weight])*B
        H0=S.zeros(77);H0[:33,33:]=-C0.T;H0[33:,:33]=-C0
        eig=root(lam.subs(r,ratio))
        v0=v.subs(r,ratio)
        state=(eig*v0).col_join(C0*v0)
        check_zero(H0*state+eig*state)
        def flux(i,j):return -2*H0[i,j]*det(state[i],state[j])
        for j in range(77):eq(sum(flux(j,k) for k in range(77) if H0[j,k]!=0))
        for s in sgn:
            p,q=Y[s],Y[turn(s)]
            for k,l in [(p,q)]+[(X[s,i],X[s,(i+1)%3]) for i in range(3)]:
                mid=33+pair[k,l]
                assert flux(k,mid)>0 and flux(mid,l)>0
    print('PASS  44 contact rows, 104 effective bonds, 112 carrier incidences, symbolic eigenstates')
    print('PASS  48 tip steps, 16 core steps, both positive-coupling controls, every site balances')
hybrid()
lift()
