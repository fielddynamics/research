"""Test 11 and the fixed scoring harness for tests 12–14."""
from pathlib import Path
import csv
import json
import hashlib
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parent
sys.path.insert(0,str(LAB/'test-03-shell-occupancy'))
import verify_shell_fill as fill

def write(path,rows):
    with path.open('w',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:("" if not np.isfinite(v) else f"{v:.10f}") if isinstance(v,(float,np.floating))
                        else v for k,v in row.items()})


def clean(d):
    if isinstance(d,dict):
        return {k:clean(v) for k,v in d.items()}
    if isinstance(d,(list,tuple,np.ndarray)):
        return [clean(v) for v in d]
    if isinstance(d,(float,np.floating)):
        return round(float(d),10)
    if isinstance(d,np.generic):
        return d.item()
    return d


def record(folder,report):
    (folder/'results.json').write_text(json.dumps(clean(report),indent=2,allow_nan=False)+'\n')


def cells():
    raw=(LAB/'data/cell-operators.json').read_bytes().replace(b'\r\n',b'\n')
    assert hashlib.sha256(raw).hexdigest()=='ec2ee156cc2b06e8658b95a23aa899c040c351d613acdb81c480f7f781a72071'
    source=json.loads(raw)
    def matrix(tag,n):
        H=np.zeros((n,n))
        for i,j,v in source[tag]:
            H[i,j]=H[j,i]=v
        return H
    h0,v=matrix('H0',33),matrix('V',33)
    # Existing Stage VII parity-crossing polynomial.
    roots=np.roots([110250,-77175,-1548610,46417,9672372,-8790560,-768000])
    g,=[float(x.real) for x in roots if abs(x.imag)<1e-10 and -.081<x.real<0]
    return dict(IX=matrix('IX',36),VII=h0+v,VII_cross=h0+g*v,VII_zero=h0)


def basis(h,kind='opposite',tip=3,chamber=0):
    def slots(s,j):
        if kind.startswith("ring"):
            return [16*s+4*i+j if i!=j else 16*(1-s)+5*j for i in range(4)]
        return [16*s+4*j+i for i in range(4)]
    if kind in ('tile','ring_tile'):
        ids=slots(chamber,tip)
        return np.eye(len(h))[:,[ids[k] for k in range(4) if k!=tip]+[ids[tip]]]
    F=np.zeros((len(h),4))
    for j,i in enumerate([x for x in range(4) if x!=tip]+[tip]):
        s=1-chamber if i==tip and kind.endswith('opposite') else chamber
        F[slots(s,i),j]=.5
    np.testing.assert_allclose(F.T@F,np.eye(4))
    return F


def coeff(M):
    a,b,c,d=M[0,0],M[0,1],M[0,3],M[3,3]
    expected=np.array([[a,b,b,c],[b,a,b,c],[b,b,a,c],[c,c,c,d]])
    np.testing.assert_allclose(M,expected,atol=2e-10)
    return a,b,c,d


def spectral(M):
    a,b,c,d=coeff(M)
    s=a+2*b
    delta=np.hypot(s-d,np.sqrt(12)*c)
    vals=sorted([a-b,a-b,(s+d-delta)/2,(s+d+delta)/2])
    np.testing.assert_allclose(np.linalg.eigvalsh(M),vals,atol=1e-10)
    return vals


def normalized(M):
    size=max(abs(np.linalg.eigvalsh(M)))
    return M/size if size>1e-12 else np.zeros_like(M)


def signed(M):
    return normalized(np.diag(M.diagonal())-M)


def placed(M,gate):
    order=[i for i in range(4) if i!=gate]+[gate]
    R=np.zeros_like(M)
    R[np.ix_(order,order)]=M
    return R


def states(p,sign=1,opposite=False):
    j=np.maximum(np.searchsorted(fill.P,p),1)
    f=(p-fill.P[j-1])/(fill.P[j]-fill.P[j-1])
    phi=sign*(j-1)*2*np.pi/3
    return np.column_stack((np.sqrt(1-f)*np.exp(-1j*phi*int(opposite)),
                            np.sqrt(f)*np.exp(1j*phi)))


def drive(p,q,sign=1,opposite=False):
    x,y=states(p,sign,opposite),states(q,sign,opposite)
    return (x[:,:,None]*y[:,None,:]).reshape(-1,4)


def expect(x,B):
    return np.einsum('bi,ij,bj->b',x.conj(),B,x).real


def gains(p,q,trials):
    scale=fill.XI*fill.share(fill.variance(p),fill.variance(q))
    result={'constant':.75*scale}
    for name,(B,sign,opposite) in trials.items():
        result[name]=scale*expect(drive(p,q,sign,opposite),B)
    return result


def masses(trials):
    keys,z,n,names,obs,models,refs=fill.setup()
    avg={}
    for i in (0,1):
        for j in (0,1):
            p,q=(z+i)//2,(n+j)//2
            trial=gains(p,q,trials)
            idx=np.maximum(1,np.searchsorted(fill.P,p))
            f=(p-fill.P[idx-1])/(fill.P[idx]-fill.P[idx-1])
            idx=np.maximum(1,np.searchsorted(fill.P,q))
            g=(q-fill.P[idx-1])/(fill.P[idx]-fill.P[idx-1])
            trial['directional']=trial['constant']*(1-(1-f)*(1-g))/.75
            for tag,x in trial.items():
                avg[tag]=avg.get(tag,0)+x/4
    pred={'zero':models['zinc_offset'],'smooth':models['previous']-fill.contact(z,n),
          'liquid_contact':models['liquid_contact'],'liquid_drop':models['liquid_contact']-fill.contact(z,n),
          'previous':models['previous'],**refs}
    pred.update({tag:models['zinc_offset']+x for tag,x in avg.items()})
    return keys,z,n,names,obs,pred


