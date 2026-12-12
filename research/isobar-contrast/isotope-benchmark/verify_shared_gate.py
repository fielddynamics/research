"""Joint response tests. Run after verify_isotope_benchmark.py. No fitting."""
import argparse
import csv
import json
import numpy as np
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FIRST = HERE.parents[1]/'nuclear'/'shell-closure-lab'/'test-01-independent-pairs'
sys.path.insert(0,str(FIRST))
from verify_isotope_benchmark import XI, links, read, table, xiii


def projected(limit):
    """Project each prefix separately by least squares in a common edge basis."""
    graph = [(i,j,k) for i,j,k in links(4) if j < limit]
    incidence = np.zeros((limit,len(graph)))
    drive = np.zeros(len(graph),complex)
    for t,(i,j,k) in enumerate(graph):
        incidence[[i,j],t] = 1
        if not k:
            drive[t] = np.exp(1j*np.pi*(1+4*((i^j)-1))/6)
    fields = np.zeros((limit+1,len(graph)),complex)
    for m in range(1,limit+1):
        keep = np.array([j<m for i,j,k in graph])
        D = incidence[:m,keep]
        v = drive[keep]
        potential = np.linalg.lstsq(D.T,v,rcond=None)[0]
        fields[m,keep] = np.sqrt(2/3)*(v-D.T@potential)
    assert np.max(abs(incidence@fields.T)) < 1e-11
    gram = fields.conj()@fields.T
    r = np.diag(gram).real.copy()
    r[abs(r)<1e-12] = 0
    with (FIRST/'pair-response.csv').open() as fp:
        old = [float(row['response']) for row in csv.DictReader(fp)]
    np.testing.assert_allclose(r,old,rtol=0,atol=6e-11)
    error = np.max(abs(gram-r[np.minimum.outer(np.arange(limit+1),np.arange(limit+1))]))
    step = np.diff(fields,axis=0)
    diagonal_error = np.max(abs(step.conj()@step.T-np.diag(np.diff(r))))
    assert max(error,diagonal_error)<1e-11
    assert np.max(abs(step[::4]))<1e-11
    # The empty first three kernels and single-edge extensions leave the field fixed.
    quiet = np.array([m<=3 or sum(j==m-1 for i,j,k in graph)==1 for m in range(limit+1)])
    assert np.array_equal(quiet[1:],abs(np.diff(r))<1e-10)
    return r,quiet,dict(prefixes=len(r),gram_max_error=error,step_max_error=diagonal_error)


def masses():
    rows = read('ame2020_mass_excess')
    m = {k:float(v['mass_excess_keV'])/1000 for k,v in rows.items()}
    keys = sorted(k for k in rows if k[0]%2==k[1]%2==0)
    z,n = np.array(keys).T
    rest = z*m[1,0]+n*m[0,1]
    obs = rest-np.array([m[k] for k in keys])
    names = [rows[k]['element']+'-'+str(sum(k)) for k in keys]
    return keys,z,n,obs,names


def stencils(keys):
    idx = {k:i for i,k in enumerate(keys)}
    def rows(offsets):
        return np.array([[idx[z+i,n+j] for i,j in offsets] for z,n in keys
                         if all((z+i,n+j) in idx for i,j in offsets)])
    return dict(gap=(rows([(0,0),(0,-2),(0,2)]),[2,-1,-1]),
                mixed=(rows([(0,0),(-2,0),(0,-2),(-2,-2)]),[.25,-.25,-.25,.25]),
                change=(rows([(0,0),(0,-2),(0,2),(-2,0),(-2,-2),(-2,2)]),
                        [2,-1,-1,-2,1,1]),
                isobar=(rows([(0,0),(-2,2)]),[1,-1]))


def valley(z,n,c=0.):
    """Loss from the continuous fixed-A maximum of the repository charge terms."""
    a = z+n
    aa = 21+13/4-1
    ac = .0304*aa
    k = 4*aa/a+ac/a**(1/3)
    z0 = (4*aa+ac/a**(1/3))/(2*k)
    # Soft threshold for the optional linear cost in |Z - A/2|.
    xstar = np.minimum(a/2,z0+c/(2*k))
    assert np.all(z0<=a/2)
    loss = k*((z-z0)**2-(xstar-z0)**2)+c*(abs(z-a/2)-abs(xstar-a/2))
    assert min(loss)>-1e-10
    def cost(x):
        return aa*(a-2*x)**2/a+ac*x*(x-1)/a**(1/3)+c*abs(x-a/2)
    np.testing.assert_allclose(cost(z)-cost(xstar),loss,atol=1e-10)
    return loss


