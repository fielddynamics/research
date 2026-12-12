"""One-sector support and identifiability only. No chamber-to-MeV coefficient."""
from fractions import Fraction as F
from itertools import combinations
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

sys.path.insert(0,str(LAB/'test-19-parity-transfer'))
import verify_parity as v

a=v.m.a
fill=v.f.fill
tr=v.tr
LABELS=['even-even',*v.ORDER]


def inputs():
    expected={
        'data/ame2020_mass_excess.csv':'2118cd2c21c348a62dc3ca2a36379fb33c641a51af76dc2f09e355ff61fa46b2',
        'data/ame2020-sigma.csv':'a06898b868e8068d521d9f39861991cb3e38405a4a147ace823e37eeca68a5f6',
        'test-20-tetb-chamber/packing.csv':'a8ca999d3487d9e02d85a5f9df2ff2680bbda31622f96baefb58b16a98744cfd',
        'test-20-tetb-chamber/contacts.csv':'b0b0584e286ec60f4eda2ac86054348ff91fdb394aa4af49588d63a1bba3f0f5',
        'test-19-parity-transfer/results.json':'8d3be56e886e88a55f5391c288184997e331391095b45379bc456239f89e566b'}
    for path,digest in expected.items():
        assert hashlib.sha256((LAB/path).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==digest
    with (LAB/'test-23-species-packing/inventories.csv').open() as fp:
        data={(int(r['Z']),int(r['N'])):r for r in csv.DictReader(fp)}
    beta=json.loads((LAB/'test-19-parity-transfer/results.json').read_text())['coefficients']
    assert not json.loads((LAB/'test-24-alpha-thresholds/results.json').read_text())['exact_scale_available']
    return data,np.array(beta)


def controls(z,n):
    base=fill.P.copy()
    shapes={}
    for shift,tag in [(0,'fixed'),(-1,'early'),(1,'late')]:
        ends=base.copy()
        ends[1:-1]+=shift
        shapes[tag]=v.valence(z,n,ends)
    shapes['parabolic']=sum(fill.share(fill.variance((z+i)//2),fill.variance((n+j)//2))
                      for i in (0,1) for j in (0,1))/4
    shapes['ledger']=sum(tr.graded((z+i)//2,(n+j)//2)['ledger'] for i in (0,1) for j in (0,1))/4
    return shapes


def rank_test(z,n,D):
    U=np.column_stack([np.eye(len(np.unique(x)),dtype=int)[np.unique(x,return_inverse=True)[1]]
                       for x in (z,n,z+n)])
    assert not (D@U).any()
    r=len(list(a.independent(D)))
    s=len(list(a.independent(U)))
    assert r==len(D) and r+s==len(z)
    P=v.m.projector(D)
    np.testing.assert_allclose(P@U,0,atol=1e-10)
    np.testing.assert_allclose(P@P,P,atol=1e-10)
    return P,s


def run():
    data,beta=inputs()
    keys,Z,N,names,obs,models,_=fill.setup()
    sig=a.uncertainties(keys)
    in_sector=Z+N<=64
    contrasts=[]
    bands=[]
    projected=[]
    certificates=[]
    report=dict(total=len(keys),eligible=in_sector.sum(),excluded=(~in_sector).sum(),
                above_Z40=sum(in_sector&(Z>40)),wider_eligible=0,parity={})
    with (LAB/'test-13-mixed-asymmetry/completion.csv').open() as fp:
        for r in csv.DictReader(fp):
            assert int(r['Z'])+int(r['N'])>64
    for label,(pz,pn) in zip(LABELS,[(0,0),(0,1),(1,0),(1,1)]):
        parity=(Z%2==pz)&(N%2==pn)
        mask=parity&in_sector
        z,n=Z[mask],N[mask]
        centers,D=v.stencils(z,n)
        all_centers,_=v.stencils(Z[parity],N[parity])
        P,s=rank_test(z,n,D)
        u,w=centers.T
        band=np.searchsorted([b for l,b in tr.BANDS],u)
        inside=np.array([data[k] for k in zip(z,n)])
        features={tag:-np.array([float(F(r[tag+'_mean'])) for r in inside])
                  for tag in ['interior','rewired']}
        features.update(controls(z,n))
        # All entries are incremental above Test 02. Deletion has zero response.
        features['deletion']=np.zeros(len(z))
        values={k:D@x for k,x in features.items()}
        values['trained']=values['fixed']*beta[band]/(.75*fill.XI)
        active={tag:abs(x)>1e-9 for tag,x in values.items()}
        diff=abs(values['interior']-values['rewired'])>1e-9
        # A free isobar curvature at each center A must absorb both graph columns.
        radial=np.column_stack([(u-w)*(u+w==mass) for mass in np.unique(u+w)])
        r=np.linalg.matrix_rank(radial)
        assert np.linalg.matrix_rank(np.column_stack([radial,values['interior'],values['rewired']]))==r
        # Exact compatibility check for ANY such family above the frozen baseline.
        residual=obs[mask]-models['previous'][mask]
        sigma=sig[mask]
        away=~D[:,z==n].any(axis=1)
        for i,j in combinations(np.flatnonzero(u!=w),2):
            if u[i]+w[i]!=u[j]+w[j]:
                continue
            coeff=(u[j]-w[j])*D[i]-(u[i]-w[i])*D[j]
            assert not (coeff@(z*n)).any()
            assert abs(coeff@features['interior'])<1e-8
            check=coeff@residual
            upper=abs(coeff)@sigma
            certificates.append(dict(parity=label,A=u[i]+w[i],Z1=u[i],Z2=u[j],
                         away=int(away[i] and away[j]),contrast1=D[i]@residual,
                         contrast2=D[j]@residual,minor=check,
                         independent=np.linalg.norm(coeff*sigma),sigma_max=upper,
                         exceeds_bound=int(abs(check)>upper)))
        test=(~D[:,z==n].any(axis=1)) if label=='even-even' else np.ones(len(D),bool)
        def stats(sel):
            return dict(count=len(diff[sel]),distinguishes=diff[sel].sum(),
                        **{tag:int(vv[sel].sum()) for tag,vv in active.items()})
        report['parity'][label]=dict(sites=len(z),excluded_sites=parity.sum()-len(z),
              rank_additive=s,rank_contrasts=len(D),rank_free_curvature=r,
              rank_two_graphs=np.linalg.matrix_rank(np.stack([values['interior'],values['rewired']],axis=1)),
              all_rows=len(all_centers),excluded_rows=len(all_centers)-len(D),eligible=stats(slice(None)),
              primary=stats(test))
        for j,(lo,hi) in enumerate(tr.BANDS):
            testband=test&(band==j)
            safe=test&((u+2<lo-2)|(u-2>hi+2))
            assert not set(z[D[testband].any(axis=0)]) & set(z[D[safe].any(axis=0)])
            bands.append(dict(parity=label,low=lo,high=hi,purged_train=sum(safe),
                         omitted_active=sum(test&(band!=j)&active['interior']),
                         **stats(testband)))
        projection={k:P@x for k,x in features.items()}
        for i,k in enumerate(np.flatnonzero(mask)):
            projected.append(dict(parity=label,isotope=names[k],Z=z[i],N=n[i],
                 identifiable=int(P[i,i]>1e-10),**{tag:x[i] for tag,x in projection.items()}))
        for i,(p,q) in enumerate(centers):
            contrasts.append(dict(parity=label,Z=p,N=q,primary=int(test[i]),distinguishes=int(diff[i]),
                        **{tag:x[i] for tag,x in values.items()}))
    report['away_checks']=sum(r['away'] for r in certificates)
    report['away_exceed']=sum(r['away']*r['exceeds_bound'] for r in certificates)
    report['paired_checks']=len(certificates)
    report['outside_one_sigma_upper']=sum(r['exceeds_bound'] for r in certificates)
    v.f.write(HERE/'contrast-shapes.csv',contrasts)
    v.f.write(HERE/'projections.csv',projected)
    v.f.write(HERE/'bands.csv',bands)
    v.f.write(HERE/'identifiability.csv',certificates)
    v.f.record(HERE,report)
    print(v.f.clean(report))
    if '--plot' in sys.argv:
        import matplotlib.pyplot as plt
        fig,axes=plt.subplots(1,2,figsize=(11,4.8),layout='constrained',sharey=True)
        rows=list(report['parity'].values())
        y=np.arange(4)
        axes[0].barh(y,[r['all_rows'] for r in rows],color='#d6e1e6',label='All local comparisons')
        axes[0].barh(y,[r['eligible']['count'] for r in rows],color='#05776c',label='Within one sector')
        axes[0].set_yticks(y,[k.replace('-',' / ') for k in LABELS])
        axes[0].set(title='Coverage of AME2020 comparisons',xlabel='Rows')
        for i,(k,c) in enumerate([('interior','#05776c'),('ledger','#ce6623'),('fixed','#445879')]):
            axes[1].barh(y+(i-1)*.23,[r['eligible'][k] for r in rows],height=.21,color=c,label=k)
        axes[1].set(title='Nonzero responses on eligible rows',xlabel='Rows')
        for ax in axes:
            ax.set_ylim(4.35,-.5)
            ax.legend(frameon=False,loc='lower center',fontsize=9,ncol=2)
        fig.suptitle('A nonzero response permits a test. It does not establish accuracy.',size=14)
        for ext in ('png','pdf'):
            fig.savefig(HERE/('support.'+ext),dpi=170)


if __name__=='__main__':
    run()
