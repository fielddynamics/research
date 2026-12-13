"""Verify the Walsh pairing and time spectrum on the 15-site core graph."""
import sympy as s
import numpy as np
from scipy.linalg import eigh
from itertools import product
xyz=list(product((1,-1), repeat=3))
axes=[tuple(q*i for i in unit) for unit in [(1,0,0),(0,1,0),(0,0,1)] for q in [1,-1]]
P=s.Matrix(xyz)
F=s.Matrix(axes)
parity=s.diag(*[x*y*z for x,y,z in xyz])
W=s.ones(8,1).row_join(P).row_join(parity*P).row_join(parity*s.ones(8,1))
assert W.T*W==8*s.eye(8)
# Each corner is joined to the three face vertices with matching signs.
M=s.Matrix(6,8,lambda i,j:int(F.row(i).dot(P.row(j))==1))
assert M*P==4*F and M*parity*P==s.zeros(6,3)
assert M.T*F==P
g,eps,h,xi=s.symbols('g eps h xi',real=True)
H=s.diag(0,*([eps]*14))
for i in range(1,15):
    H[0,i]=H[i,0]=1 if i<7 else (2 if parity[i-7,i-7]==1 else 3)
for j in range(6):
    for k in range(6):
        if F.row(j).dot(F.row(k))==0:
            H[1+j,1+k]=h
H[1:7,7:]=g*M
H[7:,1:7]=g*M.T
odd=s.zeros(7,3).col_join(P)/s.sqrt(8)
even=s.zeros(7,3).col_join(parity*P)/s.sqrt(8)
core=s.zeros(1,3).col_join(F).col_join(s.zeros(8,3))/s.sqrt(2)
V=even.row_join(odd).row_join(core)
K=s.Matrix([[eps,0,0],[0,eps,2*g],[0,2*g,eps]])
assert V.T*V==s.eye(9)
assert s.simplify(H*V-V*s.kronecker_product(K,s.eye(3)))==s.zeros(15,9)
# Frequency response from an A-only source (empty core) to its antipodal B mode.
A=s.Matrix([1,1,0])/s.sqrt(2)
B=s.Matrix([1,-1,0])/s.sqrt(2)
G=(B.T*((xi+eps)*s.eye(3)-K).inv()*A)[0]
assert s.simplify(G+2*g**2/(xi*(xi**2-4*g**2)))==0
print("Matched B-from-A resolvent, xi = omega - eps:",s.apart(G,xi))
# Independent numerical spectrum, using exp(-i omega t) convention.
Hn=np.array(H.subs({eps:0,g:1,h:s.Rational(1,2)}),float)
values,vectors=eigh(Hn)
N=256
t=np.arange(N)*np.pi/N
frequency=np.fft.fftfreq(N,d=1/N)*2
for name,kappa,expected in [('prepared',1,{0:0.5,2:-0.5}),('empty core',0,{0:0.5,2:-0.25,-2:-0.25})]:
    worst=0
    for k in range(3):
        initial=np.array(even[:,k]+odd[:,k]+kappa*core[:,k],float).ravel()/np.sqrt(2)
        wave=vectors@((vectors.T@initial)[:,None]*np.exp(-1j*np.outer(values,t)))
        corners=np.array(W.T,float)@wave[7:]/np.sqrt(8)
        a=(corners[4:7]+corners[1:4])/np.sqrt(2)
        b=(corners[4:7]-corners[1:4])/np.sqrt(2)
        target=np.zeros_like(b)
        for freq,weight in expected.items():
            target[k,frequency==freq]=weight
        worst=max(worst,np.max(abs(np.fft.ifft(b,axis=1)-target)),np.max(abs(a+b-np.eye(3)[:,k,None])))
        assert np.max(abs(wave[0]))<1.e-12
        assert abs(b[k,N//2]-1)<1.e-12
        if kappa:
            assert abs(b[k,N//4]-(1+1j)/2)<1.e-12
            assert abs(a[k,N//4]-(1-1j)/2)<1.e-12
        assert worst<1.e-12
    print(name, expected, "maximum error",worst)
print("All checks passed")
