from tree21 import *
from reference.gfd64.model import f,c,u,contacts
t,z=run(words=range(16))
h,p=operator(2)
np.save('../scratch/emit/z.npy',z)
mask=np.array([bool(w.bit_count()%2) for w in range(16)])
def show(k,d):
 d=abs(d)
 o=d[...,mask].min(axis=-1)
 e=d[...,~mask].max(axis=-1)
 print(k,'max gap',np.max(o-e),'argmax',np.unravel_index((o-e).argmax(),e.shape),'max even',e.max(),'t12 min',o[-1].max(),'min score',o.min())
for j in (1,2,3,4):
 m=np.where(np.tile((np.maximum.reduce([f,c,u])<2) if j<3 else (np.minimum.reduce([f,c,u])>=2),2))[0]
 x=z[:,j,m]
 y=np.einsum('jk,tkw->tjw',h[block(j),:132].toarray()[m],z[:,0])
 if j%2==1:
  a,b=x,y
 else:
  for k,l,r in [('drive',b,y),('arrive',a,x)]:
   d=(np.linalg.norm(l,axis=1)-np.linalg.norm(r,axis=1))/np.sqrt(6)
   show(str(j)+k,d)
   print(d[-1])
  show('flux',2*(np.sum(a.conj()*b-x.conj()*y,axis=1)).imag/6)
for s in (0,1):
 i,j=np.triu_indices(132,1)
 H=h[block(s),block(s)].toarray()
 ii,jj=np.where(np.triu(H,1)!=0)
 x=z[:,s]
 for k,d in [('current',(x[:,ii].conj()*x[:,jj]).imag),('radius',np.linalg.norm(x[:,np.r_[contacts,contacts+64]],axis=2))]:
  show(k,d)
