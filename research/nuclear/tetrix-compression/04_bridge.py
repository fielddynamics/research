"""Separate the Stage VII core fraction from the first-layer dissipation fraction."""
from common import *
from reference import stage_vii as rotor
from fractions import Fraction as F
import sympy as sp
from scipy.sparse.linalg import spsolve
from scipy.sparse.csgraph import laplacian
X=sp.Matrix([5,15,-4])
M=sp.Matrix([[-2,sp.Rational(1,2),-2],[-sp.Rational(1,2),1,-1],[-5,-1,-sp.Rational(89,10)]])
metric=sp.Matrix([[3,-1,0],[-1,3,0],[0,0,1]])
assert M*X==sp.Rational(11,10)*X
assert X[2]**2/(X.T*metric*X)[0]==sp.Rational(2,77)
assert np.isclose(rotor.branch(1)['core'],2/77)
checks=[]
r=F(0)
for d in range(1,7):
    pair=F(3,2)**(d-1)-1
    r=r/3+F(1,3)+F(2,3)*pair
    Gd=graph(d)
    base=(digits(d)!=0).all(axis=1)
    mask=~base;mask[0]=False
    K=laplacian(Gd).tocsr()
    v=base.astype(float)
    v[mask]=spsolve(K[mask][:,mask],-(K@v)[mask])
    assert np.isclose(1/(v@(K@v)),float(r))
    u=np.zeros(len(v));u[0]=1;u[-1]=-1
    assert np.isclose(spsolve(K[1:,1:],u[1:])[-1]*-1,float(F(3,2)**d-1))
    first=F(1,3**d)/r
    assert np.isclose((K@v)[base].sum()*float(r),1)
    assert np.allclose((K@v)[base]*float(r),1/3**d)
    checks.append(dict(depth=d,R=str(r),first_fraction=str(first),core_at_unit_drive='2/77',equal=first==F(2,77)))
save('04-resonance/bridge.csv',checks)
assert [s['depth'] for s in checks if s['equal']]==[3]
for g in [.9,1,1.1]:
    print('drive, core',g,rotor.branch(g)['core'])
# Changing only base contact resistance from one to two
# adds 1/27 in series, leaving current sharing symmetric.
assert (F(2,27)/(F(77,54)+F(1,27)))==F(4,79)