def stats(obs,models,mask):
    return dict(count=int(sum(mask)),MAE={key:float(abs(v[mask]-obs[mask]).mean())
                                         for key,v in models.items()})


def contact(z,n):
    # Only even-even end pairs have a complete frontier in both inventories.
    return XI*((z==n)&(z%2==0))


def all_masses():
    # Use the exact same nuclides and reference models as the parent benchmark.
    from verify_isotope_benchmark import metrics
    with (FIRST/'isotopes.csv').open() as fp:
        rows = list(csv.DictReader(fp))
    def column(k):
        return np.array([float(row[k]) if row[k] else np.nan for row in rows])
    z,n = column('Z'),column('N')
    a = z+n
    base = xiii(int(a.max()))[a.astype(int)]
    np.testing.assert_allclose(base,column('XIII_B_MeV'),atol=1e-9,rtol=0)
    truth = column('evaluated_B_MeV')
    pred = dict(XIII=base,smooth=base-valley(z,n),smooth_count=base-valley(z,n,XI))
    for k in ('liquid_drop','FRDM2012','HFB14'):
        pred[k] = column(k+'_B_MeV')
    pred['smooth_contact'] = pred['smooth']+contact(z,n)
    pred['liquid_contact'] = pred['liquid_drop']+contact(z,n)
    common = np.isfinite(pred['FRDM2012']+pred['HFB14']) & (a>=4) & (a<=208)
    assert len(a)==2548 and common.sum()==2081
    masks = dict(all=a>0,common_208=common,in_range=(a>=4)&(a<=208),
                 paper_81=np.isfinite(column('archive_BA_MeV')),odd=(z%2+n%2)>0)
    table(HERE/'shared-masses.csv',[dict(isotope=row['isotope'],Z=int(z[i]),N=int(n[i]),
           matched=int(common[i]),AME2020_MeV=truth[i],**{k+'_MeV':v[i] for k,v in pred.items()})
           for i,row in enumerate(rows)])
    return {label:{k:metrics(truth[m],v[m],a[m]) for k,v in pred.items() if np.isfinite(v[m]).all()}
            for label,m in masks.items()}


