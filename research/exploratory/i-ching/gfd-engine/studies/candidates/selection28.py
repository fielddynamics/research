"""Leakage from paths outside the receiver in the history28 protocol.
Run from the v28 engine with PYTHONPATH=. and OPENBLAS_NUM_THREADS=1 python -B selection28.py
"""
import sys
# Run with PYTHONPATH pointing to the v28 engine.
import numpy as np
from read28 import pieces,build,Q
from scipy.sparse.linalg import expm_multiply
h=build(*pieces(),[1,2,-2,-1],5)/36
x,y=np.zeros((2,h.shape[0],21))
x[64:128]=Q
y[396:460]=Q
v=expm_multiply(-1j*h,x)
u=y@(y.T@v)
e=expm_multiply(-1j*h,np.c_[v-u,u],start=0,stop=21,num=22)[1:]
print("cell width rank smallest_sigma largest_sigma min_ratio")
for j in range(132,1321,132):
 for dim in [4,132]:
  a,b=[g.transpose(0,2,1).reshape(441,dim) for g in np.split(e[:,j-dim:j,:],2,axis=2)]
  l,s,r=np.linalg.svd(a,full_matrices=False)
  assert s[-1]>1e-8*s[0]
  inv=r.T.conj()/s
  left,g,right=np.linalg.svd(b@inv,full_matrices=False)
  d=inv@right[0].conj()
  ratio=np.linalg.norm(a@d)/np.linalg.norm(b@d)
  np.testing.assert_allclose(ratio,1/g[0],rtol=1e-9)
  print(j//132-1,dim,len(s),s[-1],s[0],ratio)
