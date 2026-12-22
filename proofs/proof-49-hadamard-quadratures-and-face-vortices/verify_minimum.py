"""Exact certificates for two distinct models of the stellated octahedron.
Python 3 and SymPy. Run python verify_minimum.py. No repository imports.
"""
from itertools import permutations,product,combinations
from math import prod
import sympy as S

L=S.symbols('L', real=True)
signs=list(product((-1,1),repeat=3))
axis=[tuple(int(i==j)*s for j in range(3)) for i in range(3) for s in (-1,1)]
O=(0,0,0)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def side(s,i):return tuple(x*(1 if j==i else -1) for j,x in enumerate(s))
def ex(s,i):return tuple(s[j]*int(j==i) for j in range(3))
def tip(s,i):return frozenset([s]+[ex(s,j) for j in range(3) if j!=i])
def base(s):return frozenset(ex(s,j) for j in range(3))
def mean(tile):return tuple(S.Rational(sum(v),len(tile)) for v in zip(*tile))
def cross(a,b):return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))

# Sanity check for symmetric triangular face counts. Each face has B=3+3m
# boundary vertices, I interior vertices, F=2I+B-2. Under C3 the only
# possible fixed vertex is the centroid, so I mod 3 belongs to {0,1}.
poss=[(1+3*m+2*n,m,n) for m in range(2) for n in range(2)
      if 1+3*m+2*n<=4]
assert sorted(poss)==[(1,0,0),(3,0,1),(4,1,0)]
# Each segment T_s,i shares its base edge with the opposite chamber.
for s in signs:
    for i in range(3):
        t=side(s,i)
        assert set(tip(s,i))=={s,*[tuple(S.Rational(a+b,2) for a,b in zip(s,side(s,j))) for j in range(3) if j!=i]}
        assert all(dot(t,v)==-1 for v in tip(s,i))
        assert len(tip(s,i)&base(s))==2

