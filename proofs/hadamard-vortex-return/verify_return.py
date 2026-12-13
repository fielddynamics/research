"""Verify the Hadamard return on a 15-site graph and the three-level lift.

Run python -B verify_return.py. Exact calculations precede the independent
floating-point checks. No repository data files or network calls are needed.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import numpy as np
from scipy.linalg import expm
import sympy as s

checks = 0


def check(label, value):
    global checks
    if not value:
        raise AssertionError("FAIL " + label)
    checks += 1
    print("PASS", label)


def zero(M):
    return M.applyfunc(s.expand) == s.zeros(*M.shape)


def close(A, B):
    return np.allclose(A, B, rtol=0, atol=2e-11)


S = s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
F6 = s.eye(3).col_join(-s.eye(3))
H4 = s.ones(4,1).row_join(S)
P = s.ones(4)/4
D = s.eye(4)-P
R = 2*P-s.eye(4)
J = s.diag(-1,1,1,1)
x = s.Symbol('x')
p = x**3-x**2-11*x+9
q = (x+4)*x*(x-2)*(x-4)
bounds = [(-3245,-3244),(806,807),(3438,3439)]


def graph(u,v,w):
    # Matrix entries, not unsigned hopping strengths. Order O, F, A, B.
    H = s.diag(1,*([1]*6+[0]*4+[2]*4))
    for j,a in enumerate([u]*6+[v]*4+[w]*4,1):
        H[0,j] = H[j,0] = a
    for i in range(6):
        for j in range(6):
            if F6.row(i).dot(F6.row(j)) == 0:
                H[1+i,1+j] = -s.Rational(1,2)
        for j in range(4):
            a = 7+j if F6.row(i).dot(S.row(j)) == 1 else 11+j
            H[1+i,a] = H[a,1+i] = -s.sqrt(3)/2
    return H


def symbolic():
    check('tetrahedral Gram identity', S*S.T == 4*D)
    check('Hadamard frame', H4.T*H4 == 4*s.eye(4))
    check('corner return is a signed Hadamard', -J*R*J == H4/2)
    check('reflection fixes the mean and negates details', R*P == P and R*D == -D)
    u,v,w = s.symbols('u v w',real=True)
    H = graph(u,v,w)
    check('50 undirected bonds on the prescribed graph',
          H == H.T and sum(H[i,j]!=0 for i in range(15) for j in range(i)) == 50)
    E,V = s.zeros(15,4),s.zeros(15,9)
    E[0,0] = 1
    E[1:7,1] = s.ones(6,1)/s.sqrt(6)
    E[7:11,2] = E[11:15,3] = s.ones(4,1)/2
    V[1:7,:3] = F6/s.sqrt(2)
    V[7:11,3:6] = V[11:15,6:9] = S/2
    C = s.eye(15)-E*E.T-V*V.T
    check('orthonormal scalar and vector embeddings', zero(E.T*E-s.eye(4))
          and zero(V.T*V-s.eye(9)) and zero(E.T*V))
    check('remaining two dimensions are core-only', C.rank()==2 and C*C==C
          and C[:,7:]==s.zeros(15,8) and C[:,0]==s.zeros(15,1))
    a = 3/s.sqrt(2)
    B = s.Matrix([[-1,-a,-a],[-a,0,0],[-a,0,2]])
    m = s.Matrix([s.sqrt(6)*u,2*v,2*w])
    M = s.Matrix([[1]]).row_join(m.T).col_join(m.row_join(B))
    b = s.sqrt(6)/2
    L = s.Matrix([[1,-b,b],[-b,0,0],[b,0,2]])
    check('scalar restriction for arbitrary center links', zero(H*E-E*M))
    check('all three polarizations share one block', zero(H*V-V*s.kronecker_product(L,s.eye(3))))
    check('core remainder has energy two', zero(H*C-2*C))
    check('odd cubic spectrum', L.charpoly(x).as_expr() == s.expand((x+1)*(x-1)*(x-3)))
    check('ring components are nonzero', all((L-t*s.eye(3)).nullspace()[0][0]!=0 for t in (-1,1,3)))
    check('three nonzero current factors', [t-1+2*H[1,2] for t in (-1,1,3)] == [-3,-1,1])
    check('scalar principal minor', B.charpoly(x).as_expr()==p)
    check('strict interlacing', [p.subs(x,i) for i in (-4,0,2,4)]==[-27,9,-9,13])
    check('arrowhead constant fixed by trace', s.div(q,p,x)[0]==x-1)
    e = s.Matrix([1,-a/x,-a/(x-2)])
    check('scalar eigenvector identity', all(s.cancel(t)==0 for t in
          (B-x*s.eye(3))*e-s.Matrix([-p/(x*(x-2)),0,0])))
    # In the eigenbasis of B, det(xI-M)=(x-1)p-sum r_i^2 p/(x-beta_i).
    # Interpolate the remainder at all three algebraic roots simultaneously.
    r2 = s.rem(-q*s.invert(p.diff(x),p,x),p,x)
    check('all squared border entries interpolate exactly',
          s.rem(r2*p.diff(x)+q,p,x)==0 and s.degree(q-(x-1)*p,x)<=2)
    check('even target polynomial', s.Poly(q,x).all_coeffs()==[1,-2,-16,32,0])
    full = E*E.T+C-V*V.T
    expected = s.diag(1,s.zeros(6),R,R)
    expected[1:7,1:7] = s.kronecker_product(s.Matrix([[0,1],[1,0]]),s.eye(3))
    check('reassembled 15-site return', zero(full-expected))
    check('all corner leakage blocks vanish', full[:7,7:]==s.zeros(7,8))
    # With identical chambers, one uniform and one contrast vector
    # have the same energy but must acquire opposite phases.
    d=s.Symbol('d')
    Hsym=H.subs(w,v)
    Hsym[7:,7:]=d*s.eye(8)
    mean=s.ones(4,1)
    col=S[:,0]
    for tag,vec,sign in [('mean',mean.col_join(-mean),1),('detail',col.col_join(col),-1)]:
        state=s.zeros(7,1).col_join(vec)
        check('identical chambers: dark '+tag, zero(Hsym*state-d*state)
              and expected*state==sign*state)
    return expected


# Outward rational interval arithmetic for the three signed border entries.
def plus(A,B):
    return A[0]+B[0], A[1]+B[1]


def mul(A,B):
    vals = [a*b for a in A for b in B]
    return min(vals),max(vals)


def inv(A):
    if A[0]*A[1]<=0:
        raise ValueError('interval crosses zero')
    return 1/A[1],1/A[0]


def root(A):
    scale = 10**12
    return (F(isqrt(int(A[0]*scale**2)),scale),
            F(isqrt(int(A[1]*scale**2))+1,scale))


def point(t):
    return F(t),F(t)


def certified_border():
    out=[point(0)]*3
    for i,(lo,hi) in enumerate(bounds):
        X=(F(lo,1000),F(hi,1000))
        check(f'root {i+1} bracket', p.subs(x,X[0])*p.subs(x,X[1])<0)
        for _ in range(20):
            mid=sum(X)/2
            X=(X[0],mid) if p.subs(x,X[0])*p.subs(x,mid)<0 else (mid,X[1])
        diff=lambda n: plus(X,point(-n))
        negq=mul(point(-1),mul(mul(diff(-4),X),mul(diff(2),diff(4))))
        deriv=plus(mul(plus(mul(point(3),X),point(-2)),X),point(-11))
        a=mul(point(-3),inv(root(point(2))))
        vec=[point(1),mul(a,inv(X)),mul(a,inv(diff(2)))]
        norm2=plus(point(1),plus(mul(vec[1],vec[1]),mul(vec[2],vec[2])))
        coeff=mul(point([-1,1,1][i]),root(mul(negq,inv(mul(deriv,norm2)))))
        out=[plus(old,mul(coeff,y)) for old,y in zip(out,vec)]
    for val,(lo,hi),i in zip(out,[(-542,-541),(-2247,-2246),(-814,-813)],range(3)):
        check(f'border {i+1} strictly negative', F(lo,1000)<val[0]<=val[1]<F(hi,1000))


def numeric(expected):
    B=np.array([[-1,-3/np.sqrt(2),-3/np.sqrt(2)],[-3/np.sqrt(2),0,0],[-3/np.sqrt(2),0,2]])
    beta,e=np.linalg.eigh(B)
    e*=np.sign(e[0])
    weights=-np.prod(beta[:,None]-[-4,0,2,4],axis=1)/(3*beta**2-2*beta-11)
    m=e@([-1,1,1]*np.sqrt(weights))
    links=m/np.array([np.sqrt(6),2,2])
    H=np.array(graph(*map(float,links)),float)
    check('full spectrum',close(np.linalg.eigvalsh(H),
          [-4,-1,-1,-1,0,1,1,1,2,2,2,3,3,3,4]))
    error=np.linalg.norm(expm(-1j*np.pi*H)-np.array(expected,float))
    check('independent 15 by 15 matrix exponential',error<1e-12)
    print('Center links',*[f'{t:.12f}' for t in links])
    print(f'Frobenius residual {error:.3e}')
    perturbed=H.copy()
    perturbed[0,1:7]+=0.01
    perturbed[1:7,0]+=0.01
    check('symmetry alone does not fix the return',
          np.linalg.norm(expm(-1j*np.pi*perturbed)-np.array(expected,float))>1e-3)


def hierarchy():
    I=s.eye(4)
    rot=I[:,[0,2,3,1]]
    kron=s.kronecker_product
    rotation=kron(rot,rot,rot)
    Q=(s.eye(64)+rotation+rotation.T)/3
    grades=[kron(D,P,P),kron(I,D,P),kron(I,I,D)]
    Pi=Q-kron(P,P,P)
    check('rotation average rank', Q*Q==Q and Q.trace()==22)
    check('invariant grade ranks',[int((Q*d).trace()) for d in grades]==[1,4,16]
          and all(d*d==d and d*Q==Q*d for d in grades))
    check('orthogonal detail decomposition',Q*sum(grades,s.zeros(64))==Pi
          and all(a*b==s.zeros(64) for a,b in product(grades,repeat=2) if a!=b))
    U=kron(I,R,P)+grades[2]
    # Independent recursive synthesis: the grades wait 0,1,2 return intervals.
    out=s.zeros(64)
    for j in range(3):
        pre=s.eye(4**j)
        post=s.ones(4**(2-j),1)/2**(2-j)
        V=kron(pre,S/2,post)
        out+=V*kron(pre,(S.T*R**j*S)/4)*V.T
    check('local reflection lifts to the middle sign',out==s.eye(64)-kron(P,P,P)-2*grades[1])
    check('one direct middle-level return gives the same map', U==s.eye(64)-2*grades[1])
    check('endpoint and mean traces',[(Pi*op).trace() for op in [s.eye(64),(s.eye(64)+U)/2,U]]==[21,17,13])
    check('unique grade-scalar sign with trace 13', [t for t in product([-1,1],repeat=3)
          if sum(a*b for a,b in zip(t,[1,4,16]))==13]==[(1,-1,1)])
    alt=s.diag(s.eye(17),-s.eye(4))
    check('trace alone permits other involutions',alt**2==s.eye(21) and alt.trace()==13
          and alt!=s.diag(1,-s.eye(4),s.eye(16)))
    # Normalized gather and scatter plus the untouched fine residual.
    gather=kron(I,I,s.ones(1,4)/2)
    check('64-address gather and scatter',gather.T*kron(I,R)*gather+grades[2]==U)
    c=s.Matrix([s.sqrt(2)/2]+[s.sqrt(6)/6]*3)
    delta=c-s.ones(4,1)/2
    W=(I-2*delta*delta.T/delta.dot(delta)).applyfunc(lambda a:s.expand(s.radsimp(a)))
    check('solid-angle alignment', (W*c-s.ones(4,1)/2).applyfunc(s.simplify)==s.zeros(4,1)
          and (W.T*W-I).applyfunc(s.simplify)==s.zeros(4))
    check('weighted sibling reflection',(W.T*R*W-2*c*c.T+I).applyfunc(s.simplify)==s.zeros(4))
    r,z0=s.symbols('r z0',positive=True)
    flux=z0/r**2
    work=r**2*(flux**2/2+2*flux**s.Rational(3,2)/3)
    response=[]
    for radius in [1,2,4]:
        val=s.integrate(work,(r,radius,2*radius))
        dv=val.diff(z0)
        response.append(s.simplify(8*(dv.subs(z0,4*z0)/2-dv)/z0))
    check('dual radial link cancellation',response==[4,2,1])
    T=sum((a*b for a,b in zip(response,[kron(I,P,P),kron(I,I,P),s.eye(64)])),s.zeros(64))
    check('radial response selector',(7*s.eye(64)-T)*(T-s.eye(64))==8*grades[1])
    t,z=s.symbols('t z')
    A=s.Matrix([[1,0],[t,1]])
    L=kron(A,A)
    swap=I[[0,2,1,3],:]
    W=L.subs(t,1)
    check('local shear factorization',swap*W*s.diag(1,-2,-2,4)*W.T==-2*J*R*J)
    M=s.diag(1,L,kron(L,L))
    G=s.diag(1,z*s.eye(4),s.eye(16))
    check('null rotation relative law', zero(G*M*M.subs(t,-t)-G))
    check('graded shear trace', (G*M).trace()==17+4*z)
    check('unipotent shear has unit determinant',M.det()==1)


if __name__=='__main__':
    target=symbolic()
    certified_border()
    numeric(target)
    hierarchy()
    print(f'{checks}/{checks} checks passed')
