"""Freeze coefficients before evaluating AME thresholds. No fitted energy."""
from fractions import Fraction as F
from math import sqrt
import hashlib
from pathlib import Path
import sys
import csv
import json
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path[:0] = [str(LAB / "test-20-tetb-chamber"), str(LAB / "test-21-junction-strength")]
import verify_chamber as ch

sys.path.insert(0,str(LAB/'test-03-shell-occupancy'))
import verify_shell_fill as fill


def read(path):
    with (LAB/path).open() as stream:
        return list(csv.DictReader(stream))


def forecast():
    inventory=read('test-23-species-packing/inventories.csv')
    rows={int(r['A']):r for r in inventory if r['Z']==r['N']}
    cuts=read('test-20-tetb-chamber/packing.csv')
    m=np.arange(1,11)
    bulk=fill.xiii(208)[4*m]
    charge=-fill.valley(2*m,2*m)
    contact=fill.contact(2*m,2*m)
    base=bulk+charge+contact
    def term(k,tag):
        if tag in ('all_bonds','outside_bonds'):
            return F(cuts[k][tag])
        return -F(rows[k][tag+'_mean'])
    records=[]
    for j in range(1,10):
        k=j+1
        records.append(dict(m=k,A=4*k,bulk=bulk[j]-k*bulk[0],
                        charge=charge[j]-k*charge[0],contact=contact[j]-k*contact[0],
                        base_combined=base[j],base_isolated=k*base[0],base=base[j]-k*base[0],
                        **{key:str(term(4*k,key)-k*term(4,key))
                         for key in ['interior','rewired','all_bonds','outside_bonds']}))
    ch.table(HERE/'forecast.csv',records)
    return records


if __name__=='__main__' and '--freeze' in sys.argv:
    forecast()
    print(hashlib.sha256((HERE/'forecast.csv').read_bytes()).hexdigest())
    sys.exit()

def run():
    frozen=forecast()
    assert hashlib.sha256((HERE/'forecast.csv').read_bytes()).hexdigest()==(
        '419a3de5479987b34997b958cf9c2ec0cdcaee382da5b6be73ba853fd31f9f30')
    def lookup(file,key):
        return {(int(r['Z']),int(r['N'])):F(r[key])/1000 for r in read('data/'+file+'.csv')}
    M=lookup('ame2020_mass_excess','mass_excess_keV')
    S=lookup('ame2020-sigma','sigma_keV')
    def assess(coeff):
        values=[float(c*S[k]) for k,c in coeff.items()]
        return (float(sum(c*M[k] for k,c in coeff.items())),
                sqrt(sum(x*x for x in values)),sum(map(abs,values)))
    def vector(m):
        return {(2,2):m,(2*m,2*m):-1}
    def combine(a,b,x,y):
        return {k:x*a.get(k,0)+y*b.get(k,0) for k in a.keys()|b.keys()}
    records=[]
    keys,z,n,names,obs,models,_=fill.setup()
    for r in frozen:
        m=r['m']
        measured,ind,upper=assess(vector(m))
        i,j=keys.index((2*m,2*m)),keys.index((2,2))
        np.testing.assert_allclose(obs[i]-m*obs[j],measured,atol=1e-10)
        np.testing.assert_allclose(models['previous'][i]-m*models['previous'][j],r['base'],atol=1e-10)
        records.append(dict(m=m,isotope=names[i],observed=measured,sigma_ind=ind,sigma_max=upper,
                  base=r['base'],excess=r['base']-measured,
                  **{tag:float(F(r[tag])) for tag in ['interior','rewired','all_bonds','outside_bonds']}))
    ch.table(HERE/'thresholds.csv',records)
    obs_gap,sg,ug=assess(combine(vector(4),vector(3),1,-1))
    dev=records[:3]
    ext=records[3:]
    # For any common scale x, residual r_i=e_i+d_i*x.
    # Elimination bounds max(|r_i|,|r_j|) by a scale-free certificate.
    checks=[]
    tags=['interior','rewired','all_bonds','outside_bonds']
    for tag in tags:
        for i,a in enumerate(records):
            for b in records[i+1:]:
                x,y=b[tag],-a[tag]
                difference=x*a['excess']+y*b['excess']
                _,sigma,limit=assess(combine(vector(a['m']),vector(b['m']),x,y))
                checks.append(dict(model=tag,m1=a['m'],m2=b['m'],eliminated=difference,
                       sigma_ind=sigma,sigma_max=limit,lower_bound=abs(difference)/(abs(x)+abs(y))))
    ch.table(HERE/'bounds.csv',checks)
    assert all(t['excess']>0 for t in records)
    limits={}
    for tag in ['interior','rewired']:
        sign_low=dev[0]['base']/(-dev[0][tag])
        sign_high=min(t['base']/(-t[tag]) for t in dev[1:])
        improve_high=min(2*t['excess']/(-t[tag]) for t in dev[::2])
        hi=min(sign_high,improve_high)
        # Convex piecewise-linear extension MAE. Its sublevel set below
        # the zero-scale reference is an open interval (0, upper).
        base_mae=np.mean([a['excess'] for a in ext])
        def error(gamma):
            return np.mean([abs(a['excess']+a[tag]*gamma) for a in ext])
        left,right=0.,max(2*a['excess']/(-a[tag]) for a in ext)+1
        for _ in range(80):
            mid=(left+right)/2
            if error(mid)<base_mae:
                left=mid
            else:
                right=mid
        limits[tag]=dict(sign_lower=sign_low,sign_upper=sign_high,
                 be_oxygen_improvement_upper=improve_high,extension_improvement_upper=right,
                 joint_feasible=bool(sign_low<min(hi,right)))
    limit=limits["interior"]["sign_lower"]
    cap=dev[2]["base"]+dev[2]["interior"]*limit
    assert cap<5.899
    result=dict(oxygen_ceiling_if_beryllium_unbound=cap,carbon_alpha=dict(observed=obs_gap,sigma_ind=sg,sigma_max=ug,
                      baseline=dev[2]['base']-dev[1]['base'],slope=dev[2]['interior']-dev[1]['interior']),
                required_intervals=limits,baseline_extension_MAE=base_mae,
                exact_scale_available=False,
                floor_on_largest_development_error={
                  k:max(t['lower_bound'] for t in checks if t['model']==k and t['m2']<=4) for k in tags})
    (HERE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result)
    if '--plot' in sys.argv:
        import matplotlib.pyplot as plt
        fig,ax=plt.subplots(figsize=(9,4.8),layout='constrained')
        for tag,y,color in [('interior',1.,'#007565'),('rewired',.72,'#775ca0')]:
            for t in records:
                xx=t['excess']/(-t[tag])
                ax.scatter(t['m'],xx,color=color,s=40,marker='o' if y==1 else 'x',
                           label=tag if t is records[0] else None)
        ax.axhline(limits['interior']['sign_lower'],label='Minimum for negative Be-8 threshold',
                   color='#bf5218',ls='--')
        ax.set(xticks=range(2,11),xticklabels=[t['isotope'] for t in records],
               title='Scale each nucleus would require for an exact threshold',
               ylabel='Required energy per response unit (MeV)')
        ax.legend(frameon=False,ncol=3,loc='upper right',fontsize=8)
        ax.set_ylim(0,12)
        for extn in ['png','pdf']:
            fig.savefig(HERE/('scales.'+extn),dpi=175)


if __name__=='__main__':
    run()
