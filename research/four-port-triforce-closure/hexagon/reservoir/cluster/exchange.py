"""J-reversible v4. All scalar signs per distinct singular value."""
from itertools import product
import numpy as np
import sympy as s
from singer import m,average,response,save

assert m.B.det()==-2**19
assert m.U.T*m.U==192*m.Id
L=m.Id[:,[0,7,14]]
P0=L*(s.eye(3)-s.ones(3)/3)*L.T
assert (P0*m.T).trace()==0 and m.T.trace()==s.Rational(37,243)
print('Exact trace obstruction', (P0*m.T).trace(), 2*m.T.trace())
assert set(m.U*m.v+3*s.ones(64,1))=={0,8}
assert list(m.U*m.v).count(5)==24

a=np.array(m.M,float)
Y=np.array(m.C*m.S,float)
T=np.array(m.T,float)
I=np.eye(21)
J=np.kron([[0,1],[1,0]],I)
H=np.eye(42)[:,[0,7,14]]@np.array([[0,2],[1,-1],[-1,-1]])/np.sqrt([2,6])
P=H@H.T
v,V=np.linalg.eigh(a)
levels=np.array([5/9,25/81,125/729,4/81,20/729,8/729])
blocks=np.argmin(abs(v[:,None]-levels),axis=1)
assert np.allclose(v,levels[blocks]) and list(np.bincount(blocks))==[3,3,1,6,6,2]
rows=[]
for signs in product([1,-1],repeat=6):
    d=(V*(np.sqrt(1-v**2)*np.array(signs)[blocks]))@V.T
    O=np.block([[T,Y@d@Y.T],[-d,T.T]])
    assert np.linalg.norm(O.T@O-np.eye(42))<1e-11
    assert np.linalg.norm(J@O@J-O.T)<1e-11
    G=average(O,P)
    w=np.linalg.eigvalsh(G)
    eta=w@w/2
    b,h=response(w,1)
    r=w/eta
    gap=(w@((r-1)**2/(1+r)))/8
    assert abs(.5-b-gap)<1e-11
    cov=np.linalg.inv(np.eye(42)+G/eta)
    assert abs(b-1+np.trace(P@cov)/2)<1e-10
    assert np.linalg.norm(O@cov@O.T-cov)<1e-10
    assert abs(np.trace(G@O))<1e-10 and abs(np.trace(O)-74/243)<1e-10
    label=''.join('+' if i==1 else '-' for i in signs)
    rows.append(dict(signs=label,rank=sum(w>1e-10),eta=eta,residual=np.linalg.norm(G@G-eta*G),
                     b1=b,gap=gap,Hparallel=h,wmin=min(w),wmax=max(w)))
    if label=='++++++':
        save('exchange_weights',[dict(index=i,weight=z) for i,z in enumerate(w)])
        # Independent finite power doubling check of Cesaro projection.
        A=P.copy()
        B=O.copy()
        for _ in range(23):
            A=(A+B.T@A@B)/2
            B=B@B
        print('Finite mean vs Schur Frobenius distance',np.linalg.norm(A-G))
        assert np.linalg.norm(A-G)<1e-3
assert all(abs(i['b1']-j['b1'])<1e-10 for i,j in zip(rows,rows[::-1]))
save('exchange',rows)
for row in [rows[0],max(rows,key=lambda t:t['b1']),min(rows,key=lambda t:t['b1'])]:
    print(row)
print('minimum residual',min(i['residual'] for i in rows))
# Fixed ordered adjacent reads, outgoing denominator at site k.
p,q,r0=s.symbols("p q r")
y=s.Matrix([p-q,r0-q,r0-p,q-p,q-r0,p-r0])
U=s.eye(6)[[2,5,4,1,0,3],:]
assert U**3==s.eye(6) and (U*y)[1]==-(U*y)[0]
y=y.subs({p:0,q:1,r0:1})
for k in range(6):
    seq=[]
    for n in range(4):
        z=U**n*y
        A,B=z[(k+1)%6]**2,z[k]**2
        seq.append(13+8*A/(A+B) if A+B else 'dark')
    assert seq==[[13,17,21,13],[21,13,17,21],[17,'dark',17,17],
                 [13,21,17,13],[21,17,13,21],[17,17,'dark',17]][k]
    print(k,seq)
x=s.symbols('x',positive=True)
f=13+8*x/(1+x)
assert s.simplify(x*s.diff(f,x)-(f-13)*(21-f)/8)==0
assert s.simplify(f+f.subs(x,1/x)-34)==0
assert s.limit((x*x/2-x+s.log(1+x))/x**3,x,0)==s.Rational(1,3)

