"""Run with Python 3 and SymPy. Matrices use zero-based station order."""
from itertools import product
import sympy as s
import csv
def mul(a,b):
    return 0 if a*b==0 else 1+(a+b-2)%3
def pt(v):
    return min(tuple(mul(j,x) for x in v) for j in (1,2,3))
def L(x):
    a,b,c=x
    return mul(2,c),a^c,b^c
def H(x):
    a,b,c=x
    return c^mul(2,a),a^c^mul(2,b),b^mul(2,c)
def stations(f):
    v=(1,0,0)
    V=[]
    for i in range(21):
        V.append(pt(v))
        v=f(v)
    assert len(set(V))==21 and pt(v)==V[0]
    return V
def dot(x,v):
    a,b,c=[mul(p,q) for p,q in zip(x,v)]
    return a^b^c
X=list(product(range(4),repeat=3))
V=stations(L)
signed={v: (1 if i in (7,14) else -1) for i,v in enumerate(V) if i in (7,14,9,15,18)}
assert set(signed)=={v for v in V if dot(v,(1,1,1))==0}
fano={v for v in V if max(v)==1}
assert {V.index(v) for v in fano & set(signed)}=={7,14,15}
print('Fano intersection',[(V.index(v),v) for v in V if v in fano and v in signed])
assert sum(len({v for v in fano if not dot(v,x)})==3 for x in V)==7
u=s.Matrix([[4*int(dot(x,v)==0)-1 for v in V] for x in X])
assert u.T*u==192*s.eye(21)
mask=s.Matrix([int((a==b)!=(a==c)) for a,b,c in X])
w=u*s.Matrix([signed.get(v,0) for v in V])
assert 8*mask==3*s.ones(64,1)+w and sum(mask)==24
E=s.ones(4)/4+s.Matrix([3,-1,-1,-1])*s.Matrix([[3,-1,-1,-1]])/12
Z=s.eye(4)-E
for k in (0,2,3):
    P=sum((s.kronecker_product(*[Z if bit else E for bit in bits])
         for bits in product((0,1),repeat=3) if sum(bits)==k),s.zeros(64))
    print('dark count',k,'squared norm',w.dot(P*w)/192)
    assert w.dot(P*w)/192=={0:s.Rational(13,9),2:s.Rational(8,3),3:s.Rational(8,9)}[k]
    if k==0:
        print('individual bright norms',[u[:,i].dot(P*u[:,i])/192 for i in [7,14,15,9,18]])
        wr=s.Matrix([w[X.index((a,a^b,a^c))] for a,b,c in X])
        assert P*wr==wr
t=s.symbols('t')
g=s.symbols('t1 t2 t3')
C=s.eye(21)[:,list(range(1,21))+[0]]
for name,f in [('L',L),('H',H)]:
    order=stations(f)
    v=s.Matrix([signed.get(x,0) for x in order])
    print(name,[(i,x) for i,x in enumerate(v) if x])
    B=s.Matrix.hstack(*[C**j*v for j in range(21)])
    gram=B.T*B
    assert B.applyfunc(abs).T*B.applyfunc(abs)==4*s.eye(21)+s.ones(21)
    assert B.det()=={'L':-524288,'H':-88064}[name]
    assert gram.det()==B.det()**2
    print('det basis',B.det(),'Gram det',s.factorint(gram.det()))
    print('Gram row',list(gram[0,:]))
    A=C*s.diag(*[g[2 if z else 1 if y else 0] for x,y,z in order])
    state=v
    N=s.zeros(21,1)
    for j in range(21):
        N+=state
        state=A*state
    p=g[0]*g[1]**4*g[2]**16
    assert state==p*v and ((s.eye(21)-A)*N-(1-p)*v).applyfunc(s.expand)==s.zeros(21,1)
    num=s.expand(v.dot(N))
    unif=num.subs(dict.fromkeys(g,t))
    assert unif==sum(gram[0,i]*t**i for i in range(21)) and unif.subs(t,1)==1
    print('uniform',unif)
    print('graded',num)
    with open('Gram-'+name+'.csv','w',newline='') as file:
        csv.writer(file).writerows(gram.tolist())
    with open('response-'+name+'.txt','w') as file:
        print('Common denominator:',1-p,'\nProjected numerator:',num,'\nEqual-gain numerator:',unif,file=file)
        for i,x in enumerate(N):print(i,x,file=file)
