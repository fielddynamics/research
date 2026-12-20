"""Exact Chapter 6 bond test. Run python bond.py with SymPy installed."""
import sympy as s
from itertools import product
from pathlib import Path
import csv
D=range(4)
X=list(product(D, repeat=3))
# Digits 0, 1, omega, omega^2. Addition is XOR.
def mul(a,b):
    return 0 if not a*b else 1+(a+b-2)%3
def L(v):
    a,b,c=v
    return (mul(2,c),a^c,b^c)
def orbit(v):
    return tuple(sorted(tuple(mul(k,t) for t in v) for k in (1,2,3)))
v=(1,0,0)
V=[]
for i in range(21):
    V.append(v)
    v=L(v)
assert orbit(v)==orbit(V[0]) and len(set(map(orbit,V)))==21
assert [i for i,v in enumerate(V) if v[2]==0]==[0,1,4,14,16]
# The three nontrivial character terms sum to 3 or -1.
def wave(x,v):
    a,b,c=[mul(p,q) for p,q in zip(x,v)]
    return 3 if a^b^c==0 else -1
U=s.Matrix([[wave(x,v) for v in V] for x in X])
assert U.T*U==192*s.eye(21) and s.ones(1,64)*U==s.zeros(1,21)
M=s.zeros(64)
for a,b in product(D,repeat=2):
    ids=[16*a+4*b+c for c in D if c!=a]+[16*a+4*b+a]
    W=s.Matrix([[0,2,2,1],[2,0,2,1],[2,2,0,1],[1,1,1,6]])
    for i,j in product(D,repeat=2): M[ids[i],ids[j]]=W[i,j]
P=M/9
T=U.T*P*U/192
C=s.eye(21)[:,list(range(1,21))+[0]]
mean=s.ones(64,1)
B=mean.row_join(U)
F=s.diag(s.Rational(1,64),*([s.Rational(1,192)]*21))*B.T*P*B
assert P*B==B*F
assert T.eigenvals()=={s.Rational(4,9):1,s.Rational(-2,9):10,s.Rational(7,9):5,s.Rational(1,3):5}
assert F.eigenvals()=={s.Rational(-2,9):10,s.Rational(7,9):6,s.Rational(1,3):6}
assert T[[0,1,4,14,16],[i for i in range(21) if V[i][2]]].rank()==5
A=C*T
ret=A**21
kept=(s.diag(1,C)*F)**21
assert ret!=T.det()*s.eye(21) and kept[1:,1:]!=T.det()*s.eye(21)
def export(name,m,labels):
    with Path(name+'.csv').open('w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['output/input']+labels)
        for label,row in zip(labels,m.tolist()):
            w.writerow([label]+row)
export('bond64',P,[''.join(map(str,x)) for x in X])
export('bond22',F,['mean']+list(range(21)))
export('bond21',T,list(range(21)))
export('return21',ret,list(range(21)))
# Chapter 5 indicator and all five Singer lines through 7
D0={0,1,4,14,16}
line=lambda j: {(k+j)%21 for k in D0}
mask=s.Matrix([int((a==b)!=(a==c)) for a,b,c in X])
assert sum(mask)==24
assert 8*mask==3*mean+U[:,7]+U[:,14]-U[:,9]-U[:,15]-U[:,18]
assert line(14)=={7,9,14,15,18}
assert F[0,8]==s.Rational(1,3) and F[8,0]==s.Rational(1,9)
assert all(F[0,i+1]==0 for i in range(21) if i!=7)
assert T[:,7]==s.eye(21)[:,7]*s.Rational(4,9)
blocks=[]
for j in sorted({(7-i)%21 for i in D0}):
    quartet=line(j)-{7}
    head,=quartet&D0
    ids=[head]+sorted(quartet-{head})
    blocks.append(ids)
    assert 9*T.extract(ids,ids)==s.Matrix([[6,1,1,1],[1,0,2,2],[1,2,0,2],[1,2,2,0]])
    assert T.extract(ids,sorted(set(range(21))-quartet)).is_zero_matrix
assert len(set(sum(blocks,[])))==20
print("Singer quartets",blocks)
print("24-address mask, mean and spectra verified")
print("determinant squared",float(T.det()**2),"geometric mean",float(abs(T.det())**s.Rational(2,21)))
print("21 steps from station 0, contrast intensity",float(ret[:,0].dot(ret[:,0])))
print("output 1 amplitude with mean removed / retained",float(ret[1,0]),float(kept[2,1]))
assert ret[1,0]>0 and kept[2,1]>0
print("distinct masks",[(i, sum(mask[j] for j in range(64) if U[j,i]==3)) for i in sorted(line(14))])
with open('address-map.csv','w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['address','difference']+list(range(21)))
    for i,x in enumerate(X):
        w.writerow([''.join(map(str,x)),mask[i]]+list(U[i,:]))
assert F**2 != F
assert (F**2)[8,8]==s.Rational(19,81) and (T**2)[7,7]==s.Rational(16,81)
assert T.extract([2,8,11],[0])==s.ones(3,1)/9
for name,mat in [('bond64',P),('bond22',F),('bond21',T),('return21',ret)]:
    with open(name+'.csv',newline='') as f:
        rows=list(csv.reader(f))
        assert s.Matrix([[s.Rational(t) for t in row[1:]] for row in rows[1:]])==mat
print("CSV round trips passed")
