from common import *
from itertools import product,combinations
from functools import lru_cache
import math
@lru_cache(None)
def cuts(d,t):
    # Each key is number selected and mask of occupied tips. Count extrema and
    # multiplicities without selecting a privileged permutation within a layer.
    if d==0:
        return {(n,n*15):(0,0,1) for n in [0,1] if (n or t<=0) and (not n or t>=0)}
    kids=[cuts(d-1,t-(2**(d-1) if i==0 else 0)) for i in range(4)]
    out={}
    for labels in product(*kids):
        n,mask=zip(*labels)
        key=sum(n),sum(m&(1<<i) for i,m in enumerate(mask))
        cross=sum(((mask[i]>>j)^(mask[j]>>i))&1 for i,j in combinations(range(4),2))
        vals=[kid[l] for kid,l in zip(kids,labels)]
        lo,hi,num=out.get(key,(999,-1,0))
        out[key]=(min(lo,cross+sum(r[0] for r in vals)),max(hi,cross+sum(r[1] for r in vals)),num+math.prod(r[2] for r in vals))
    return out
rows=[]
for m in range(1,64):
    t=int(np.sort(layer)[m-1])
    valid=[r for key,r in cuts(3,t).items() if key[0]==m]
    count=sum(r[2] for r in valid)
    assert count==math.comb(int(sum(layer==t)),m-int(sum(layer<t)))
    rows.append(dict(centers=m,slots=4*m,arrangements=count,minimum=min(r[0] for r in valid),
          maximum=max(r[1] for r in valid),normalized_min=min(r[0] for r in valid)*(1/m+1/(64-m))))
save('03-transport/discrete.csv',rows)
print('Best balanced cut',min(rows,key=lambda r:r['normalized_min']))
print('Cuts of size three',[r['slots'] for r in rows if r['minimum']==3])
# Short all base sites together at unit potential, ground the tip. Scale to unit total flux.
def solve(c):
    B=np.eye(64)[a]-np.eye(64)[b]
    Y=B.T@(c[:,None]*B)
    v=(layer==0).astype(float)
    f=(layer>0)&(layer<7)
    v[f]=np.linalg.solve(Y[np.ix_(f,f)],-(Y@v)[f])
    R=1/(v@Y@v)
    current=c*(B@v)*R
    assert max(abs((Y@v)[f]))<1e-9
    return R,current
def resistance(q):
    return solve((1-q[a])*(1-q[b]))
unit,I=solve(np.ones(len(a)))
state=np.load('02-packing/state.npz')['base']
rows=[]
for t in range(7):
    s=layer<=t
    mask=s[a]!=s[b]
    assert np.abs(I@(s[a]*1.-s[b]*1.)-1)<1e-9
    m=int(s.sum()); cut=int(mask.sum())
    assert rows==[] or rows[-1]['slots']<4*m
    rows.append(dict(slots=4*m,edges=cut,clamped_resistance=1/cut,normalized=cut*(1/m+1/(64-m)),
                   interface_power=I[mask]@I[mask],fraction=I[mask]@I[mask]/unit))
save('03-transport/boundaries.csv',rows)
assert np.allclose(sum(I*I),unit)
print('Shorted base to tip',unit)
# Grounded access to the tip from each center plus instantaneous filled-to-empty cuts.
pinv=np.linalg.pinv(L,hermitian=True)
R=np.diag(pinv)+pinv[0,0]-2*pinv[:,0]
save('03-transport/tip.csv',[dict(address=''.join(map(str,w)),layer=x+1,resistance=y) for w,x,y in zip(words,layer,R)])
rows=[]
for A,q in enumerate(state):
    r,current=resistance(q)
    cross=(low[a]!=low[b])
    rows.append(dict(A=A,unit_R=unit,vacancy_R=r,gate_fraction=0.,
        mobility=float(1/r)))
    rows[-1]['gate_fraction']=np.sum((current[cross]**2)/((1-q[a[cross]])*(1-q[b[cross]])))/r
save('03-transport/flow.csv',rows)
assert min(np.diff([r['vacancy_R'] for r in rows]))>=-1e-10
