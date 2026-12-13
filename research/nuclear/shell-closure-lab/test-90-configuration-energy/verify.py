"""Compare the same inventory and allowed transfers on the 83-element archive."""
from pathlib import Path
from collections import defaultdict
import sys,csv
import numpy as np
from scipy.constants import physical_constants
ev=physical_constants['Hartree energy in eV'][0]
here=Path(__file__).resolve().parent
rad=here.parent/'test-89-radial-promotion'
sys.path.insert(0,str(here.parents[2]/'electron-configurations'))
import promotion_rule_check as ref

def tier(k,C):
    return 1 if k in (0,C//2,C) else 99
def read(name):
    vals=defaultdict(list)
    with (rad/(name+'.csv')).open() as f:
        for r in csv.DictReader(f):
            z=int(r['Z'])
            assert int(r['candidate'])==len(vals[z])
            assert int(r['grid'])==(2400 if name=='fine' else 1200)
            assert int(r['rel'])==int(name!='nonrel') and r['xc']=='PBE'
            vals[z].append((ref.g.parse_config_string(r['config']),float(r['E_hartree'])))
    return vals
energies={key:read(key) for key in ['nonrel','pbe','fine']}
items=[]
rows=[]
for z in range(1,84):
    base=ref.g.fill_madelung(z)
    moves=list(ref.candidates(base,False,2))
    configs=[base]+[ref.clean(candidate[0]) for candidate in moves]
    obs=ref.clean(ref.g.parse_config_string(ref.g.KNOWN_CONFIGS_RAW[z]))
    assert obs in configs
    gain=np.array([False]+[tier(after,cap)<tier(before,cap) for _,_,before,after,cap in moves])
    gaps={}
    for key,group in energies.items():
        if moves:
            assert [r[0] for r in group[z]]==configs
            v=np.array([r[1] for r in group[z]])
            gaps[key]=(v-v[0])*ev
        else:
            assert not group[z]
            gaps[key]=np.zeros(1)
    for j,cfg in enumerate(configs):
        assert sum(cfg.values())==z
        assert all(0<v<=2*(2*l+1) for (n,l),v in cfg.items())
        rows.append(dict(Z=z,element=ref.SYM[z],candidate=j,configuration=ref.g.config_to_string(cfg),
                         observed=int(obs==cfg),landmark_gain=int(gain[j]),
                         **{key+'_eV':round(gaps[key][j],8) for key in gaps}))
    p=4 if z<=36 else 5 if z<=54 else 6
    items.append((z,p,configs.index(obs),configs.index(ref.predict(z,False,tier,1)),
                  gaps,gain))

def choice(row,u,v,model='fine'):
    _,_,_,_,gaps,gain=row
    return int(np.argmin(gaps[model]+u*(np.arange(len(gain))>0)-v*gain))
def fit(train,hybrid):
    # 0..4 eV in 0.05 eV increments. At ties prefer smallest total penalty then no bonus.
    steps=np.round(np.arange(81)*.05,3)
    U,V=np.meshgrid(steps,steps if hybrid else [0.])
    loss=np.zeros_like(U)
    for r in train:
        gain=r[5]
        vals=r[4]['fine']+U[:,:,None]*(np.arange(len(gain))>0)-V[:,:,None]*gain
        loss+=np.argmin(vals,axis=-1)!=r[2]
    i=np.lexsort((V.ravel(),(U+V).round(5).ravel(),loss.ravel()))[0]
    return U.flat[i],V.flat[i]
pred=[]
for band in [4,5,6]:
    train=[r for r in items if r[1]!=band and len(r[5])>1]
    u,_=fit(train,False)
    uu,v=fit(train,True)
    print('Held out period',band,'move penalty',u,'hybrid move and bonus',uu,v)
    for r in items:
        z,p,true,rule,gaps,gain=r
        if p!=band:continue
        pred.append(dict(Z=z,element=ref.SYM[z],n_choices=len(gain),observed=true,madelung=0,
                         tier_one=rule,nonrel=choice(r,0,0,'nonrel'),radial=choice(r,0,0),
                         veto=int(rule if gaps['fine'][rule]<0 else 0),
                         penalty=choice(r,u,0),hybrid=choice(r,uu,v)))
assert len(pred)==83
assert all(choice(r,0,0,'pbe')==choice(r,0,0) for r in items)
print('Nontrivial candidate sets',sum(r['n_choices']>1 for r in pred))
for k in list(pred[0])[4:]:
    wrong=[r['element'] for r in pred if r[k]!=r['observed']]
    print(k,83-len(wrong),'of 83; wrong:',*wrong)
for fn,records in [('candidates.csv',rows),('choices.csv',pred)]:
    with (here/fn).open('w') as out:
        writer=csv.DictWriter(out,fieldnames=list(records[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)

# Necessary conditions for the correct winner against its nearest alternative.
# Ni keeps d8s2 and Pt takes d9s1. For either row delta = correction(9,1)-correction(8,2).
for model in ['pbe','fine']:
    d={r['element']:float(r[model+'_eV']) for r in rows if r['candidate']==1}
    floor,ceiling=-d['Ni'],-d['Pt']
    assert floor>ceiling
    print(model,'Ni needs delta >= %.8f eV, Pt needs delta <= %.8f eV; minimum separation %.8f eV'%(
        floor,ceiling,floor-ceiling))
