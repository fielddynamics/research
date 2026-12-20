from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from model import C, M, Id, Ds, S, s, I, J, F, restrict, kron
D=Ds[1]
E=Id-D
K=restrict(kron(I,I-F,J))
assert K*D==K and K.rank()==4 and D*M==M*D
H=C**7
grades=[H**j*D*(H.T)**j for j in range(3)]
P=Id-sum(grades,s.zeros(21))
assert P*P==P and P.rank()==9 and H*P==P*H and H**3==Id
assert (H*S)**3==2*P-Id and (H*S)**6==Id
def sites(X):
    return [i for i in range(21) if X[i,i]]
print("Sets",list(map(sites,grades)),sites(P))
T=C*E*M
def rank(A):
    return A.to_DM().to_field().rank()
assert [rank(T**j) for j in range(6)]==[21,17,13,10,9,9]
print("Single chamber", [rank(T**j) for j in range(6)])
Y=(T**4).columnspace()
Y=s.Matrix.hstack(*Y)
assert Y.cols==9 and rank(T*Y)==9
print("Intersection",9-rank((Id-P)*Y),"projection rank",rank(P*Y))
print("Shared coordinate axes",[j for j in sites(P) if rank(Y.row_join(Id[:,j]))==9])
print("Missing output rows",[j for j in range(21) if Y.row(j).is_zero_matrix])
print("P leakage under T, H*M",rank((Id-P)*T*P),rank((Id-P)*H*M*P))
print("Shifted complement intersections",[9-rank((Id-C**j*P*(C.T)**j)*Y) for j in range(7)])
assert 9-rank((Id-P)*Y)==1 and rank(P*Y)==5
shared=Y*((Id-P)*Y).nullspace()[0]
assert shared/shared[10]==s.Matrix([104 if j==10 else -330 if j==12 else -169 if j in (13,20) else -91 if j==19 else 0 for j in range(21)])/104
print("Shared vector",list(shared/shared[sites(s.diag(*shared))[0]]))
# Both outgoing leads feed the next identical junction, equal propagation.
for label,L,N in [('v4',C,M),('pure shift',C,Id),('order three',H,Id),('order three plus bond',H,M)]:
    A=L*N
    B=L*S*N
    R=L*E*N
    X=L*D*N
    W=R.row_join(X).col_join(X.row_join(R))
    assert W.T*W==s.diag(N.T*N,N.T*N)
    a=b=Id
    print(label)
    for n in range(22):
        if n in [0,1,2,3,4,5,6,7,14,21]:
            print(n,rank(a+b),rank(a-b))
        a=A*a
        b=B*b
# A nonzero determinant mod a prime certifies full rank over Q.
field=s.GF(1000003)
def mod(X):
    assert all(t.is_Integer for t in 729*X)
    return (729*X).applyfunc(int).to_DM().convert_to(field)
a=b=Id.to_DM().convert_to(field)
A,B=mod(C*M),mod(C*S*M)
for n in range(1,64):
    a,b=A*a,B*b
    if n>=7:
        assert (a+b).rank()==21 and (a-b).rank()==21,n
print("Both outputs certified full rank at steps 7 through 63")
