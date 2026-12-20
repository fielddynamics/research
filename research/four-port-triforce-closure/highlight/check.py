"""Run python check.py with SymPy installed."""
from model import s, Id, S, M, C, T, v, U, X, B, Ds
import csv
E=(Id+S)/2
mask=s.Matrix([int((a==b)!=(a==c)) for a,b,c in X])
w=mask-s.ones(64,1)*s.Rational(3,8)
assert U*v==8*w and w.dot(w)==15 and v.dot(v)==5
assert B.det()==-2**19
t1,t2,t3=s.symbols('t1 t2 t3')
J=t1*Ds[0]+t2*Ds[1]+t3*Ds[2]
A=C*J
p=t1*t2**4*t3**16
assert A**21==p*Id
H=sum((A**i for i in range(21)),s.zeros(21))
assert (Id-A)*H==(1-p)*Id
assert H.diagonal()==s.ones(1,21)
assert (E*H).trace()==17 and (S*H).trace()==13
print('Symbolic identity verified')
def report(name,value):
    print(name, value.evalf(14),'exact',value)
def returns(N,x):
    y=N*x
    f=x.dot(y)/x.dot(x)
    return f, f**2,y.dot(y)/x.dot(x)
r0=s.Rational(17,13)
for name,Z in [('matched',C*S*s.diag(*M.diagonal())),('full',T)]:
    print(name)
    G=(Id-Z).inv()
    a=(E*G).trace()
    b=(Ds[1]*G).trace()
    ratio=a/(a-b)
    assert ratio==(E*G).trace()/(S*G).trace()
    assert (ratio==r0)==(4*a==17*b)==(name=='matched')
    N=Z**21
    f,matched,total=returns(N,v)
    report('trace ratio',ratio)
    report('amplitude',f)
    report('matched intensity',matched)
    report('total intensity',total)
    report('retained fraction',matched/total)
    report('matched highlight',ratio*matched)
    report('total highlight',ratio*total)
    print('relative to alpha-based prediction',float(ratio/r0*matched*137.035999177**21))
    if name=='matched':
        assert matched==total==Z.det()**2
    else:
        assert 0<matched<total
        report('mean even diagonal',a/17)
        report('mean odd diagonal',b/4)
        assert T**21!=T.det()*Id
        vals=[returns(N,B[:,k]) for k in range(21)]
        for j in [1,2]:
            print('min/max over 21 shifts',j,min((float(y[j]),k) for k,y in enumerate(vals)),max((float(y[j]),k) for k,y in enumerate(vals)))
        with open('shifts.csv','w',newline='') as out:
            writer=csv.writer(out)
            writer.writerow(['shift','amplitude','matched','total','fraction'])
            for k,(f,q,g) in enumerate(vals):
                writer.writerow([k]+[x.evalf(16) for x in [f,q,g,q/g]])
