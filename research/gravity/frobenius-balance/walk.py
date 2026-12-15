"""Finite schedule controls. The address-to-phase rule is a new experiment."""
import os
for variable in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[variable]='1'
import csv
import mpmath as mp
import numpy as np
from balance import H,C,vertices,LABELS,cell,skew,Path

ACTIVE=(1,4,5,6)
SPATIAL=(1,2,3,4,5,6)
OBS=np.array([np.array(skew(d,k).tolist(),float) for d,k,g in LABELS])
GROUP=np.eye(7)[[g for d,k,g in LABELS]]
HEX=np.array(H.tolist(),float)
EV,U=np.linalg.eigh(HEX)
BONDS=np.triu_indices(36,1)
BONDS=tuple(x[HEX[BONDS]!=0] for x in BONDS)
CERTIFIED=Path(__file__).with_name('certified_octal_pi.txt').read_text().replace('.','').strip()


def traversal(n):
    # Check two working precisions, plus the previously certified prefix.
    def dig(guard):
        with mp.workprec(3*n+guard):
            return format(int(mp.pi*mp.mpf(8)**(n-1)),'o')
    digits=dig(80)
    if dig(160)!=digits or digits[:333]!=CERTIFIED[:n]:
        raise ArithmeticError('pi prefix check')
    return (np.cumsum(np.frombuffer(digits.encode(),dtype=np.uint8)-48)%8).astype(int)


def ports(v,rule):
    # A7/B0 in the traversal correspond to binary sign labels 000/111 here.
    idx=vertices.index(7-int(v))
    if rule=='slots':
        return [idx] if v in ACTIVE else []
    if v not in SPATIAL:
        return []
    if rule=='independent':
        return [idx]
    if rule=='paired':
        return [idx,idx^4]
    if rule=='one_side':
        return [idx%4]
    raise ValueError(rule)


def steps(dt,rule):
    free=(U*np.exp(-1j*dt*EV))@U.T
    out=[]
    for v in range(8):
        R=np.eye(36)
        for i in ports(v,rule):
            vec=cell.C[i]
            R-=2*np.outer(vec,vec)/39
        out.append(R@free)
    return np.array(out)


def trajectory(seq,rule='independent',dt=1.0,origin=0):
    state=np.eye(36,dtype=complex)[cell.O[origin]]
    mats=steps(dt,rule)
    record=np.empty((len(seq),36),complex)
    for j,v in enumerate(seq):
        state=mats[v]@state
        record[j]=state
    return record


def measure(data):
    core=data[:,cell.base]
    powers=(2*(core.real[:,None,:]*core.imag[:,:,None]).reshape(len(core),64)
            @ OBS.reshape(28,64).T)**2
    a,b=BONDS
    currents=-2*np.imag(data[:,a].conj()*data[:,b])*HEX[a,b]
    total=powers.sum(axis=0)
    if total.sum()<1e-13:
        raise ArithmeticError('no resolved skew signal')
    p=total/total.sum()
    u=p@GROUP
    q=(currents**2).sum(axis=0)
    q/=q.sum()
    total_each=powers.sum(axis=1)
    usable=total_each>1e-18
    individual=powers[usable]/total_each[usable,None]
    return dict(n=len(data),active=int(sum(p>1e-12)),cost=p@p,
                excess_pct=100*(28*(p@p)-1),group_cost=u@u/4,
                worst_share_error_pct=100*np.max(abs(28*p-1)),
                snapshot_cost=np.mean((individual**2).sum(axis=1)),
                bond_cost=q@q,mean_H=np.real(((data@HEX)*data.conj()).sum(axis=1)).mean(),
                norm_drift=np.max(np.abs((abs(data)**2).sum(axis=1)-1)))


def run():
    seq=traversal(65536)
    rows=[]
    def add(name,rule,t,stream,checkpoints):
        data=trajectory(stream,rule,t)
        for stop in checkpoints:
            rows.append(dict(schedule=name,rule=rule,dt=t,**measure(data[:stop])))
    for rule in ['slots','independent','paired','one_side']:
        add('pi',rule,1,seq,[333,4096,65536])
    for dt in [0.5,2.0]:
        add('pi','independent',dt,seq,[333,4096,65536])
    rng=np.random.default_rng(35028)
    add('repeat333','independent',1,np.resize(seq[:333],len(seq)),[4096,65536])
    add('iid','independent',1,rng.integers(0,8,len(seq)),[333,4096,65536])
    for i in range(99):
        add('shuffle%02d'%i,'independent',1,rng.permutation(seq[:333]),[333])
    for i in range(19):
        add('shuffle%02d'%i,'independent',1,rng.permutation(seq),[65536])
    with open('schedules.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        if not r['schedule'].startswith('shuffle'):
            print('%s %s dt=%g n=%d active=%d D=%.8f excess=%.4f%% worst=%.3f%% snapshot=%.6f H=%.5f'%
                  tuple(r[k] for k in ['schedule','rule','dt','n','active','cost','excess_pct',
                                        'worst_share_error_pct','snapshot_cost','mean_H']))
    for n in (333,65536):
        control=[x['cost'] for x in rows if x['schedule'].startswith('shuffle') and x['n']==n]
        pi=next(x['cost'] for x in rows if x['schedule']=='pi' and x['rule']=='independent'
                and x['dt']==1 and x['n']==n)
        print('n',n,'lower cost than pi:',sum(y<pi for y in control),'of',len(control),
              'shuffle median',np.median(control))
    print('worst norm drift',max(x['norm_drift'] for x in rows))


if __name__=='__main__':
    run()
