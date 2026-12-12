"""Fixed-rule binding and two-neutron gap benchmark. Run with --plot."""
from collections import Counter
from pathlib import Path
import argparse
import csv
import hashlib
import json
import numpy as np

HERE = Path(__file__).resolve().parent
HASHES = {
    "ame2020_mass_excess":"7829d2003c758a549d940d3e4d2495d8d4c2af345cf5cd048051b7aa93de35e2",
    "paper_xiii_benchmark":"ca648148cf1fa7d3249f3b5fa76348155c6a4db1c74c821065c145d56014b6e4",
    "FRDM2012":"8b98432e76267e09e7a4d65e85ef5a0fe0020ab60907b5fee61fedf0244526a1",
    "HFB14":"7f8adb06f9383eba75f3e128cbdba1b5565a3926e5fa15b087bca75ec358d14d"
}
BETA = 8.756
XI = 17*0.51099895069/4  # MeV, Paper XI per increment
GOLDEN = (np.sqrt(5)-2)/2


def read(stem):
    path = HERE.parent/'data'/(stem+'.csv')
    # Digest the original CSV representation even after a Git LF checkout.
    raw = path.read_bytes().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
    assert hashlib.sha256(raw).hexdigest()==HASHES[stem]
    with path.open(newline='') as fp:
        rows = list(csv.DictReader(fp))
    pairs = {(int(r['Z']),int(r['N']) if 'N' in r else int(r['A'])-int(r['Z'])):r for r in rows}
    assert len(rows)==len(pairs)
    return pairs


def table(path, rows):
    with (HERE/path).open('w',newline='') as fp:
        writer = csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: (round(float(v),10) if np.isfinite(v) else '')
                             if isinstance(v,float) else v for k,v in row.items()})


def xiii(max_a):
    # Paper XIII's original sector formula, extended without another branch above 208.
    a = np.arange(1,max_a+1)
    mu = 1-2/(1+np.sqrt(1+4*a*a))
    W = np.cumsum(mu)/a
    W /= W[63]
    d = W[127]-1
    env = np.minimum(W,2-W)
    env[64:] = np.minimum(env[64:],2-1.5*d-W[:-64])
    env[128:] = np.minimum(env[128:],2-2.25*d-W[:-128])
    return np.r_[0.,a*BETA*env]


