"""Evaluate fixed shell and reference terms on Test 34 sequences."""
import csv
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path[:0] = [str(LAB/'test-03-shell-occupancy'),str(LAB/'test-34-four-gains')]
import verify_shell_fill as fill
from verify_gains import save

if not __debug__:
    raise RuntimeError('Run without -O to verify results.')


def read(name):
    with (LAB/name).open() as f:
        return list(csv.DictReader(f))


def analyze(b):
    J=(b[:,0]+b[:,4])/2-b[:,2]
    u=b[:,0]-2*b[:,1]+b[:,2]
    v=b[:,2]-2*b[:,3]+b[:,4]
    d=(u+v-J)/4
    shape=np.divide(J**2,J**2+(u**2+v**2)/2,out=np.zeros_like(J),where=(J**2+u**2+v**2)>0)
    return dict(J=J,left=u,right=v,d=d,shape=shape)


def load():
    keys,z,n,names,y,m,refs=fill.setup()
    seq=read('test-34-four-gains/gains.csv')
    idx={s.replace('-',''):i for i,s in enumerate(names)}
    idx['empty']=len(names)
    ix=np.array([[idx[k] for k in r['path'].split()] for r in seq])
    base=m['previous']
    U=fill.penalty(z,n)
    models=dict(AME=y,bulk=fill.xiii(max(z+n))[z+n],base=base,separate=m['shell'],
                shared=m['coupled'],polar=base-0.75*U,parity=base-0.25*U,
                liquid=m['liquid_contact'],liquid_shell=m['liquid_shell'],**refs)
    predictions={k:analyze(np.r_[b,0.][ix]) for k,b in models.items()}
    for label,col in [('J','jump'),('left','left'),('right','right'),('shape','shape')]:
        np.testing.assert_allclose(predictions['AME'][label],[float(r[col]) for r in seq],atol=1e-9)
    sd={(int(r['Z']),int(r['N'])):float(r['sigma_keV'])/1000
        for r in read('data/ame2020-sigma.csv')}
    # d=(-B0+4B1-6B2+4B3-B4)/8 after lifting successive gains.
    bound=np.r_[[sd[k] for k in keys],0.][ix]@np.array([1,4,6,4,1])/8
    np.testing.assert_allclose(predictions['AME']['d'],
        [float(r['parity_MeV']) for r in read('test-35-native-midpoint/reads.csv')],atol=1e-9)
    return seq,predictions,bound


def summary(seq,pred):
    common=np.logical_and.reduce([np.isfinite(r['J']+r['left']+r['right']) for r in pred.values()])
    without=np.array([not {'O16','Zn64','Ge64'}.intersection(r['path'].split()) for r in seq])
    magic=np.array([r['magic']=='1' for r in seq])
    masks=dict(all=np.ones(len(seq),bool),common=common,omit_named=without,
               magic_mid=magic,other_mid=~magic)
    rows=[]
    y=pred['AME']
    for name,sel in masks.items():
        for m,r in pred.items():
            if m=='AME' or not np.isfinite((r['J']+r['left']+r['right'])[sel]).all():
                continue
            err=lambda k: np.abs(r[k][sel]-y[k][sel])
            rows.append(dict(sample=name,model=m,n=int(sel.sum()),mae_J=float(err('J').mean()),
                        mae_within=float(((err('left')+err('right'))/2).mean()),
                        mae_parity=float(err('d').mean()),mae_shape=float(err('shape').mean()),
                        sign_hits=int((r['J'][sel]*y['J'][sel]>0).sum())))
    save(HERE/'metrics.csv',rows)


