from tree21 import *
h,p=operator(2)
M=h[:132,:132].toarray()
a=np.array([1,20]);b=np.array([107,126])
print(M[np.ix_(a,b)],M[np.ix_(np.r_[a,b],np.arange(128,132))])
mask=np.array([bool(w.bit_count()%2) for w in range(16)])
for file in ['native','large','offset']:
 z=np.load('/tmp/receiver22/'+file+'.npz')['z']
 print(file,z.shape)
 x=z[:,0]
 J=-2*M[np.ix_(a,b)][None,:,:,None]*(x[:,a,None].conj()*x[:,None,b]).imag/6
 for s in [1,-1]:
  for r in [1,-1]:
   y=J[:,0,0]+s*J[:,1,0]+r*J[:,0,1]+s*r*J[:,1,1]
   l=abs(y[:,mask]).min(axis=1)
   e=abs(y[:,~mask]).max(axis=1)
   k=np.argmax(l-e)
   print(s,r, 'max,even max,t,final',l[k],e.max(),k/20,l[-1], 'w1,7', y[k,[1,7]])