def links(depth):
    # Same S(depth,4) ports as verify_recursive_quartets.edges.
    for k in range(depth):
        q = 4**k
        for p in range(4**(depth-1-k)):
            for i in range(4):
                for j in range(i+1,4):
                    yield 4*p*q+i*q+j*((q-1)//3),4*p*q+j*q+i*((q-1)//3),k


def profile(limit):
    """Cycle increments and the exact normalized equal-end response for each prefix."""
    depth = 1
    while 4**depth < limit:
        depth += 1
    graph = list(links(depth))
    # Each internal edge has a unit phasor set by the tetrahedral polarizations.
    edges_phase = np.array([0,np.exp(1j*np.pi/6),np.exp(5j*np.pi/6),-1j])
    r = np.zeros(limit+1)
    loops = np.zeros_like(r)
    delta = np.zeros(limit+1,dtype=int)
    for m in range(2,limit+1):
        word = np.base_repr(m-1,base=4).zfill(depth)
        prev = word.rstrip(word[-1])
        i,j = int(word[-1]),int(prev[-1]) if prev else 0
        delta[m]=i-int(j<i)
        edges = [(u,v,k) for u,v,k in graph if v<m]
        assert delta[m]+1 == sum(v==m-1 for u,v,k in edges)
        loops[m]=loops[m-1]+delta[m]
        assert loops[m]==len(edges)-m+1
        if m<4:
            continue  # unsigned kernel empty for one edge or a triangle
        D = np.zeros((m,len(edges)))
        ph = np.zeros(len(edges),dtype=complex)
        for t,(u,v,k) in enumerate(edges):
            D[u,t]=D[v,t]=1
            if k==0:
                ph[t]=edges_phase[u^v]
        q = D@ph
        loss = np.vdot(q,np.linalg.solve(D@D.T,q)).real
        r[m] = (2/3)*(np.vdot(ph,ph).real-loss)
        if m%4==0:
            assert abs(r[m]-m)<1e-11
    assert Counter(delta[2:65])=={0:21,1:21,2:21}
    with (HERE.parents[2]/'isobar-contrast'/'delta-polynomial.csv').open(newline='') as fp:
        old = list(csv.DictReader(fp))
    assert len(old)==63
    for row in old:
        m=int(row['cells'])
        assert int(row['loops_added'])==delta[m]
        if m>=4:
            assert abs(float(row['normalized_weight'])-r[m])<1e-11
    assert np.min(np.diff(r))>=-1e-10
    m=np.arange(limit+1)
    loss = np.maximum(m-r,0)
    missing = np.maximum(m-1-loops,0)
    assert loss.max()<=3+1e-10
    table('pair-response.csv',[dict(pairs=i,added_cycles=delta[i],cycles=int(loops[i]),
            loop_deficit=missing[i],response=r[i],missing_response=loss[i]) for i in m])
    return loss,missing,m%4


def interpolate(values,count):
    return (values[count//2]+values[(count+1)//2])/2


def predict():
    observed = read('ame2020_mass_excess')
    archive = read('paper_xiii_benchmark')
    mass = {k:float(row['mass_excess_keV'])/1000 for k,row in observed.items()}
    assert len(mass)==2550
    keys=sorted(k for k in mass if sum(k)>1)
    assert len(keys)==2548 and set(archive).issubset(keys)
    z,n=np.array(keys).T
    a=z+n
    rest = z*mass[1,0]+n*mass[0,1]
    truth = rest-np.array([mass[k] for k in keys])
    base=xiii(max(a))[a]
    assert min(truth)>0
    resp,loop,quartet=profile((max(max(n),max(z))+1)//2)
    def total(arr):
        return interpolate(arr,z)+interpolate(arr,n)
    p,q=interpolate(resp,z),interpolate(resp,n)
    L=p+q
    anchor = keys.index((30,34))
    assert abs(base[anchor]-64*BETA)<1e-10
    # No experimental masses enter any of these corrections.
    pred={'XIII':base,'resonance':base-XI*L,'loops':base-XI*total(loop),
          'quartet_only':base-XI*total(quartet),'golden_scale':base-XI*GOLDEN*L,
          'anchor_control':base-XI*(L-L[anchor]),
          'fixed_offset':base-3*XI,
          'liquid_drop':15.56*a-17.23*a**(2/3)-.697*z*(z-1)/a**(1/3)
                        -23.29*(n-z)**2/a+12*(1-z%2-n%2)/np.sqrt(a)}
    for name in ('FRDM2012','HFB14'):
        model = read(name)
        pred[name]=rest-np.array([float(model[k]['mass_excess_MeV']) if k in model else np.nan
                                  for k in keys])
    original = np.array([float(archive[k]['archived_BA_MeV']) if k in archive else np.nan
                         for k in keys])
    for k,v in archive.items():
        assert abs(float(v['ame2020_mass_excess_keV'])/1000-mass[k])<1e-10
    labels = [observed[k]['element']+'-'+str(sum(k)) for k in keys]
    table('isotopes.csv',[dict(isotope=labels[i],Z=zi,N=ni,A=zi+ni,archive_BA_MeV=original[i],
               evaluated_B_MeV=truth[i],proton_deficit=p[i],neutron_deficit=q[i],
               correction_MeV=-XI*L[i],**{f'{k}_B_MeV':v[i] for k,v in pred.items()})
               for i,(zi,ni) in enumerate(keys)])
    return keys,labels,z,n,a,truth,original,pred,L


def metrics(t,y,a=None):
    e = y-t
    d = abs(e)
    r = dict(count=len(e),MAE_MeV=d.mean(),RMSE_MeV=np.sqrt(np.mean(e**2)),bias_MeV=e.mean())
    if a is not None:
        r.update(MAE_keV_per_nucleon=1000*np.mean(d/a),MAPE_percent=100*np.mean(d/t),
                 within_one_percent=int(sum(d<=.01*t)),within_one_MeV=int(sum(d<=1)))
    return r


def compare(t,pred,mask,a=None):
    return {k:metrics(t[mask],y[mask],a[mask] if a is not None else None)
            for k,y in pred.items() if np.isfinite(y[mask]).all()}


def oracle(t,base,loss,weights):
    # Weighted median minimizes sum w |base - c*loss - t|. Diagnostic only.
    active = abs(loss)>1e-10
    ratio = ((base-t)[active]/loss[active])
    w = weights[active]*abs(loss[active])
    order = np.argsort(ratio)
    c = float(ratio[order[np.searchsorted(np.cumsum(w[order]),w.sum()/2)]])
    def mae(k):
        return float(np.mean(weights*abs(base-k*loss-t)))
    assert mae(c) <= min(mae(0),mae(XI))+1e-10
    return dict(best_scale_MeV=c,baseline=mae(0),best_mae=mae(c),
                best_nonnegative_mae=mae(max(c,0)),fixed_mae=mae(XI))


def run():
    keys,labels,z,n,a,t,old,pred,L=predict()
    archive=np.isfinite(old)
    common=np.isfinite(pred['FRDM2012']+pred['HFB14'])
    pair=(n%2==0)&(z%2==0)
    assert sum(common&(a<=208))==2081 and sum(archive)==81
    groups={'all':a>1,'paper_81':archive,'paper_common':common&archive,
            'range_4_208':(a>=4)&(a<=208),'common_208':common&(a<=208),
            'common_all_masses':common,'above_208':a>208,'even_even':pair,
            'no_interpolation_64':pair&(a>=4)&(a<=208),'odd_input':~pair,
            'A_12_to_64':(a>=12)&(a<=64),'no_archive':~archive}
    report={'units':dict(XI=XI,beta=BETA,golden=GOLDEN),
            'mass':{k:compare(t,pred,m,a) for k,m in groups.items()}}
    report['archived_XIII']=metrics(old[archive]*a[archive],pred['XIII'][archive],a[archive])
    report['diagnostic_per_nucleon_keV']={k:oracle(t[m],pred['XIII'][m],L[m],1000/a[m])
                                        for k,m in groups.items()}
    # Compare the full model to its own sample-average shift with no dependence on Z or N.
    # The isobar test removes the mean residual at each fixed A.
    report['controls']={}
    for label in ('all','common_208','paper_81','no_interpolation_64','no_archive'):
        m=groups[label]
        shift=XI*L[m].mean()
        stats={'mean_subtraction_MeV':shift,
               'mean_offset_only':metrics(t[m],pred['XIII'][m]-shift,a[m])}
        stats['centered']={}
        for key,val in pred.items():
            if not np.isfinite(val[m]).all():
                continue
            error=val[m]-t[m]
            for mass in np.unique(a[m]):
                which=a[m]==mass
                error[which]-=np.mean(error[which])
            stats['centered'][key]=dict(
                MAE_keV_per_nucleon=1000*np.mean(abs(error)/a[m]),
                RMSE_MeV=np.sqrt(np.mean(error**2)))
        report['controls'][label]=stats
    improvement=abs(pred['XIII']-t)-abs(pred['resonance']-t)
    element_rows=[]
    for zi in np.unique(z):
        mask=z==zi
        element_rows.append(dict(Z=zi,element=labels[np.argmax(mask)].split('-')[0],
            count=int(sum(mask)),**{k+'_keV_per_nucleon':1000*np.mean(abs(v[mask]-t[mask])/a[mask])
                    for k,v in pred.items()}))
    table('elements.csv',element_rows)
    report['deltas']={k:dict(elements=len(set(z[m])),better=int(sum(improvement[m]>1e-9)),
                        worse=int(sum(improvement[m]<-1e-9)),tie=int(sum(abs(improvement[m])<=1e-9)),
                        mean_correction_MeV=float(-XI*L[m].mean())) for k,m in groups.items()}
    report['elements_improved']=int(sum(r['resonance_keV_per_nucleon'] <
                r['XIII_keV_per_nucleon']-1e-9 for r in element_rows))
    idx={key:i for i,key in enumerate(keys)}
    centers=np.array([i for i,(zz,nn) in enumerate(keys) if pair[i] and
                      (zz,nn-2) in idx and (zz,nn+2) in idx])
    low=np.array([idx[z[i],n[i]-2] for i in centers])
    high=np.array([idx[z[i],n[i]+2] for i in centers])
    def gap(B):
        return 2*B[centers]-B[low]-B[high]
    gp={k:gap(v) for k,v in pred.items()}
    obs=gap(t)
    with (HERE.parents[2]/'isobar-contrast'/'loading-gaps.csv').open(newline='') as fp:
        source = {(int(r['Z']),int(r['N'])):r for r in csv.DictReader(fp)}
    assert len(centers)==len(source)==551
    for i,j in enumerate(centers):
        r=source[keys[j]]
        assert abs(obs[i]-float(r['AME2020_gap_MeV']))<1e-8
        assert abs(gp['XIII'][i]-float(r['XIII_gap_MeV']))<1e-8
    assert np.allclose(gp['resonance'],gp['anchor_control'])
    valid=common[low]&common[centers]&common[high]
    closed=np.isin(n[centers],[2,8,20,28,50,82,126])
    in_range=(a[low]>=4)&(a[high]<=208)
    tests={'all':centers>=0,'range_4_208':in_range,'common_all_masses':valid,'common_208':valid&in_range,
           'magic':closed,'nonmagic':~closed}
    assert sum(tests['common_208'])==456
    report['gap']={k:compare(obs,gp,m) for k,m in tests.items()}
    report['diagnostic_gap_MeV']=oracle(obs,gp['XIII'],gap(L),np.ones(len(obs)))
    # A proton-only contribution is constant along an isotope chain.
    assert np.all(z[low]==z[centers]) and np.all(z[high]==z[centers])
    # Convex gap MAE. A positive slope at zero excludes every positive coefficient.
    residual=gp['XIII']-obs
    response=gap(L)
    assert min(abs(residual))>1e-10
    report['gap_bounds']={}
    for name,mask in tests.items():
        contrasts=[]
        for nj in np.unique(n[centers][mask]):
            m=mask & (n[centers]==nj)
            assert np.ptp(response[m])<1e-10
            contrasts.extend(abs(residual[m]-np.median(residual[m])))
        slope=-np.mean(np.sign(residual[mask])*response[mask])
        floor=float(np.mean(contrasts))
        assert floor<=report['gap'][name]['resonance']['MAE_MeV']+1e-10
        if name in ('all','common_208','range_4_208'):
            assert slope>0
        report['gap_bounds'][name]=dict(right_derivative_at_zero=slope,
            any_separable_floor_MeV=floor,nearest_baseline_residual_MeV=min(abs(residual[mask])))
    table('gaps.csv',[dict(isotope=labels[j],Z=z[j],N=n[j],A=a[j],AME2020_gap_MeV=obs[i],
                        **{k+'_gap_MeV':v[i] for k,v in gp.items()}) for i,j in enumerate(centers)])
    report['sample_cases']={labels[j]:dict(AME=obs[i],**{k:v[i] for k,v in gp.items() if np.isfinite(v[i])})
                          for i,j in enumerate(centers) if labels[j] in
                           ['O-16','Ca-40','Ca-48','Sn-132','Pb-208','Zn-64']}
    report['anchor']=dict(evaluated_MeV_per_nucleon=t[idx[30,34]]/64,
                          XIII_MeV_per_nucleon=pred['XIII'][idx[30,34]]/64,
                          corrected_MeV_per_nucleon=pred['resonance'][idx[30,34]]/64)
    (HERE/'metrics.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    return report


def plot(report):
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages
    ink,gray,teal,red,blue = '#132f45','#466075','#08796e','#b54b22','#4661a0'
    plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':gray,
        'xtick.color':gray,'ytick.color':gray,'axes.spines.top':False,'axes.spines.right':False,
        'axes.edgecolor':'#bbcdd4','pdf.fonttype':42})
    def heading(title,subtitle,page):
        fig=plt.figure(figsize=(12,7.5))
        fig.text(.06,.938,'FIELD DYNAMICS     /     NUCLEAR MASS BENCHMARK',color=teal,weight='bold',size=10)
        fig.text(.94,.938,f'{page}   /   2',ha='right',color=gray)
        fig.text(.058,.854,title,size=22,weight='bold')
        fig.text(.06,.795,subtitle,size=12,color=gray)
        return fig
    def foot(fig,text):
        fig.text(.06,.12,text,color=gray,fontsize=10.5,linespacing=1.5)
        fig.text(.06,.043,'AME2020   /   Atomic mass excess convention      •      All results are descriptive comparisons on the listed samples.',size=9.4,color=teal)
    def bars(ax,title,labels,values,colors,unit,places):
        ax.barh(np.arange(len(labels)),values,height=.59,color=colors)
        ax.set_yticks(np.arange(len(labels)),labels)
        ax.invert_yaxis()
        ax.spines['left'].set_visible(False)
        ax.tick_params(axis='y',length=0,pad=6)
        ax.set_xlim(0,1.26*max(values))
        ax.grid(axis='x',color='#e2e8eb')
        ax.set_axisbelow(True)
        for i,v in enumerate(values):
            ax.text(v+.018*max(values),i,f'{v:.{places}f}',va='center',weight='bold',color=colors[i])
        ax.set_title(title,loc='left',weight='bold',pad=12)
        ax.set_xlabel(unit,labelpad=8)

    with PdfPages(HERE/'isotope-benchmark.pdf') as pdf:
        fig=heading('The binding error fell, but a constant shift did better',
                    'Mean absolute errors across 2,548 nuclei and 551 two-neutron gaps. Lower values are better.',1)
        labels=['Paper XIII','Trial correction','Mean shift only','Liquid drop']
        colors=[ink,red,blue,teal]
        for i,field in enumerate(['mass','gap']):
            d=report[field]['all']
            metric='MAE_keV_per_nucleon' if i==0 else 'MAE_MeV'
            mean=report['controls']['all']['mean_offset_only'][metric] if i==0 else d['XIII'][metric]
            values=[d['XIII'][metric],d['resonance'][metric],mean,d['liquid_drop'][metric]]
            bars(fig.add_axes([.177+.47*i,.322,.287,.35]),['Binding energy','Two-neutron gap'][i],
                 labels,values,colors,['keV per nucleon','MeV per gap'][i],[2,3][i])
        foot(fig,'The trial subtracts 2.172 MeV for each missing unit of proton or neutron response. The mean shift subtracts 5.852 MeV\nfrom every nucleus and cancels in the gap. This broad sample includes 376 nuclei above the paper’s A = 208 limit.')
        fig.savefig(HERE/'isotope-benchmark.png',dpi=170)
        pdf.savefig(fig)
        plt.close(fig)

        fig=heading('The same nuclei give a stricter comparison',
                    'Every model covers these 2,081 nuclei through A = 208 and the same 456 complete neutron-gap triplets.',2)
        keys=['XIII','resonance','liquid_drop','HFB14','FRDM2012']
        labels=['Paper XIII','Trial correction','Liquid drop','HFB-14','FRDM2012']
        for i,field in enumerate(['mass','gap']):
            d=report[field]['common_208']
            metric='MAE_keV_per_nucleon' if i==0 else 'MAE_MeV'
            bars(fig.add_axes([.177+.47*i,.322,.287,.377]),['Binding energy','Two-neutron gap'][i],
                 labels,[d[k][metric] for k in keys],[ink,red,blue,teal,teal],
                 ['keV per nucleon','MeV per gap'][i],[2,3][i])
        foot(fig,'The original 81-isotope list gives 94.23 keV per nucleon against its archived values and 122.00 against AME2020.\nOn that list the trial correction raises the AME2020 error to 196.08. The reference models have their own calibrations.')
        pdf.savefig(fig)
        plt.close(fig)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plot',action='store_true')
    options=parser.parse_args()
    report=run()
    if options.plot:
        plot(report)
    print('Binding MAE in keV per nucleon and gap MAE in MeV')
    for sample in ('all','common_208'):
        for name,d in report['mass'][sample].items():
            print(sample,name,d['count'],round(d['MAE_keV_per_nucleon'],4),
                  round(report['gap'][sample][name]['MAE_MeV'],4))