def certificate(seq,pred):
    # Shell occupancy from exact gate boundaries in pairs.
    def U(q):
        if q==0:
            return Q(0)
        a,b=next((int(a),int(b)) for a,b in zip(fill.P,fill.P[1:]) if a<q<=b)
        return Q((q-a)*(b-q),b-a)
    def coeff(q):
        return 2*U(q)-U(q-2)-U(q+2)
    assert (coeff(2),coeff(14))==(Q(4,3),-Q(29,11))
    out={}
    sig=[]
    residual=[]
    for name,q in [('O16',2),('Ge64',14)]:
        i=next(i for i,r in enumerate(seq) if r['end']==name)
        delta=lambda model:pred[model]['J'][i]-pred['base']['J'][i]
        c=float(coeff(q))
        assert abs(delta('separate')-fill.XI*c)<1e-10
        assert abs(delta('shared')-fill.XI*c*.75)<1e-10
        residual.append(float(delta('AME')))
        sig.append(float(seq[i]['sd_jump_max']))
        out[name]=dict(coefficient=str(coeff(q)),required_correction=residual[-1],
                       implied_MeV_per_unit=residual[-1]/c)
    # (29/11)*3 = 87/11 ; (4/3)*3 = 4. Integer combination 87 and 44.
    assert 87*coeff(2)+44*coeff(14)==0
    combo=(87*residual[0]+44*residual[1])/131
    out.update(minimax_floor=abs(combo),mass_sd_upper=(87*sig[0]+44*sig[1])/131,
               scale_at_minimax=(residual[0]-residual[1])/float(coeff(2)-coeff(14)))
    for k in ['separate','shared','polar','parity']:
        errs=[pred['AME']['J'][i]-pred[k]['J'][i] for i,r in enumerate(seq)
              if r['end'] in ('O16','Ge64')]
        assert max(map(abs,errs))>=abs(combo)-1e-10
    # Oxygen sequence. All corrections are relative to the line joining the endpoints.
    i=next(i for i,r in enumerate(seq) if r['end']=='O16')
    assert [U(t) for t in range(5)]==[0,0,Q(2,3),Q(2,3),0]
    def shift(metric):
        return float(pred['AME'][metric][i]-pred['base'][metric][i])
    u,v=shift('left'),shift('right')
    h2=-shift('J')
    h1,h3=(h2-u)/2,(h2-v)/2
    for k in ['separate','shared','polar','parity']:
        assert abs(sum(pred[k][metric][i]-pred['base'][metric][i]
                       for metric in ['left','right']))<1e-10
    # Check the inversion directly on the original four binding residuals.
    seqnames=['He-4','Be-8','C-12','O-16']
    lookup={r['isotope']:r for r in read('test-03-shell-occupancy/fill-masses.csv')}
    diff=[float(lookup[t]['AME2020_MeV'])-float(lookup[t]['previous_MeV']) for t in seqnames]
    np.testing.assert_allclose([h1,h2,h3,0],np.array(diff)-np.arange(1,5)*diff[-1]/4,atol=1e-9)
    out['oxygen']=dict(observed_sum=float(pred['AME']['left'][i]+pred['AME']['right'][i]),
                       base_sum=float(pred['base']['left'][i]+pred['base']['right'][i]),
                       pair_error_floor=abs(u+v)/2,
                       sum_sd_bound=float(seq[i]['sd_left_max'])+float(seq[i]['sd_right_max']),
                       relative_corrections=dict(zip(seqnames,[h1,h2,h3,0.])))
    return out


def run():
    seq,pred,bound=load()
    summary(seq,pred)
    report=certificate(seq,pred)
    rows=[]
    for i,r in enumerate(seq):
        row=dict(end=r['end'],mid=r['mid'],sd_parity_upper=float(bound[i]))
        for model,v in pred.items():
            for metric,x in v.items():
                row[model+'_'+metric]=float(x[i]) if np.isfinite(x[i]) else ''
        rows.append(row)
    save(HERE/'predictions.csv',rows)
    report['over_ceiling']=sum(float(r['shape'])>0.8 for r in seq)
    report['parity_over_3sd']=int(sum(abs(pred['AME']['d'])>3*bound))
    (HERE/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report)
    return rows


if __name__=='__main__':
    run()