def score(folder,trials,primary):
    keys,z,n,names,obs,pred=masses(trials)
    a=z+n
    common=(a>=4)&(a<=208)&np.isfinite(pred['FRDM2012']+pred['HFB14'])
    assert common.sum()==2081
    metrics={m:dict(binding_MAPE_matched=100*abs((v[common]-obs[common])/obs[common]).mean())
             for m,v in pred.items()}
    rows=[]
    mass_rows=[dict(isotope=names[i],Z=z[i],N=n[i],matched=int(common[i]),observed=obs[i],
                    **{k:v[i] for k,v in pred.items()}) for i in range(len(a))]
    write(folder/'masses.csv',mass_rows)
    for name,(ix,w) in fill.tests(keys).items():
        if name not in ('n_even','p_even','change','mixed'):
            continue
        assert len(ix)==dict(n_even=551,p_even=502,change=474,mixed=526)[name]
        target=obs[ix]@w
        vals={k:v[ix]@w for k,v in pred.items()}
        matched=common[ix].all(axis=1)
        outside=~(np.isin(z[ix],[48,50,52])&np.isin(n[ix],[80,82,84])).any(axis=1)
        away=outside & (z[ix]!=n[ix]).all(axis=1)
        if name=='change':
            assert away.sum()==415 and (matched&away).sum()==346
        tests={'all':np.ones(len(ix),bool),'matched':matched,'transfer':away,'transfer_matched':matched&away}
        for m,x in vals.items():
            for tag,mask in tests.items():
                if np.isfinite(x[mask]).all():
                    metrics[m][name+'_'+tag]=abs(x[mask]-target[mask]).mean()
        for r,i in enumerate(ix[:,0]):
            rows.append(dict(test=name,isotope=names[i],matched=int(matched[r]),transfer=int(away[r]),
                             observed=target[r],**{m:x[r] for m,x in vals.items()}))
    write(folder/'differences.csv',rows)
    corners=[]
    for Z,N in [(8,8),(20,20),(20,28),(50,82),(82,126)]:
        for i in (-2,2):
            for j in (-2,2):
                ix=[keys.index(k) for k in [(Z+i,N+j),(Z+i,N),(Z,N+j),(Z,N)]]
                def rect(x):
                    return (x[ix]-pred['previous'][ix])@np.array([1,-1,-1,1])
                corners.append(dict(Z=Z,N=N,dZ=i,dN=j,observed=rect(obs),
                                    **{m:rect(x) for m,x in pred.items()}))
    write(folder/'corners.csv',corners)
    for m in metrics:
        for label,Z in [('tin',50),('lead',82)]:
            errors=[abs(r[m]-r['observed']) for r in corners if r['Z']==Z]
            if np.isfinite(errors).all():
                metrics[m][label]=np.mean(errors)
    limits=dict(n_even_all=.45,p_even_all=.55,mixed_all=.10,binding_MAPE_matched=.60)
    outcome={k:metrics[primary][k]<v for k,v in limits.items()}
    for k in ('tin','change_transfer'):
        outcome[k]=metrics[primary][k]<min(metrics[m][k] for m in ('zero','constant','directional'))
    return dict(primary=primary,metrics=metrics,criteria=outcome)


def run():
    rows=[]
    for name,h in cells().items():
        for kind in ['opposite','same','tile','ring_opposite','ring_tile']:
            F=basis(h,kind)
            M=F.T@h@F
            a,b,c,d=coeff(M)
            for t in range(4):
                for s in (0,1):
                    Q=basis(h,kind,t,s)
                    np.testing.assert_allclose(Q.T@h@Q,M,atol=1e-11)
            eig=spectral(M)
            rows.append(dict(stage=name,view=kind,a=a,b=b,c=c,d=d,
                          leakage=np.linalg.norm(h@F-F@M,2),**{f"e{i}":x for i,x in enumerate(eig)}))
    write(HERE/'blocks.csv',rows)
    h=cells()['IX']
    F=basis(h)
    M=F.T@h@F
    B=signed(M)
    trials={f"gate_{j}":(placed(B,j),1,False) for j in range(4)}
    avg=sum(x[0] for x in trials.values())/4
    trials['gate_average']=(avg,1,False)
    for kind in ['same','tile']:
        Q=basis(h,kind)
        trials[kind]=(signed(Q.T@h@Q),1,False)
    swap=[0,2,1,3]
    exchange={tag:np.allclose(b,b[np.ix_(swap,swap)]) for tag,(b,_,_) in trials.items()}
    assert [exchange[f'gate_{j}'] for j in range(4)]==[True,False,False,True]
    summary=score(HERE,trials,'gate_3')
    summary.update(M=M,exchange=exchange)
    record(HERE,summary)
    print(clean(summary['metrics']['gate_3']))


if __name__=='__main__':
    run()
