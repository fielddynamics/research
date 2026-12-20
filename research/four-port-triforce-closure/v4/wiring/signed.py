"""Run python signed.py with SymPy. Exact arithmetic, no scheduled switches."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from model import s, Id, C, Ds, M, S
D=Ds[1]
E=Id-D
H=C**7
e,z=s.symbols('e z')
assert s.diff((1+e)**17*(1+z*e)**4,e).subs(e,0)==(E+z*D).trace()==17+4*z
assert M*D==D*M and M.det()!=0
assert H**3==Id
print("Middle stations", [i for i in range(21) if D[i,i]])
for L in [C,H]:
    assert D*L*D==s.zeros(21)
    assert (L*S*L.T).trace()==13
    assert (D*L*S*L.T*D)==D
# Fixed fractional intensity dial with negative slope on four modes in
# the launched chamber and positive slope on every other mode.
N=s.diag(D,s.zeros(21))
U=Id.col_join(s.zeros(21))
def slope(Y):
    # Orthonormalize the incident subspace for equal gain weighting.
    # tr[(Y'Y)^-1 Y'(I-2N)Y] = log-det intensity derivative at zero.
    G=(Y.T*Y).inv(method='DM')
    return 21-2*((Y.T*N*Y)*G).trace()
def test(label,L,F,steps):
    A=L*E*F
    B=L*D*F
    W=A.row_join(B).col_join(B.row_join(A))
    assert W.T*W==s.diag(F.T*F,F.T*F)
    assert N*W*N==s.zeros(42)
    Y=U
    print(label)
    for n in range(max(steps)+1):
        if n in steps:
            r=slope(Y)
            print(n,r if r.q<100000 else r.evalf(12),'exact targets',r in (13,17,21))
            if n==0: assert r==13
            if n==1: assert r==13
            if n==7 and label=='C with M': assert r!=17
        Y=W*Y
for L,name in [(C,'C'),(H,'H')]:
    test(name+' alone',L,Id,range(7))
    test(name+' with M',L,M,list(range(8))+([14,21] if name=='C' else []))
