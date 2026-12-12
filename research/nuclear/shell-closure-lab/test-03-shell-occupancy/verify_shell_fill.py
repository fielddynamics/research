"""Test vertex information lost by the shared projection. No regression."""
import argparse
import csv
from itertools import permutations
import json
from math import comb
import numpy as np
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SECOND = HERE.parent/'test-02-shared-gates'
sys.path[:0] = [str(HERE.parent/'test-01-independent-pairs'),str(SECOND)]
from verify_isotope_benchmark import XI, table, read, xiii, metrics, links
from verify_shared_gate import valley, contact, stencils


def gates(on=True):
    return np.array([comb(k+2,3)-(comb(k,2) if on and k>=4 else 0)
                     for k in range(9)])


P = gates()
assert P.tolist()==[0,1,4,10,14,25,41,63,92]


def variance(p, ends=P):
    """Squared length of the binary shell vector after removing its mean."""
    j = np.maximum(1,np.searchsorted(ends,p))
    left,right = ends[j-1],ends[j]
    return (p-left)*(right-p)/(right-left)


def share(u,v):
    return u*v/np.where(u+v>0,u+v,1.)


def penalty(z,n,joint=False,ends=P):
    # Odd species average the energies of the two adjacent integer pair counts.
    def cost(p,q):
        u,v = variance(p,ends),variance(q,ends)
        return XI*(u+v-(share(u,v) if joint else 0))
    return sum(cost((z+i)//2,(n+j)//2) for i in (0,1) for j in (0,1))/4


def verify_shell():
    for left,right in zip(P[:-1],P[1:]):
        length = right-left
        occ = (np.arange(length)<np.arange(length+1)[:,None]).astype(float)
        direct = np.sum((occ-occ.mean(axis=1,keepdims=True))**2,axis=1)
        np.testing.assert_allclose(direct,variance(np.arange(left,right+1)),atol=1e-12)
    curve = -XI*variance(np.arange(P[-1]+1))
    for j in range(1,P[-1]):
        i = np.searchsorted(P,j)
        left = P[i]-P[i-1]
        expected = XI*(2-1/left-1/(P[i+1]-P[i])) if j==P[i] else -2*XI/left
        assert abs(2*curve[j]-curve[j+1]-curve[j-1]-expected)<1e-11
    # The bridge introduced at 4k+1 is undriven. The complete quartets are balanced.
    graph = [(a,b,k) for a,b,k in links(4) if b<80]
    for p in range(0,80,4):
        drive = np.zeros(80,complex)
        assert sum(b==p for a,b,k in graph)==int(p>0)
        for a,b,k in graph:
            if b<=p and k==0:
                assert b<p
                drive[[a,b]] += np.exp(1j*np.pi*(1+4*((a^b)-1))/6)
        assert np.max(abs(drive))<1e-12
    u,v = np.meshgrid(*[variance(np.arange(81))]*2)
    x = v/np.where(u+v>0,u+v,1)
    np.testing.assert_allclose(u*x*x+v*(1-x)**2,share(u,v),atol=1e-12)


def ledger():
    """Rotationally invariant shared vertex contrast, with complete ledgers removed."""
    idx = np.arange(64)
    digit = (idx[:,None]//(4**np.arange(3)))%4
    perm = ((digit%3+1)*(digit>0))@(4**np.arange(3))
    R = np.eye(64)[perm]
    Q = (np.eye(64)+R+R@R)/3
    K = Q-1/64
    np.testing.assert_allclose(K@K,K,atol=1e-13)
    assert np.linalg.matrix_rank(K)==21
    prefix = (idx[None,:]<(np.arange(81)%64)[:,None]).astype(float)
    G = prefix@K@prefix.T
    steps = np.arange(80)%64
    np.testing.assert_allclose(np.diff(np.diff(G,axis=0),axis=1),
                               K[np.ix_(steps,steps)],atol=1e-12)
    return G,K


def setup():
    rows = read('ame2020_mass_excess')
    keys = sorted(k for k in rows if sum(k)>1)
    z,n = np.array(keys).T
    a = z+n
    names = [rows[k]['element']+'-'+str(sum(k)) for k in keys]
    m = {k:float(v['mass_excess_keV'])/1000 for k,v in rows.items()}
    rest = z*m[1,0]+n*m[0,1]
    obs = rest-np.array([m[k] for k in keys])
    mass_tables = {key:read(key) for key in ('FRDM2012','HFB14')}
    refs = {key:rest-np.array([float(r[k]['mass_excess_MeV']) if k in r else np.nan
                              for k in keys]) for key,r in mass_tables.items()}
    bulk = xiii(a.max())[a]
    base = bulk-valley(z,n)+contact(z,n)
    ld = (15.56*a-17.23*a**(2/3)-.697*z*(z-1)/a**(1/3)
          -23.29*(n-z)**2/a+12*(1-z%2-n%2)/np.sqrt(a)+contact(z,n))
    u,w = penalty(z,n),penalty(z,n,True)
    i = keys.index((30,34))
    models = dict(previous=base,shell=base-u,coupled=base-w,
                  zinc_offset=base-u+u[i],offset_only=base+u[i],liquid_contact=ld,liquid_shell=ld-u)
    assert abs(models['zinc_offset'][i]-base[i])<1e-10
    return keys,z,n,names,obs,models,refs


def evaluate(pred,obs,mask):
    result = {}
    for k,v in pred.items():
        if np.isfinite(v[mask]).all():
            err = abs(v[mask]-obs[mask])
            diff = err-abs(pred['previous'][mask]-obs[mask])
            result[k] = dict(MAE=float(err.mean()),median=float(np.median(err)),
                             RMSE=float(np.sqrt((err**2).mean())),better=int(sum(diff < -1e-9)),
                             worse=int(sum(diff>1e-9)))
    return dict(count=int(sum(mask)),models=result)


def tests(keys):
    ind = {k:i for i,k in enumerate(keys)}
    ee = [k for k in keys if k[0]%2==k[1]%2==0]
    remap = np.array([ind[k] for k in ee])
    result = {test:(remap[idx],coef) for test,(idx,coef) in stencils(ee).items()}
    for dim in ('n','p'):
        dz,dn = (0,2) if dim=='n' else (2,0)
        for odd in (0,1):
            # Vary the even species, splitting by parity of the spectator species.
            idx = np.array([[i,ind[z-dz,n-dn],ind[z+dz,n+dn]] for (z,n),i in ind.items()
                            if (z%2,n%2)==((odd,0) if dim=='n' else (0,odd))
                            and (z-dz,n-dn) in ind and (z+dz,n+dn) in ind])
            key = dim+('_odd' if odd else '_even')
            result[key] = idx,[2,-1,-1]
    assert np.array_equal(result.pop('gap')[0],result['n_even'][0])
    return result


def sensitivity(z,n,obs,base,idx,coef,mask):
    # Compare fixed alternatives. No new coefficient or boundary is estimated.
    options = dict(gated=P,ungated=gates(False),quartets=np.arange(0,93,4))
    for move in (-1,1):
        q = P.copy()
        q[2:-1] += move
        options['shift_'+str(move)] = q
    steps = np.diff(P)[3:7]
    for perm in permutations(steps):
        q = P.copy()
        q[4:8] = q[3]+np.cumsum(perm)
        options['widths_'+'_'.join(map(str,perm))] = q
    def score(b):
        return float(abs((b-obs)[idx]@coef)[mask].mean())
    scores = {key:score(base-penalty(z,n,ends=q)) for key,q in options.items()}
    scores['no_shell'] = score(base)
    return scores


def run():
    verify_shell()
    keys,z,n,names,obs,models,refs = setup()
    G,K = ledger()
    a = z+n
    common = np.isfinite(refs['FRDM2012']+refs['HFB14']) & (a>=4) & (a<=208)
    even = (z%2+n%2==0)
    assert len(a)==2548 and sum(common)==2081
    report = {'binding':{},'sensitivity':{},'examples':{}}
    for label,mask in dict(all=a>0,matched=common,even=even,in_range=(a>=4)&(a<=208)).items():
        report['binding'][label] = {k:metrics(obs[mask],v[mask],a[mask])
                 for k,v in {**models,**refs}.items() if np.isfinite(v[mask]).all()}
    with (SECOND/'shared-masses.csv').open() as fp:
        archive = list(csv.DictReader(fp))
    assert [row['isotope'] for row in archive]==names
    np.testing.assert_allclose([float(r['smooth_contact_MeV']) for r in archive],
                               models['previous'],atol=1e-9,rtol=0)
    table(HERE/'fill-masses.csv',[dict(isotope=names[i],Z=z[i],N=n[i],AME2020_MeV=obs[i],
               **{k+'_MeV':v[i] for k,v in models.items()}) for i in range(len(a))])
    lines = []
    for test,(idx,coef) in tests(keys).items():
        center = idx[:,0]
        p,q = z[center]//2,n[center]//2
        away = (z[idx]!=n[idx]).all(axis=1)
        matched = common[idx].all(axis=1)
        masks = dict(all=a[center]>0,matched=matched,away=away,matched_away=matched&away)
        target = obs[idx]@coef
        pred = {k:v[idx]@coef for k,v in {**models,**refs}.items() if k not in ('zinc_offset','offset_only')}
        np.testing.assert_allclose(models['zinc_offset'][idx]@coef,pred['shell'],atol=1e-9)
        if even[idx].all():
            shift = XI*(G[z[idx]//2,n[idx]//2]@coef)
            pred['ledger'] = pred['previous']+shift
        if test in ('change','mixed'):
            np.testing.assert_allclose(pred['shell'],pred['previous'],atol=1e-9)
            expected = XI*K[(p-1)%64,(q-1)%64]/4 if test=='mixed' else XI*(
                K[(p-1)%64,(q-1)%64]-K[(p-1)%64,q%64])
            np.testing.assert_allclose(shift,expected,atol=1e-10)
            masks['first_after_quartet'] = (p%4==1) | ((q%4==1) if test=='mixed' else False)
        if test.startswith(('n_','p_')):
            count = n[center] if test.startswith('n_') else z[center]
            magic = np.isin(count,2*P[1:8])
            masks.update(magic=magic,interior=~magic,magic_away=magic&away)
            report['sensitivity'][test] = sensitivity(z,n,obs,models['previous'],idx,coef,away)
        if test in ('change','n_even','mixed'):
            for name in ('Sn-132','Pb-208','O-16','Ca-48'):
                sel = np.flatnonzero(center==names.index(name))
                if len(sel):
                    j = sel[0]
                    report['examples'].setdefault(name,{})[test] = dict(
                        AME2020=target[j],**{k:v[j] for k,v in pred.items() if np.isfinite(v[j])})
        if test=='n_even':
            assert len(idx)==551 and matched.sum()==456
        if test=='change':
            assert len(idx)==474 and away.sum()==426
        report[test] = {label:evaluate(pred,target,m) for label,m in masks.items() if m.any()}
        report[test]['away_changed'] = {k:int(sum(abs((v-pred['previous'])[away])>1e-9))
                         for k,v in pred.items() if k in ('ledger','shell','coupled')}
        for i,j in enumerate(center):
            lines.append(dict(test=test,isotope=names[j],Z=z[j],N=n[j],
                         matched=int(matched[i]),away=int(away[i]),AME2020_MeV=target[i],
                         **{k+'_MeV':v[i] for k,v in pred.items()}))
    local = {row['isotope']:row for row in lines if row['test']=='change'}
    left,right = local['Sn-132'],local['Te-134']
    def residual(column):
        return np.array([left[column]-left['previous_MeV'],
                         right['previous_MeV']-right[column]])
    needed = residual('AME2020_MeV')
    given = residual('coupled_MeV')
    assert needed[0]>needed[1] and given[0]<given[1]
    report['tin'] = dict(required=needed.tolist(),predicted=given.tolist(),
                          monotone_MAE_floor=(needed[0]-needed[1])/2)
    assert len(lines)==3578
    for test,scores in report['sensitivity'].items():
        widths = [v for k,v in scores.items() if k.startswith('widths_')]
        assert len(widths)==24
        report[test]['order_rank'] = int(1+sum(v<scores['gated']-1e-10 for v in widths))
        report[test]['runner_up_MeV'] = sorted(widths)[1]
    table(HERE/'fill-differences.csv',lines)
    (HERE/'shell-fill.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    return report


def plot(d):
    import matplotlib.pyplot as plt
    ink,gray,teal,red,blue = '#132f45','#486077','#0a786f','#b34c23','#42619d'
    plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':gray,
        'xtick.color':gray,'ytick.color':gray,'axes.spines.top':False,'axes.spines.right':False,
        'axes.edgecolor':'#bbcdd4','pdf.fonttype':42})
    fig=plt.figure(figsize=(13,9))
    fig.text(.06,.944,'FIELD DYNAMICS    /    SHELL OCCUPATION     •     AME2020',color=teal,weight='bold')
    fig.text(.058,.881,'Shell filling improves gaps. Tin reveals a missing asymmetry.',size=20,weight='bold')
    fig.text(.06,.835,'One fixed energy scale multiplies the variance of occupied and vacant pair slots. The boundaries are inherited inputs.',size=11)
    ax=fig.add_axes([.096,.571,.843,.172])
    pairs=np.arange(78)
    ax.plot(pairs*2,-XI*variance(pairs),color=teal,lw=2.4,marker='.',ms=4)
    ax.scatter(P[1:8]*2,np.zeros(7),color=red,s=32,zorder=4)
    ax.set_xticks([2,8,20,28,50,82,126,154])
    ax.set_xlim(0,155)
    ax.set_ylim(-17,1)
    ax.set_ylabel('Binding shift (MeV)')
    ax.set_xlabel('Protons or neutrons in the inventory')
    ax.set_title('Each open shell adds a penalty that vanishes at either boundary',loc='left',weight='bold',pad=10)
    ax.grid(axis='x',color='#dae4ed')
    ax=fig.add_axes([.125,.204,.345,.216])
    for j,k in enumerate(['n_even','n_odd','p_even','p_odd']):
        s=d['sensitivity'][k]
        scores=sorted(v for name,v in s.items() if name.startswith('widths_'))
        ax.scatter(scores[1:],j+np.linspace(-.12,.12,23),s=23,color='#a6baca',edgecolors='white',linewidths=.3)
        ax.scatter(s['no_shell'],j,s=36,color=red,marker='x')
        ax.scatter(scores[0],j,s=38,color=teal)
        ax.text(scores[0]-.02,j,f'{scores[0]:.3f}',ha='right',va='center',size=9,color=teal,weight='bold')
    ax.set_xlim(.26,1.45)
    ax.set_ylim(3.54,-.53)
    ax.set_yticks(range(4),['Neutron, even Z','Neutron, odd Z','Proton, even N','Proton, odd N'])
    ax.set_xlabel('Gap MAE away from N = Z (MeV)')
    ax.set_title('All 24 orders of the four shell widths',loc='left',weight='bold',pad=14)
    ax=fig.add_axes([.602,.204,.337,.216])
    for j,(key,col,label) in enumerate([('required',blue,'AME2020 residual'),('predicted',red,'Shared response')]):
        y=d['tin'][key]
        x=np.arange(2)+(j-.5)*.34
        ax.bar(x,y,width=.31,color=col,label=label)
        for a,b in zip(x,y):
            ax.text(a,b+.045,f'{b:.3f}',color=col,ha='center',size=9,weight='bold')
    ax.set_xticks([0,1],['Cd to Sn','Te to Sn'])
    ax.set_ylim(0,2.85)
    ax.set_ylabel('Extra gap at tin (MeV)')
    ax.legend(frameon=False,loc='upper center',ncol=2,fontsize=8.8)
    ax.set_title('Two ways to approach tin-132 at N = 82',loc='left',weight='bold',pad=14)
    fig.text(.058,.105,'Green marks the inherited order. Gray marks the other 23 orders.\nThe orange cross gives the previous model without a shell term.',size=9.5,color=gray,linespacing=1.4)
    fig.text(.55,.105,'The shared response gives a slightly larger effect on the right.\nThe measured residual is larger on the left by 0.856 MeV.',size=9.5,color=gray,linespacing=1.4)
    fig.text(.06,.042,'Exploratory comparisons on evaluated masses. The earlier hybrid sets the baseline for both panels. Smaller mean absolute errors are better.',color=teal,size=9)
    fig.savefig(HERE/'shell-fill.pdf')
    fig.savefig(HERE/'shell-fill.png',dpi=145)
    plt.close(fig)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plot',action='store_true')
    args=parser.parse_args()
    d=run()
    if args.plot:
        plot(d)
    for test in ('n_even','p_even','n_odd','p_odd','mixed','change','isobar'):
        print(test,{k:round(v['MAE'],5) for k,v in d[test]['all']['models'].items()})
