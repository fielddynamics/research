"""All binary subsets with at most four edges cut, with no height constraint."""
from common import *
from itertools import product,combinations
from collections import Counter
from fractions import Fraction
import sympy as sp
def extend(states):
    out=Counter()
    # children interiors contribute nonnegative disjoint costs
    def descend(path,cost,num):
        if len(path)==4:
            n,mask,c=zip(*path)
            occ=sum(m&(1<<i) for i,m in enumerate(mask))
            out[sum(n),occ,cost]+=num
            return
        i=len(path)
        for (n,mask,c),mult in states.items():
            if cost+c>4:continue
            v=cost+c+sum(((mask>>j)^(p[1]>>i))&1 for j,p in enumerate(path))
            if v<=4:descend(path+[(n,mask,c)],v,num*mult)
    descend([],0,1)
    return out
counts=Counter({(0,0,0):1,(1,15,0):1})
vals=[]
for d in range(1,5):
    counts=extend(counts)
    N=4**d
    bins=Counter()
    for (m,mask,c),count in counts.items():
        if 0<m<N:bins[m,c]+=count
    for (m,c),count in sorted(bins.items()):
        vals.append(dict(depth=d,filled=m,edges=c,ways=count,ratio=str(Fraction(c*N,m*(N-m)))))
    if d>=2:
        optimal=[(m,c,count) for (m,c),count in sorted(bins.items()) if c*N**2<=16*m*(N-m)]
        print('all minimizers',d,optimal)
        assert optimal==[(N//4,3,4),(N//2,4,6),(3*N//4,3,4)]
save('03-transport/all_small_cuts.csv',vals)
# Exact effective resistance, equipotential base at 1 and grounded tip.
free=list(map(int,np.flatnonzero((layer>0)&(layer<7))))
B=sp.Matrix(L.astype(int))
v=sp.Matrix((layer==0).astype(int))
p=B.extract(free,free).inv()*(-B*v).extract(free,[0])
for i,idx in enumerate(free):v[idx]=p[i]
R=1/(v.T*B*v)[0]
assert R==sp.Rational(77,54)
regions=[]
for j in range(7):
    energy=sum(((v[int(i)]-v[int(k)])*R)**2 for i,k in zip(a,b) if (layer[i]<=j)!=(layer[k]<=j))
    regions.append(energy/R)
print('resistance',R,'interfacial shares',regions)
assert regions[3]==regions[5]==regions[6]==sp.Rational(18,77)
print('within layers',1-sum(regions))
