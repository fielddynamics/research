"""Gate and orientation checks inherited from the Study 33 follow-up."""
import numpy as np
from itertools import product
from singer27 import times,readout
from gravity_units import H,transfer
from reference.gfd64.model import chi,c,u,k,f,act
from fractions import Fraction
F4=range(4)
# a + omega b encoded here as a + 2b. Engine pair code 2a+b, hence interchange.
swap=np.array([0,2,1,3])
X=swap[np.array([c,u,k]).T]
Q=[x for x in product(F4,repeat=3) if x!=(0,0,0) and next(t for t in reversed(x) if t)==1]
def d(x,q):return times(x[0],q[0])^times(x[1],q[1])^times(x[2],q[2])
V=np.array([[4*int(d(x,q)==0)-1 for q in Q] for x in X])
I=np.eye(21,dtype=int)
assert np.array_equal(V.T@V,192*I) and not V.sum(axis=0).any()
A=V/np.sqrt(192)
assert np.allclose(abs(A.T@readout()[0]).sum(axis=0),1)
cat=np.array([14 if max(q)>1 else 4 if sum(q)%2 else 3 for q in Q])
P=cat==4
D=np.array([max(q)==1 and q[1]==1 for q in Q])
def perm(g):return I[:,[Q.index(g(q)) for q in Q]]
E=perm(lambda q:tuple(times(a,a) for a in q))
def norm(q):
    r=next(a for a in reversed(q) if a)
    return tuple(times(times(r,r),a) for a in q)
S=perm(lambda q:norm(q[1:]+q[:1]))
s=np.diag(1-2*P)
assert np.trace(E)==7 and np.trace(s)==13 and (E@s==s@E).all()
assert (s@S==S@s).all() and all(np.array_equal(np.linalg.matrix_power(s@S,i),I)==(i==6) for i in range(1,7))
assert np.array_equal(V@E,act((0,2,1,3))@V)
assert np.array_equal(V,act((0,3,1,2))@V)
print('gate counts',np.unique(cat,return_counts=True),'D overlap',sum(P&D))
print('shell',[(Q[i],x) for i,x in enumerate(V.T@chi) if x])
for a in (f,c,u,k):assert any(np.array_equal(v,4*(a==0)-1) for v in V.T[P])
fn=sum(np.all((X==0)|(X==j),axis=1).astype(int) for j in (1,2,3))
assert fn@fn==30 and fn.sum()==24
assert np.array_equal(V.T@fn,24*(cat!=14))
a=np.ones(64)/8;b=fn/np.sqrt(30)
B=np.outer(b,a)-np.outer(a,b)
U=np.eye(64)+B+B@B/(1+a@b)
assert np.allclose(U@a,b) and np.allclose(U.T@U,np.eye(64))
assert np.allclose(U@V@E,act((0,2,1,3))@U@V)
# Restrict exchange-odd R-invariants to the 24 directed core bonds.
shell=chi!=0
assert np.linalg.matrix_rank(V@(I-E))==7
print('odd rank on shell',np.linalg.matrix_rank((V@(I-E))[shell]))
for i,q in enumerate(Q):
    if cat[i]==14:continue
    tri=[t for t in range(1,8) if sum(b*c for b,c in zip(q,map(int,format(t,'03b'))))%2==0]
    print(q,tri,cat[i])
# Native vacuum periodic pair B0 -> A1
h=np.rint(36*H(1,np.zeros(3)).real).astype(np.int64)
Z=h[132:196,64:128]
K=V.T@Z@V
print('leading mix',np.linalg.norm(K[np.ix_(P,~P)]),'leading leak',np.linalg.norm(Z@V-A@A.T@Z@V))
def summarize(M):
    power=np.sum(abs(M)**2,axis=0)
    g=[power[cat==i].sum() for i in [14,3,4]]
    print('sector W totals',g,'ratio',sum(g[:2])/(sum(g[:2])-g[2]),'share of four',g[2]/sum(g))
if K.any():
    summarize(K)
    z=(K*K).sum(0); print(Fraction(int(sum(z[~P])),int(sum(z[~P])-sum(z[P]))))
for t in [.25,.5,1.]:
    T=transfer(1,t)
    print('t',t)
    for label,L in [('G',A),('H0',U@A)]:
        M=L.T@T@L
        print(label,'mix',np.linalg.norm(M[np.ix_(P,~P)]),'leak',np.linalg.norm(T@L-L@M),'E defect',np.linalg.norm(E@M-M@E))
        summarize(M)
# R is a 120-degree rotation of the three positive and three negative axes.
from transfer31 import S as surface, W,J,axes,U as lift,Q as dark,K as core
from scipy.linalg import block_diag
rot=act((0,3,1,2))
t=block_diag(rot,rot)
assert np.array_equal(t@surface,surface@t)
for cyc in ([1,2,0,4,5,3],[2,0,1,5,3,4]):
    R6=np.eye(6)[cyc]
    if np.allclose(R6@J,J@t): break
assert np.allclose(R6@J,J@t) and np.allclose(R6@lift@W,lift@W@t)
assert np.allclose(core@R6,R6@core) and np.allclose(R6@dark,dark@R6)
assert np.allclose(dark@J[:,:64]@V,0)
from reference.gfd64.model import contacts
assert {tuple(sorted(r)) for r in contacts}=={tuple(sorted(r)) for r in rot.argmax(0)[contacts]}
assert np.array_equal(V[:,P].T@chi,np.zeros(4))
assert np.array_equal(4*chi,V[:,Q.index((2,3,1))]-V[:,Q.index((3,2,1))])
assert Fraction(int(sum(z[~P])),int(sum(z[~P])-sum(z[P])))==Fraction(331,235)
assert np.linalg.matrix_rank(K[np.ix_(P,~P)])==2
print('PASS symmetry, masks, exchange, signed pair, native transfer')
