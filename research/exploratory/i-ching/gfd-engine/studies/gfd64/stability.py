"""Time-face, reflection-odd block of the proposed pair interaction."""
from model import *
import sympy as sp
from scipy.integrate import solve_ivp
U,reps=oddbasis()
J=np.zeros((64,64),int)
for a,b in contacts:
    J[a,a]=J[b,b]=1
    J[a,b]=J[b,a]=-1
def reduce7(A):
    P=U.T@A@U
    assert not np.any(P%6)
    assert np.array_equal(A@U,U@(P//6))
    return P//6
diff=reduce7(J)
mask=reduce7(np.diag(abs(chi)))
time=chi*(f==0)
assert np.array_equal(time,-U[:,0])
def blocks(s,r=.5):
    q=r/(1-r)
    h=reduce7(surface(s))
    a=h-(3-2*s+q)*np.eye(7)+q*mask
    b=a+r/(1-r)**2*diff/2
    return a,b
def dyn(s,r=.5):
    a,b=blocks(s,r)
    return np.block([[a*0,a],[-b,a*0]])
def exact(s):
    a,b=map(lambda x:sp.Matrix(x.astype(int)),blocks(s))
    x=sp.symbols('x')
    p=(-a*b).charpoly(x).as_expr()
    seed=sp.zeros(14,1); seed[7]=-1
    D=sp.Matrix(dyn(s).astype(int))
    z=sp.symbols('z')
    meas=sp.zeros(1,14)
    meas[0,0]=meas[0,6]=-1
    response=sp.factor((meas*(z*sp.eye(14)-D).inv()*seed)[0])
    print('parity',s,'representatives',reps)
    print('characteristic in squared rate',sp.factor(p))
    print('roots isolated',sp.intervals(p,eps=sp.Rational(1,10**10)))
    print('TIME phase to real triangle',response)
    print('squared growth roots',np.linalg.eigvals(np.array(-a*b,float)))
    return p
if __name__=='__main__':
    for s in [1,-1]:
        exact(s)
        print('H',reduce7(surface(s)))
        for r in [.25,.5,.75]:
            print('radius, fastest sector rate',r,np.max(np.linalg.eigvals(dyn(s,r)).real))
