from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from model import s,Id,Ds,S,C,M
D=Ds[1]
E=Id-D
P=Id.col_join(Id)
Q=Id.col_join(-Id)
J=E.row_join(D).col_join(D.row_join(E))
assert J*P==P and J*Q==Q*S
assert (P.T*J*P/2).trace()==21
assert (Q.T*J*Q/2).trace()==13
assert J[:21,:21].trace()==17
for L in [C,C**7]:
    W=s.diag(L*M,L*M)*J
    assert W*P==P*L*M and W*Q==Q*L*S*M
    assert (L*M).det()!=0
    # Same scalar chamber polarization across all stations, exact s=-1
    # requires pure difference. Full difference basis at every later step.
    assert D*L*D==s.zeros(21)
    R=L*S*L.T
    assert R.trace()==13 and D*R*D==D and E*R*E!=E
    # The alternative one-chamber detector already changes outer slopes
    # after one step. Compare the pulled back form on outer inputs.
    U=Id.col_join(s.zeros(21))
    Y=W*U
    N=s.diag(D,s.zeros(21))
    assert E*Y.T*N*Y*E!=s.zeros(21)
print("Junction signs, conserved common and difference channels, and grade leakage verified")