def run():
    r,quiet_step,cert = projected(80)
    keys,z,n,obs,names = masses()
    p,q = z//2,n//2
    a = z+n
    bulk = xiii(max(a))[a]
    minimum = np.minimum(p,q)
    mismatch = r[p]+r[q]-2*r[minimum]
    np.testing.assert_allclose(mismatch,abs(r[p]-r[q]),atol=1e-11)
    smooth = bulk-valley(z,n)
    model = dict(XIII=bulk,independent=bulk-XI*(p+q-r[p]-r[q]),
                 shared=bulk-XI*mismatch,count=bulk-XI*abs(p-q),
                 smooth=smooth,smooth_count=bulk-valley(z,n,XI),smooth_shared=smooth-XI*mismatch,
                 liquid_drop=15.56*a-17.23*a**(2/3)-.697*z*(z-1)/a**(1/3)
                             -23.29*(n-z)**2/a+12/np.sqrt(a))
    # Orthogonal, unit-normalized last increments only where a mode exists.
    model['filtered_contact'] = smooth+contact(z,n)*(~quiet_step[p])
    model['smooth_contact'] = smooth+contact(z,n)
    model['liquid_contact'] = model['liquid_drop']+contact(z,n)
    result = dict(certificate=cert)
    result['full_mass_test'] = all_masses()
    filters = stencils(keys)
    result['binding_keV_per_nucleon'] = {}
    for label,mask in [('all',a>0),('range',(a>=4)&(a<=208))]:
        result['binding_keV_per_nucleon'][label] = stats(1000*obs/a,
                                       {k:1000*b/a for k,b in model.items()},mask)
    # Evaluate both mass-table models only when every nuclide is present.
    with (HERE/'shared-masses.csv').open() as fp:
        lookup = {(int(row['Z']),int(row['N'])):row for row in csv.DictReader(fp)}
    refs = {k:np.array([float(lookup[key][k+'_MeV'] or 'nan') for key in keys])
            for k in ['FRDM2012','HFB14']}
    with (FIRST/'gaps.csv').open() as fp:
        old = {(int(row['Z']),int(row['N'])):row for row in csv.DictReader(fp)}
    for test,(idx,coef) in filters.items():
        center = idx[:,0]
        zp,nn = z[center],n[center]
        target = obs[idx]@coef
        trial = {k:b[idx]@coef for k,b in model.items()}
        baseline = trial['XIII']
        delta = trial['shared']-baseline
        masks = dict(all=zp>0,range=(a[idx].min(axis=1)>=4)&(a[idx].max(axis=1)<=208))
        touch = (z[idx]==n[idx]).any(axis=1)
        masks['touches_NeqZ'] = touch
        masks['away_from_NeqZ'] = ~touch
        masks['away_in_range'] = ~touch & masks['range']
        ref = {k:b[idx]@coef for k,b in refs.items()}
        both = masks['range'] & np.isfinite(ref['FRDM2012']+ref['HFB14'])
        extra = {}
        if test=='gap':
            assert len(target)==551 and both.sum()==456
            for i,j in enumerate(center):
                row = old[keys[j]]
                assert abs(target[i]-float(row['AME2020_gap_MeV']))<1e-8
                assert abs(trial['independent'][i]-float(row['resonance_gap_MeV']))<1e-8
            masks['magic'] = np.isin(nn,[2,8,20,28,50,82,126])
        if test=='isobar':
            assert len(target)==530
        if test=='mixed':
            masks['diagonal'] = zp==nn
            masks['off_diagonal'] = zp!=nn
            expected = XI/2*(r[zp//2]-r[zp//2-1])*(zp==nn)
            np.testing.assert_allclose(delta,expected,atol=1e-10)
        if test=='change':
            assert len(target)==474
            masks['outside_ridge'] = (zp!=nn)&(zp!=nn+2)
            assert max(abs(delta[masks['outside_ridge']]))<1e-10
        if test in ('mixed','change'):
            pp,qq = zp//2,nn//2
            quiet = quiet_step[pp].copy()
            if test=='mixed':
                quiet |= quiet_step[qq]
            masks['unchanged_input'] = quiet
            masks['unchanged_in_range'] = quiet & masks['range']
            assert max(abs(delta[quiet]))<1e-10
            np.testing.assert_allclose(trial['independent'],baseline,atol=1e-10)
            for group,mask in [('all',masks['all']),('range',masks['range'])]:
                blind = quiet & mask
                extra[group+'_floor_MeV'] = abs(target[blind]-baseline[blind]).sum()/mask.sum()
                extra[group+'_unchanged_over_100keV'] = int(sum(blind & (abs(target-baseline)>.1)))
        if test=='gap':
            extra['paired_gap_tests'] = {}
            for label,mask in [('all',masks['all']),('common_208',both)]:
                check = {}
                for key in ['liquid_contact','liquid_drop','smooth']:
                    e = abs(trial['smooth_contact']-target)-abs(trial[key]-target)
                    leave = {int(zi):float(e[mask & (zp!=zi)].mean()) for zi in set(zp[mask])}
                    check[key] = dict(better=int(sum(e[mask]<-1e-9)),worse=int(sum(e[mask]>1e-9)),
                                      min_leave_element_out=min(leave.values()),
                                      max_leave_element_out=max(leave.values()),
                                      omit_Z_for_max=max(leave,key=leave.get))
                extra['paired_gap_tests'][label] = check
        extra['changed'] = int(sum(abs(delta)>1e-10))
        result[test] = {label:stats(target,trial,mask) for label,mask in masks.items()}
        result[test]['diagnostics'] = extra
        result[test]['common_208'] = stats(target,{**trial,**ref},both)
        table(HERE/('shared-'+test+'.csv'),[dict(isotope=names[j],Z=z[j],N=n[j],
            in_range=int(masks['range'][i]),matched=int(both[i]),touches_NeqZ=int(touch[i]),
            AME2020_MeV=target[i],
            **({ 'unchanged_input':int(quiet[i]) } if test in ('mixed','change') else {}),
            **{k+'_MeV':b[i] for k,b in {**trial,**ref}.items()}) for i,j in enumerate(center)])
    (HERE/'shared-gate.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


def plot(result):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    ink,gray,teal,red,blue = '#132f45','#466075','#08796e','#b54b22','#4661a0'
    plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':gray,
        'xtick.color':gray,'ytick.color':gray,'axes.spines.top':False,'axes.spines.right':False,
        'axes.edgecolor':'#bbcdd4','pdf.fonttype':42})
    fig = plt.figure(figsize=(13,8))
    fig.text(.054,.935,'FIELD DYNAMICS     /     PROTON–NEUTRON COUPLING',color=teal,weight='bold')
    fig.text(.052,.858,'Where does the shared field change the prediction?',size=22,weight='bold')
    fig.text(.054,.798,'The overlap changes 8 of 526 mixed differences. A separate test adds a bonus for matched proton and neutron pair counts.',size=11)
    ax = fig.add_axes([.09,.286,.34,.425])
    with (HERE/'shared-mixed.csv').open() as fp:
        rows = list(csv.DictReader(fp))
    z,n = np.array([[int(row['Z']),int(row['N'])] for row in rows]).T
    quiet = np.array([int(row['unchanged_input']) for row in rows],bool)
    active = np.array([abs(float(row['shared_MeV'])-float(row['XIII_MeV']))>1e-8 for row in rows])
    ax.plot([0,96],[0,96],lw=1,color=gray,ls='--',zorder=0)
    ax.text(80,64,'N = Z',color=gray,ha='center',size=9)
    colors = ['#afbec9',blue,red]
    for m,c in zip([quiet,~quiet & ~active,active],colors):
        ax.scatter(n[m],z[m],marker='s',s=21 if c==red else 9,color=c,linewidths=0)
    ax.set(xlabel='Neutron number N',ylabel='Proton number Z',xlim=(0,164),ylim=(0,114))
    ax.set_title('Mixed differences in AME2020',loc='left',weight='bold',pad=12)
    labels = ['At least one field unchanged (300)','Both change, overlap cancels (218)','Overlap contributes (8)']
    ax.legend(handles=[Patch(facecolor=c,label=s) for c,s in zip(colors,labels)],
              loc='upper left',frameon=False,fontsize=8.5,handlelength=1)
    ax = fig.add_axes([.644,.286,.29,.425])
    ax.set_title('Two-neutron gap errors',loc='left',weight='bold',pad=12)
    models = ['shared','XIII','smooth','smooth_contact','liquid_contact','FRDM2012','HFB14']
    values = [result['gap']['common_208']['MAE'][k] for k in models]
    colors = [red,ink,blue,teal,gray,gray,gray]
    labels = ['Shared overlap','Paper XIII','Smooth correction','Smooth + pair bonus','Liquid drop + bonus','FRDM2012','HFB-14']
    ax.barh(np.arange(len(values)),values,color=colors,height=.6)
    ax.set_yticks(np.arange(len(values)),labels)
    ax.tick_params(axis='y',length=0,pad=6)
    ax.invert_yaxis()
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#e1e9ef')
    ax.set_xlim(0,4.88)
    for i,val in enumerate(values):
        ax.text(val+.055,i,f'{val:.3f}',va='center',color=colors[i],weight='bold')
    ax.set_xlabel('Mean absolute error on 456 matched gaps (MeV)')
    fig.text(.054,.155,'The smooth correction uses the existing Coulomb and asymmetry coefficients. The bonus adds 2.172 MeV to binding at even N = Z.',size=10.4)
    fig.text(.054,.111,'The bonus affects 40 of the 456 matched gaps. It cannot explain changes far from equal inventories, including the tin-132 closure.',size=10.4)
    fig.text(.054,.046,'AME2020    /    Left panel covers the full sample. Right panel requires all three masses in range and in both reference tables.',color=teal,size=9.5)
    fig.savefig(HERE/'shared-gate.pdf')
    fig.savefig(HERE/'shared-gate.png',dpi=145)
    plt.close(fig)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plot',action='store_true')
    args = parser.parse_args()
    data = run()
    if args.plot:
        plot(data)
    for k in ['mixed','gap','change','isobar']:
        print(k,data[k]['all'])
