from tree21 import *
from reference.gfd64.model import grid
h,p=operator(2)
z=np.load('../scratch/emit/z.npy',mmap_mode='r')
mask=np.array([bool(w.bit_count()%2) for w in range(16)])
for s in [0,1,3]:
 H=h[block(s),block(s)].toarray()
 ii,jj=np.where(np.triu(H,1)!=0)
 x=z[:,s]
 d=abs(2*H[ii,jj,None]*(x[:,ii].conj()*x[:,jj]).imag/6)
 o=d[...,mask].min(axis=-1)
 e=d[...,~mask].max(axis=-1)
 ix=np.argsort((o-e).max(axis=0))[::-1]
 print('site',s,'positive gaps',np.sum((o-e).max(axis=0)>1e-9))
 for k in ix[:8]:
  t=np.argmax((o-e)[:,k])
  print(k,ii[k],jj[k],grid[ii[k]%64],grid[jj[k]%64],t/20, *(round(y,8) for y in [o[t,k],e[t,k],e[:,k].max()]), (o[:,k]>e[:,k]+1e-7).sum())
