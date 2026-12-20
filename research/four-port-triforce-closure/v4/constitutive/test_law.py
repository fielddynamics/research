"""Run from this folder with python test_law.py and SymPy. No fit to G or alpha."""
import csv
import sys
from pathlib import Path
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from model import C, M, S, Id, Ds, v, T

D=Ds[1]
E=Id-D
A=C*M
z=s.Symbol("z", real=True)
x=s.Symbol("x", positive=True)
mu=x/(1+x)
bias=2*mu-1
R=E+z*D
step=A*R
assert s.cancel(mu+mu.subs(x,1/x)-1)==0
assert s.cancel(x*(1-mu)-mu)==0
assert s.simplify(s.diff(13+8*mu,x).subs(x,1))==2
assert s.simplify(bias.subs(x,1/x)+bias)==0
assert (R.subs(z,bias)-(x*Id+S)/(1+x)).applyfunc(s.cancel)==s.zeros(21)
assert R.trace()==17+4*z and s.cancel(R.trace().subs(z,bias)-13-8*mu)==0
assert (R.T*R).trace()==17+4*z**2
assert S==E-D and R.subs(z,-1)==S and step.subs(z,-1)==T
assert M*D==D*M and step==C*R*M
assert D*A*D==s.zeros(21)
assert A.inv()*step==R
assert step.trace()==s.Rational(37,243)
t2=s.expand((step**2).trace())
print('Two-step trace:',s.factor(t2))
assert s.degree(t2,z)==1
print('Reference determinant:',A.det())
print('Local torsion read:',v.dot(R*v)/5)
# Rank-four update for G(z)=(I-A(E+zD))^-1.
L=Id[:,[1,4,14,16]]
assert L*L.T==D
G0=(Id-A*E).inv()
B=G0*A*L
H=s.eye(4)-z*L.T*B
den=s.factor(H.det())
# The determinant lemma bounds the two trace numerators by degree four.
def numerator(Y):
    return s.Poly(s.expand(den*(Y*G0).trace()+z*(H.adjugate()*L.T*G0*Y*B).trace()),z)
a,b=numerator(E),numerator(D)
balance=4*a-17*b
for label,poly in [('balance',balance),('signed denominator',a-b)]:
    print(label,'primitive coefficients, descending:',poly.primitive()[1].all_coeffs())
print('Real balance roots in [-1,1]:',balance.intervals(inf=-1,sup=1,eps=s.Rational(1,10**14)))
print('signed read denominator roots:',(a-b).count_roots(-1,1))
assert balance.count_roots(-1,1)==(a-b).count_roots(-1,1)==0
assert balance.eval(0)>0 and (a-b).eval(0)>0
# Sign certificate independent of root isolation.
assert balance.nth(0)>sum(abs(balance.nth(i)) for i in range(1,5))
assert (a-b).nth(0)>sum(abs((a-b).nth(i)) for i in range(1,5))
assert all(s.degree(poly.as_expr(),z)<=4 for poly in (balance,a-b))
print('The signed Green ratio is strictly below 17/13 throughout [-1,1].')
assert s.simplify(sum(A[:,i].dot(step[:,i])/A[:,i].dot(A[:,i]) for i in range(21))-R.trace())==0
assert s.expand(t2-(13577+32886*z)/531441)==0
assert s.simplify(17+4*(531441*t2-13577)/32886-R.trace())==0
Z0=A*E
assert D*C*D==s.zeros(21) and C*D*C.T*D==s.zeros(21)
assert Z0*(M.inv()*C.T*D)==D
ranks=[(Z0**j).to_DM().rank() for j in range(6)]
assert ranks==[21,17,13,10,9,9]
print('Transition ranks 0..5:',ranks)
assert (Z0**21).to_DM().rank()==9
assert (S*R*S)==R
assert (R.T*R)[14,14]==z**2
assert s.expand(v.dot(R*v)/5-(4+z)/5)==0
assert min(i for (i,) in Z0.charpoly().as_poly().as_dict())==12

# Signed reference contrast and two-stage interference loss.
assert (Id-R.T*R-(1-z**2)*D).applyfunc(s.expand)==s.zeros(21)
assert (R.subs(z,-z)-S*R)==s.zeros(21)
def rank(M):
    return M.to_DM().rank()
def num(t):
    return t.evalf(13)
with open('response.csv','w',newline='') as output:
    writer=csv.writer(output)
    writer.writerow(['x','mu','bias','local_trace','power_sum','step_trace','two_step_trace','step_rank','cycle_rank','even_mean','odd_mean','E_over_S','E_over_R','matched_intensity','total_intensity','fraction'])
    for field in [0,s.Rational(1,10),s.Rational(1,2),1,s.Rational(3,2),2,10,s.oo]:
        u=s.Integer(1) if field==s.oo else s.Rational(field)/(1+field)
        k=2*u-1
        P=R.subs(z,k)
        Z=step.subs(z,k)
        assert Z.det()==A.det()*k**4
        assert A.inv()*Z==P
        G=(Id-Z).inv()
        ae,be=(E*G).trace(),(D*G).trace()
        assert den.subs(z,k)*ae==a.eval(k) and den.subs(z,k)*be==b.eval(k)
        N=Z**21
        y=N*v
        matched=(v.dot(y)/5)**2
        total=y.dot(y)/5
        row=[field,u,k,P.trace(),(P.T*P).trace(),Z.trace(),(Z**2).trace(),rank(Z),rank(N)]
        vals=[ae/17,be/4,ae/(ae-be),ae/(ae+k*be),matched,total,matched/total]
        writer.writerow(row+list(map(num,vals)))
        if field in (0,1,s.oo):print(row,list(map(num,vals)))
print('Checks passed.')
