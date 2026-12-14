"""Secondary controls. The alternate stencils are never used to fit coefficients."""
import gate_test as g
import numpy as np
from itertools import product
from math import sqrt
import csv
def input_data():
    m={(int(t['Z']),int(t['N'])):float(t['mass_excess_keV'])/1000 for t in g.read('ame2020_mass_excess')}
    B={(z,n):z*m[1,0]+n*m[0,1]-m[z,n] for z,n in m if z>0}
    rows=g.read('bench86')
    steps=[(i,j) for i,j in product(range(5),repeat=2) if 0<i+j<=4]
    pairs=[(a,b) for a,b in product(steps,repeat=2) if a[0]*b[1]>a[1]*b[0]]
    pairs.sort(key=lambda ab:(sum(map(sum,ab)),sum(x*x for p in ab for x in p),ab))
    order=[((2,0),(0,2)),((1,0),(0,1))]+pairs
    cells=[]
    for row in rows:
        z,n=int(row['Z']),int(row['N'])
        for (i,j),(u,v) in order:
            a=[(z,n),(z-i,n-j),(z-u,n-v),(z-i-u,n-j-v)]
            if all(t in B for t in a):
                cells.append(a);break
    z,n=np.array(cells).transpose(2,0,1)
    b=np.array([[B[p] for p in c] for c in cells])
    return rows,z,n,b

def frac(p):
    j=np.maximum(1,np.searchsorted(g.edges,p))
    L=g.edges[j]-g.edges[j-1]
    return L,(p-g.edges[j-1])/L

def lad_slope(x,y):
    use=abs(x)>1.e-12
    w=abs(x[use]);v=y[use]/x[use]
    i=np.argsort(v)
    return v[i[np.searchsorted(np.cumsum(w[i]),w.sum()/2)]]
rows,z,n,b=input_data()
Z=z[:,0];N=n[:,0]
main=np.array([r['stencil']=='h2' for r in rows])
even=main&(Z%2==0)&(N%2==0)
sig=np.array([1,-1,-1,1])
sym=(-23.29*(z-n)**2/(z+n))@sig
wig=-abs(z-n)@sig
rest=b@sig-sym
base=np.array([float(r['basic_shell']) for r in rows])-b[:,0]
fits={int(t['Z_lo']):t for t in g.read('fits') if t['baseline']=='basic' and t['model']=='shell'}
