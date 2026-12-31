from chiral_test import *
for n,v in [('plus',x),('mixed',np.sqrt(alpha)*g+np.sqrt(1-alpha)*x),('minus',x.conj()),('standing',Y[:,i])]:
 for cut,contact in [('full',1),('full',0),('no bypass',1)]:
    y=simulate(n,v,cut,contact)
    print('axial range', np.min(y[:,4]),np.max(y[:,4]))
    for cols in [[1,4,2],[1,4,2,16,17],[1,4,2,14,15],[1,4,2,14,15,16,17,18,19]]:
        m=y[:,cols].min(axis=1)
        print(cols,sum(m>1e-8),sum(y[:,cols].max(axis=1)<-1e-8),y[m.argmax(),0],max(m))
    if n=='plus' and contact:print(y[m.argmax()])
