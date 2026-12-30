import numpy as np, sympy as sp
from reference.gfd64.model import *
X=chi[:,None]*(f[:,None]==np.arange(4))
he=surface(1)
V=sp.Matrix(he-5*np.eye(64,dtype=int)).nullspace()
V=sp.Matrix.hstack(*V)
P=V*(V.T*V).inv()*V.T
Y=np.array(48*P*X,int)
print('rank',V.shape,'values Y range',sorted(set(Y.flat)))
print(X.T@Y, Y.T@Y)
for n,i in enumerate(grid):
 if np.any(Y[n,:]):print(i,chi[n],Y[n,:])
print('native currents')
for face in range(4):
 ii=np.array([4,6,3,9,8,11,1,14,12,13,2,7])^(21*face)
 jj=np.roll(ii,-1)
 R=np.zeros_like(he);R[ii,jj]=-2*(L+B)[ii,jj]; R-=R.T.copy()
 print(Y.T@R@Y)
print('visibility')
print(np.linalg.norm(Y.reshape(16,4,4).sum(1)),np.linalg.norm(Y[contacts].sum(1)))
