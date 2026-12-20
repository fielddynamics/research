"""Exact geometry and two alternative measurements. Python 3 + SymPy."""
from sympy import Matrix, Rational as Q, eye, ones, zeros, diag
from itertools import permutations
# In face A barycentric units b_i, use t_i=6 b_i-2, sum t_i=0.
# Face B replaces t by -t. At vertex ij, t_i=2 and t_j=-2.
pairs=[(0,1),(2,1),(2,0),(1,0),(1,2),(0,2)]
A=Matrix([list(eye(3).row(i)) for i,j in pairs])
B=Matrix([list(eye(3).row(j)) for i,j in pairs])
D=A-B
assert D.T*D==6*eye(3)-2*ones(3)
assert all((D.row(i)-D.row((i+1)%6)).norm()**2==2 for i in range(6))
# Each sector has largest t_i=x, smallest t_j=-y, third y-x.
# Clip the square 0<=x,y<=2 to y<=2x and x<=2y.
def clip(poly,a,b,c):
    result=[]
    for p,q in zip(poly,poly[1:]+poly[:1]):
        u,w=[a*x+b*y-c for x,y in (p,q)]
        if u<=0: result.append(p)
        if u*w<0: result.append(p+Q(u,u-w)*(q-p))
    return result
def area(poly):
    return abs(sum(p.row_join(q).det() for p,q in zip(poly,poly[1:]+poly[:1])))/2
sector=clip(clip([Matrix(p) for p in [(0,0),(2,0),(2,2),(0,2)]],1,-2,0),-2,1,0)
# Face triangle in x,y coordinates has vertices (4,2),(-2,-4),(-2,2).
tile=area([Matrix(p) for p in [(4,2),(-2,-4),(-2,2)]])/4
assert 6*area(sector)/(4*tile)==Q(2,3)
G=Matrix(2,2,lambda i,j:area(clip(clip(sector,1-2*i,0,1-2*i),0,1-2*j,1-2*j))/tile)
assert G==Matrix([[2,1],[1,4]])/18
W=zeros(4)
for i,j in pairs:
    for u in (0,1):
        for v in (0,1):
            W[u*(i+1),v*(j+1)]+=G[u,v]
assert 9*W==Matrix([[6,1,1,1],[1,0,2,2],[1,2,0,2],[1,2,2,0]])
print("sector in tile units",G,"9 W",9*W,"rank",W.rank())
F=W+diag(0,4,4,4)/9
assert F*ones(4,1)==ones(4,1)
I=eye(6)
R=I[:,[1,2,3,4,5,0]]
J=R**3
assert B==J*A and J*D==-D
assert A.T*A==B.T*B==2*eye(3)
SA=A*A.T-I
SB=B*B.T-I
U=SB*SA
assert SA**2==SB**2==U**3==I and U!=I and J*U*J==U.T
assert SA+SB==R+R.T
assert U*R**2==R**2*U and U!=R**2
print("U",U,"spectrum",U.eigenvals())
print("ring Laplacian spectrum",(2*I-SA-SB).eigenvals())
x=Matrix([0,1,1])
y=D*x
assert D*F[1:,1:]==Q(2,9)*D
def score(z,exchange):
    return 17+4*z.dot(exchange*z)/z.dot(z)
def local(z,i,j):
    return score(Matrix([z[i],z[j]]),diag(1,-1))
def scores(O,z):
    return [score(O**n*z,J) for n in range(4)]
assert scores(R**2,y)==[13]*4
assert scores(U,y)==[13,19,19,13]
assert D.T*U.T*J*U*D==D.T*D/2
assert D.T*(U**2).T*J*U**2*D==D.T*D/2
assert [local(U**n*y,1,0) for n in range(4)]==[13,17,21,13]
print("global rotation",scores(R**2,y),"global paired reflections",scores(U,y))
for n in range(4):
    z=U**n*y
    print("step",n,list(z),"local",local(z,1,0),"pair swap",score(z[:2,:],Matrix([[0,1],[1,0]])))
# All six choices of an ordered pair sharing the B index.
for i,j in permutations(range(6),2):
    if pairs[i][1]==pairs[j][1]:
        out=[]
        for n in range(3):
            z=U**n*y
            out.append(local(z,i,j) if z[i] or z[j] else None)
        print("B pair",i,j,out)
        if pairs[i][1]==0:
            assert out==[17,None,17]
        else:
            assert out in ([13,17,21],[21,17,13])
L=I[[1,0],:]
assert L*D==Matrix([[0,-1,1],[1,-1,0]])
assert L*U*D==Matrix([[1,0,-1],[-1,0,1]])
assert L*U**2*D==Matrix([[-1,1,0],[0,1,-1]])
assert [local((U.T)**n*y,1,0) for n in range(4)]==[13,21,17,13]
print('All checks passed')