def check(n):
    face=n==33
    ct=signs if face else axis
    tiles=[frozenset([O])]+[base(s) if face else frozenset([s]) for s in ct]
    index={s:i+1 for i,s in enumerate(ct)}
    tipidx={}
    for s in signs:
        for i in range(3):
            tipidx[s,i]=len(tiles)
            tiles.append(tip(s,i))
    assert len(set(tiles))==len(tiles)==n
    H=S.zeros(n)
    for i,j in combinations(range(n),2):
        if i==0: link=j<=len(ct)
        elif not face and j<=6:link=dot(ct[i-1],ct[j-1])==0
        elif not face and i<=6:link=ct[i-1] in tiles[j]
        else:link=len(tiles[i]&tiles[j])==2
        if link:H[i,j]=H[j,i]=-1
    edges=[(i,j) for i,j in combinations(range(n),2) if H[i,j]]
    assert len(edges)==(104 if face else 102)
    reached={0}
    for _ in range(n):
        reached|={j for i in reached for j in range(n) if H[i,j]}
    assert len(reached)==n
    # All signed permutations preserve the embedded graph, including reflections.
    actions=set()
    for perm in permutations(range(3)):
        for sign in signs:
            def act(v):return tuple(sign[i]*v[perm[i]] for i in range(3))
            ix=tuple(tiles.index(frozenset(map(act,tile))) for tile in tiles)
            assert H.extract(ix,ix)==H
            actions.add(ix)
    assert len(actions)==48
    # An inversion-even field on the six-site core gives zero moment
    # independently of the relative complex phases of its three pairs.
    if not face:
        re=S.symbols("x0:3",real=True)
        im=S.symbols("y0:3",real=True)
        even={index[u]:re[i//2]+S.I*im[i//2] for i,u in enumerate(axis)}
        for k in range(3):
            total=0
            for i,j in edges:
                if 0<i<j<=6:
                    total+=S.im(S.conjugate(even[i])*even[j])*cross(ct[i-1],ct[j-1])[k]
            assert S.expand(total)==0
    print(f'\n{n} sites, {len(edges)} bonds, 48 geometric symmetries')
    if face:
        M=S.Matrix([[-2,0,-1],[-1,1,-1],[-2,-2,1]])
        F=L**3-7*L+2
        v=S.Matrix([L-1,L+1,-(L+2)*(L-1)])
    else:
        M=S.Matrix([[1,-2,0],[-1,-2,-1],[0,-8,0]])
        F=L**3+L**2-12*L+8
        v=S.Matrix([-2*L,L*(L-1),-8*(L-1)])
    assert M.charpoly(L).as_expr().subs(M.charpoly(L).gen,L).expand()==F
    assert S.Poly(F,L).count_roots(2,3)==1 and F.subs(L,2)<0<F.subs(L,3)
    assert S.Poly(F,L).is_irreducible
    def vanishes(z):return S.rem(S.expand(z),F,L)==0
    assert all(vanishes(x) for x in (M-L*S.eye(3))*v)
    print('Reduced polynomial',F,' unique root in (2,3)')
    P=H.charpoly()
    factors=S.factor_list(P.as_expr().subs(P.gen,L))[1]
    print('Full spectrum factors',factors)
    assert (F,3) in factors
    # The intertwiners below span the complete copy bundle, three spatial axes.
    B=S.zeros(n,9)
    for s,j in index.items():
        for m in range(3):B[j,3*m+2]=s[m]*(prod(s) if face else 1)
    for (s,i),j in tipidx.items():
        for m in range(3):
            if face:B[j,3*m]=prod(s)*s[m];B[j,3*m+1]=prod(s)*side(s,i)[m]
            else:B[j,3*m+int(i!=m)]=s[m]
    assert B.rank()==9
    assert H*B==B*S.diag(M,M,M)
    state=B*S.Matrix.vstack(v,S.I*v,S.zeros(3,1))
    assert all(vanishes(z) for z in (H-L*S.eye(n))*state)
    for j,tile in enumerate(tiles):
        op=tiles.index(frozenset(tuple(-x for x in v) for v in tile))
        assert S.expand(state[op]-(1 if face else -1)*state[j])==0
    def current(i,j):
        return S.expand(2*H[i,j]*S.im(S.conjugate(state[j])*state[i]))
    assert all(vanishes(sum(current(i,j) for j in range(n))) for i in range(n))
    # Strict signs: on 2<L<3, a>|b|, b<0 in the tile case;
    # for vertex core a < -b < 0. Here we retain denominator-free amplitudes.
    a,b,c=(v[0]+v[1],v[0]-v[1],v[2]) if face else tuple(v)
    xy=S.factor(2*(a*a-b*b));yz=S.factor(2*b*(b-a))
    for expr in [xy,yz,2*c*c]:
        poly=S.Poly(expr,L)
        for end in [2,3]:
            while poly.eval(end)==0:poly=poly.exquo(S.Poly(L-end,L))
        assert poly.count_roots(2,3)==0 and expr.subs(L,S.Rational(5,2))>0
    for s in signs:
        ids=[tipidx[s,i] for i in range(3)]
        p,q,r=[mean(tiles[k]) for k in ids]
        assert S.sign(dot(s,cross(sub(q,p),sub(r,p))))==prod(s)
        for i,expect in enumerate([xy,yz,yz]):
            j,k=ids[i],ids[(i+1)%3]
            assert H[j,k]==-1
            assert S.expand(prod(s)*current(j,k)-s[2]*expect)==0
    print('All 8 outward triangles: J = sz times', [xy,yz,yz])
    rings=[[(1,1,z),(-1,1,z),(-1,-1,z),(1,-1,z)] for z in [-1,1]] if face else [[(1,0,0),(0,1,0),(-1,0,0),(0,-1,0)]]
    for ring in rings:
        for s,t in zip(ring,ring[1:]+ring[:1]):
            assert S.expand(current(index[s],index[t])-(-4 if face else 2)*c*c)==0
    cc=[(i,j) for i,j in edges if 0<i<j<=len(ct)]
    assert len(cc)==12
    assert sum(current(i,j)!=0 for i,j in cc)==4*len(rings)
    assert S.factor(sum(current(i,j)*cross(ct[i-1],ct[j-1])[2] for i,j in cc)-(-64 if face else 8)*c*c)==0
    print('Core directed squares',len(rings),'current per edge',S.factor((-4 if face else 2)*c*c))
    print('All eigenvector equations and site balances verified modulo the cubic.')
    # Projected angular moment is an additional diagnostic, not the definition of a loop.
    angular=sum(current(i,j)*cross(mean(tiles[i]),mean(tiles[j]))[2] for i,j in edges)
    print('Whole-graph axial moment polynomial remainder', S.rem(angular,F,L))
    assert not vanishes(angular)

    if face:
        # The Walsh difference vectors exhaust both dark eigenspaces.
        dark={0:[],2:[]}
        for D in signs: # +1 marks membership
            pairs=[(i,j) for i,j in combinations(range(3),2) if D[i]==D[j]]
            for i,j in pairs[:2]:
                d=S.zeros(n,1)
                for s in signs:
                    chi=prod(s[k] for k in range(3) if D[k]==1)
                    d[tipidx[s,i]]=chi
                    d[tipidx[s,j]]=-chi
                energy=1+D[i]
                assert H*d==energy*d
                dark[energy].append(d)
        for energy,vs in dark.items():
            assert len(vs)==S.Matrix.hstack(*vs).rank()==5
            assert (L-energy,5) in factors
        omega=(-1+S.I*S.sqrt(3))/2
        d=S.zeros(n,1)
        for (s,i),j in tipidx.items():d[j]=S.expand(omega**i)
        assert H*d==S.zeros(n,1)
        for s in signs:
            for i in range(3):
                j,k=tipidx[s,i],tipidx[s,(i+1)%3]
                assert 2*S.im(S.conjugate(d[j])*d[k])==S.sqrt(3)
        delta=3*S.sqrt(2)/16
        assert S.sqrt(3)/2-2*delta-delta**2>0
        print('Walsh difference bases span the 0 and 2 eigenspaces, both core-dark.')
        print('Chamber-locked two-frequency state: strict sign bound verified.')

if __name__=='__main__':
    for size in [31,33]: check(size)
    print('\nPASS')
