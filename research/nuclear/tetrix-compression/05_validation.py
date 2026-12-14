"""Paired resampling by whole axis bands and leave-band-out reconstructions for named nuclei."""
from common import *
import sys
from itertools import product
sys.path.insert(0,str(ROOT/'reference/studies/tetrix-voids/masses'))
from benchmark import g,inp,masks,measure,shared,transfer,sig
def read(f):
    with open(f) as s:return list(csv.DictReader(s))
details=read('05-masses/errors256.csv')
stats=read('05-masses/scores.csv')
rows=[]
for split,axis in [('proton','Z'),('neutron','N'),('later','Z')]:
    rec=[r for r in details if r['split']==split]
    ids=np.array([int(t[axis])//10 for t in rec])
    ix=np.unique(ids)
    counts=np.array([np.sum(ids==k) for k in ix])
    draws=np.random.default_rng(21064).integers(0,len(ix),(20000,len(ix)))
    for k in list(rec[0])[7:]:
        base=np.array([abs(float(r['completed'])) for r in rec])
        err=np.array([abs(float(r[k])) for r in rec])
        v=1000*(base-err)
        sums=np.array([v[ids==a].sum() for a in ix])
        lo,hi=np.percentile(sums[draws].sum(axis=1)/counts[draws].sum(axis=1),[2.5,97.5])
        rows.append(dict(split=split,model=k,n=len(ids),mae=err.mean(),gain_keV=v.mean(),wins=sum(v>1e-6),
              bands=len(ix),bands_won=sum(sums>0),low_keV=lo,high_keV=hi))
save('05-masses/paired.csv',rows)
for cap in [255,256]:
    data=read('05-masses/errors%d.csv'%cap)
    for t in [t for t in stats if int(t['cap'])==cap]:
        v=[abs(float(r[t['model']])) for r in data if t['split']==r['split'] and
            {'all':True,'through192':int(r['A'])<=192,'center192':int(r['A'])==194,'window':186<=int(r['A'])<=202}[t['sample']]]
        assert len(v)==int(t['n']) and abs(np.mean(v)-float(t['mae']))<1e-11
# Secondary, targeted comparisons. For these 11 names use h=2 and permit
# reversal in either axis if a backward neighbor is missing.
m={(int(r['Z']),int(r['N'])):float(r['mass_excess_keV'])/1000 for r in g.read('ame2020_mass_excess')}
B={p:p[0]*m[1,0]+p[1]*m[0,1]-value for p,value in m.items()}
held=inp.main&((inp.z+inp.n).max(axis=1)<=256)
W={key:np.array([float(r['work']) for r in read('04-resonance/summary.csv') if r['model']==key]) for key in ('base','reverse')}
F=np.full((93,93),np.nan)
for r in read('reference/studies/tetrix-origin/stage_surfaces.csv'):
    i,j=int(r['p']),int(r['n'])
    F[i,j]=F[j,i]=float(r['prefix_contacts_equal'])
targets=[]
for (Z,A0),name in zip([(2,4),(4,8),(6,12),(8,16),(20,40),(28,56),(30,64),(50,132),(76,192),(78,192),(82,208)],read('05-masses/targets.csv')):
    N=A0-Z
    choices=[[(Z,N),(Z-i,N),(Z,N-j),(Z-i,N-j)] for i,j in product([2,-2],repeat=2)]
    p=next((c for c in choices if all(t in B and min(t)>0 for t in c)),None)
    if p is None:
        targets.append(dict(nuclide=name['nuclide'],B=B[Z,N],neighbors='',in_primary=bool(name['D']),completed='',work_species='',reverse_species='',envelope=''))
        continue
    lo,hi=min(a for a,b in p),max(a for a,b in p)
    tr=held&~np.any((inp.z>=min(lo,Z//10*10-4))&(inp.z<=max(hi,Z//10*10+9)),axis=1)
    assert set(inp.z[tr].flat).isdisjoint(a for a,b in p)
    z=np.vstack([inp.z[tr],[a for a,b in p]])
    n=np.vstack([inp.n[tr],[b for a,b in p]])
    A=z+n
    y=np.vstack([inp.b[tr],[B[t] for t in p]])@sig
    bulk=np.column_stack([(-(n-z)**2/A)@sig,(-abs(n-z))@sig])
    r=y-bulk@g.fit(bulk[:-1],y[:-1])
    x=A/256
    cases={'completed':measure(z,n,F),'work_species':(W['base'][A]*((n-z)/A)**2)@sig,'reverse_species':(W['reverse'][A]*((n-z)/A)**2)@sig,'envelope':((x*(1-x))**2*((n-z)/A)**2)@sig}
    row=dict(nuclide=name['nuclide'],B=B[Z,N],neighbors=' '.join(str(a)+','+str(b) for a,b in p[1:]),in_primary=bool(name['D']))
    for label,f in cases.items():
        X=np.column_stack([measure(z,n,shared()),(z*n/4)@sig,f])
        X/=np.max(abs(X[:-1]),axis=0)
        row[label]=X[-1]@g.fit(X[:-1],r[:-1])-r[-1]
    targets.append(row)
save('05-masses/named_errors.csv',targets)
later=[t for t in details if t['split']=='later']
rows=[]
for name in list(later[0])[7:]:
    v=np.array([abs(float(r[name])) for r in later])
    scores=(v.sum()-v)/(len(v)-1)
    rows.append(dict(model=name,mae=v.mean(),best_leave_one_out=min(scores),worst_leave_one_out=max(scores),without_O11=np.mean([abs(float(t[name])) for t in later if t['nuclide']!='O11'])))
save('05-masses/influence.csv',rows)
