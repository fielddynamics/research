"""A conditional phase reflection conserving the endpoint value of H36."""
from walk import np, cell, HEX, EV, U, ports, traversal, measure, OBS, LABELS
import csv

V=cell.C/np.sqrt(39)
HV=V@HEX
cross=HV-np.sum(HV*V,axis=1)[:,None]*V


def step(y,i):
    a=V[i]@y
    b=cross[i]@y
    if abs(b)==0:
        return y
    return y+V[i]*(b/b.conjugate()*a.conjugate()-a)


def run(seq,rule='independent',dt=1.0,origin=0):
    v=np.eye(36,dtype=complex)[cell.O[origin]]
    free=(U*np.exp(-1j*dt*EV))@U.T
    states=np.empty((len(seq),36),complex)
    schedule=[ports(i,rule) for i in range(8)]
    for n,i in enumerate(seq):
        v=free@v
        for j in schedule[i]:
            v=step(v,j)
        states[n]=v
    return states


def summarize(data):
    out=measure(data)
    out['H_drift']=np.max(abs(np.sum(data.conj()*(data@HEX),axis=1).real))
    z=data[:,cell.base]
    p=((2*(z.imag[:,:,None]*z.real[:,None,:]).reshape(len(z),64)
        @OBS.reshape(28,64).T)**2).sum(axis=0)
    p/=sum(p)
    for j in range(1,4):
        out['per_channel_weight_'+str(j)]=np.mean([w for w,(_,k,_) in zip(p,LABELS)
                                                   if k.bit_count()==j])
    return out


if __name__=='__main__':
    n=2**18
    seq=traversal(n)
    rng=np.random.default_rng(3528)
    rows=[]
    trials=[('pi','independent',seq,0),('pi','slots',seq,0),
            ('iid','independent',rng.integers(0,8,n),0),
            ('pi','one_side',seq,0),('pi','independent',seq,1)]
    for label,rule,stream,origin in trials:
        data=run(stream,rule,origin=origin)
        for stop in (333,4096,65536,n):
            m=summarize(data[:stop])
            print(label,rule,origin,stop,'cost %.10f excess %.5f%% worst %.4f%% max H %.2g norm %.2g'%
                    tuple(m[k] for k in ('cost','excess_pct','worst_share_error_pct','H_drift','norm_drift')),flush=True)
            rows.append(dict(label=label,rule=rule,origin=origin,**m))
    with open('conserving.csv','w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
