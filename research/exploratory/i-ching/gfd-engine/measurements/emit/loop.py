from tree21 import *
def stats(z):
 x=z[:,0]
 v=x[:,[1,107,20,126]]
 e=v.conj()*np.roll(v,-1,axis=1)
 J=4*e.imag/6
 m=np.sign(J).sum(axis=1)
 net=J.sum(axis=1)
 w=np.angle(e).sum(axis=1)/(2*np.pi)
 mask=np.array([bool(w.bit_count()%2) for w in range(16)])
 whole=(abs(m)==4)&(abs(J).min(axis=1)>1.e-10)
 print('all odd directed times',np.where(whole[:,mask].all(axis=1))[0]/20, 'maxmin edge',np.max(np.min(abs(J[:,:,mask]),axis=(1,2))*whole[:,mask].all(axis=1)))
 for t in [163,165]:
  print(t,net[t].round(6),whole[t].sum(), w[t,[1,7]], J[t,:,[1,7]])
 print('best net min > .0001 for all odd',np.where((abs(net[:,mask])>.0001).all(axis=1))[0].size)
for file in ['native','large','offset']:
 print(file)
 stats(np.load('/tmp/receiver22/'+file+'.npz')['z'])
