"""Temporal transfer using 2016 inputs only. Positive binding convention."""
import csv
from pathlib import Path
import sys
from itertools import product
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'test-86-three-neighbor'))
import gate as g

def read(path):
    with path.open() as f:
        return {(int(r['Z']),int(r['N'])):float(r['mass_excess_keV'])/1000
                for r in csv.DictReader(f)}

old=read(here/'ame2016.csv')
new=read(here.parent/'data/ame2020_mass_excess.csv')
train=sorted(k for k in old if min(k)>=2 and sum(k)>=16)
targets=sorted(set(new)-set(old))
assert len(targets)==74 and all(min(k)>=2 for k in targets)
def binding(d,k):
    z,n=k
    return z*old[1,0]+n*old[0,1]-d[k] # hold free reference fixed
def B(keys,d):
    return np.array([binding(d,k) for k in keys])
def load(z,n,kind):
    def dist(p):
        j=np.maximum(1,np.searchsorted(g.EDGES,p))
        return np.minimum(p-g.EDGES[j-1],g.EDGES[j]-p)
    def H(p,q):
        u,v=[(dist(t) if kind=='distance' else g.occupancy(t)) for t in [p,q]]
        return u*v/np.where(u+v==0,1,u+v)
    return sum(H((z+i)//2,(n+j)//2) for i,j in product([0,1],repeat=2))/4
def features(keys,kind):
    z,n=np.array(keys).T
    a=z+n
    cols=[a,a**(2/3),z*(z-1)*a**(-1/3),(n-z)**2/a,(1-z%2-n%2)/np.sqrt(a)]
    if kind!='drop':
        shape=kind.split('_')[0]
        if kind.endswith('_separate') or kind.endswith('_full'):
            for species in (z,n):
                total=0
                for i in [0,1]:
                    p=(species+i)//2
                    j=np.maximum(1,np.searchsorted(g.EDGES,p))
                    t=np.minimum(p-g.EDGES[j-1],g.EDGES[j]-p)
                    total=total+(t if shape=='distance' else g.occupancy(p))
                cols.append(total/2)
        if not kind.endswith('_separate'):cols.append(load(z,n,shape))
    return np.column_stack(cols)
def report(tag,e):
    print(tag,len(e),'MAE %.6f RMSE %.6f bias %+.6f'%(np.mean(abs(e)),np.sqrt(np.mean(e**2)),np.mean(e)))

print('2016 training masses A>=16 Z,N>=2:',len(train),'2020 newly unmarked targets:',len(targets))
print('Global zero neighboring masses, 2016 least squares. S2n uses two predictions.')
actual=B(targets,new)
sn=[i for i,(z,n) in enumerate(targets) if (z,n-2) in new]
before=[(targets[i][0],targets[i][1]-2) for i in sn]
diff=actual[sn]-B(before,new)
records=[dict(Z=z,N=n,A=z+n,B2020=actual[i]) for i,(z,n) in enumerate(targets)]
matched=[i for i,k in enumerate(targets) if any(all(pt in old for pt in square_pts)
    for di,dj in product((2,-2),repeat=2)
    for z,n in [k] for square_pts in [[(z-di,n),(z,n-dj),(z-di,n-dj)]])]
for name in ['drop','parabolic','distance','parabolic_separate','parabolic_full','distance_separate','distance_full']:
    X=features(train,name)
    coeff,_,rank,_=np.linalg.lstsq(X,B(train,old),rcond=None)
    assert rank==X.shape[1]
    def pred(keys):return features(keys,name)@coeff
    f=pred(targets)
    s2=f[sn]-pred(before)
    report('B '+name,f-actual)
    report('B matched '+name,(f-actual)[matched])
    report('B A>=16 '+name,(f-actual)[np.array([sum(k)>=16 for k in targets])])
    report('S2n '+name,s2-diff)
    for row,val in zip(records,f):row[name]=val
    for i,val,y in zip(sn,s2,diff):
        records[i]['S2n_2020']=y
        records[i]['S2n_'+name]=val

# Train the Test 86 mixed terms on all eligible older squares only.
def square(k,i=2,j=2):
    z,n=k
    return [k,(z-i,n),(z,n-j),(z-i,n-j)]
blocks=[square(k) for k in train if all(t in old for t in square(k))]
def geom(cells):
    z,n=np.array(cells).transpose(2,0,1)
    a=z+n
    sym=(-(n-z)**2/a)@g.SIGNS
    wig=-abs(n-z)@g.SIGNS
    return np.column_stack([sym,wig]),{name:(load(z,n,name)@g.SIGNS) for name in ['parabolic','distance']}
base,loads=geom(blocks)
y=np.array([B(k,old)@g.SIGNS for k in blocks])
a=g.lad(base,y)
beta={key:g.lad(v[:,None],y-base@a)[0] for key,v in loads.items()}
print('2016 mixed-difference training squares',len(blocks),'base',a,'sharing',beta)
for sides in [2,1,0]:
    # Zero denotes the usual step-two square with either sign on each axis.
    directions=[(2,2),(2,-2),(-2,2),(-2,-2)] if sides==0 else [(sides,sides)]
    group=[]
    for idx,k in enumerate(targets):
        for i,j in directions:
            t=square(k,i,j)
            if all(pt in old for pt in t[1:]):
                group.append((idx,t))
                break
    if not group:continue
    idx,cells=zip(*group)
    if sides==0:assert matched==list(idx)
    lhs,v=geom(cells)
    neighbor=np.array([B(t[1:],old)@(-g.SIGNS[1:]) for t in cells])
    print('Three older neighbors,',str(sides) if sides else 'oriented 2')
    for name,f in [('uncorrected',neighbor),('symmetry_wigner',neighbor+lhs@a)]+[
            (key,neighbor+lhs@a+v[key]*beta[key]) for key in loads]:
        report(name,f-actual[list(idx)])
        keep=np.array([sum(targets[k])>=16 for k in idx])
        if sides==0:report(name+" A>=16",(f-actual[list(idx)])[keep])
        for ii,p,pts in zip(idx,f,cells):
            records[ii]['local_'+str(sides)+'_'+name]=p
            records[ii]['inputs_'+str(sides)]=str(pts[1:])
# Matched comparison with one anchor. Predict the separation energy from the
# fitted surface, then add the 2016 value of one neighbor from the same square.
for name in ['drop','parabolic','distance']:
    X=features(train,name)
    coeff=np.linalg.lstsq(X,B(train,old),rcond=None)[0]
    anchors=[pts[2] for pts in cells]
    assert list(idx)==matched and all(k in old for k in anchors)
    direct=np.array([records[i][name] for i in idx])
    anchored=direct-features(anchors,name)@coeff+B(anchors,old)
    report('One neutron-axis anchor '+name,anchored-actual[matched])
    for i,t in zip(matched,anchored):records[i]['one_'+name]=t
with (here/'forecasts.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for row in records for k in row)),lineterminator='\n')
    w.writeheader()
    w.writerows(records)
