"""Full multiband evolution for a broad envelope with fixed internal patterns."""
from lattice import *
import csv

def run(model,n=192,sigma=8.,times=(0,30,90,180,360)):
    k=np.pi*np.fft.fftfreq(n)
    X=np.arange(-n,n)
    _,_,D,u=model.gamma()
    equal=np.r_[np.ones(128),np.zeros(4)]
    seeds={s:np.tile(np.asarray(x)+1j*np.array(y),2) for s,(x,y) in model.seeds.items()}
    seeds.update(equal_tiles=np.tile(equal,2),fixed_gamma=u)
    initials=np.column_stack(list(seeds.values()))
    initials=initials/np.linalg.norm(initials,axis=0)
    names=[*seeds,'exact_band']
    # Same Gaussian on both sublattices in the physical-position gauge.
    amp=np.exp(-(sigma*k)**2)
    amp[amp<1e-14]=0
    amp/=np.linalg.norm(amp)
    out=np.zeros((len(times),n,264,len(names)),complex)
    weights=np.zeros(len(names))
    for i in np.nonzero(amp)[0]:
        e,v=eigh(model.mat([k[i],0,0]))
        c=v.conj().T@initials
        align=np.vdot(u,v[:,0])
        extra=np.zeros(264,complex)
        extra[0]=align.conj()/abs(align)
        c=np.column_stack((c,extra))
        weights+=amp[i]**2*abs(c[0])**2
        for j,time in enumerate(times):
            out[j,i]=amp[i]*(v@(np.exp(-1j*e*time)[:,None]*c))
            out[j,i,132:]*=np.exp(1j*k[i])
    rows=[]
    for a,time in zip(out,times):
        b=np.fft.fftshift(np.fft.ifft(a,axis=0,norm='ortho'),axes=0).reshape(2*n,132,-1)
        p=np.sum(abs(b)**2,axis=1)
        assert abs(p.sum(axis=0)-1).max()<5e-12
        mu=X@p
        sd=np.sqrt(np.sum((X[:,None]-mu)**2*p,axis=0))
        expected=np.hypot(sigma,D*time/sigma)
        ref=np.exp(-.5*(X/expected)**2)/(np.sqrt(2*np.pi)*expected)
        tv=.5*abs(p-ref[:,None]).sum(axis=0)
        edge=p[abs(X)>n*.8].sum(axis=0)
        for idx,name in enumerate(names):
            rows.append([model.law,n,sigma,time,name,weights[idx],mu[idx],sd[idx],expected,tv[idx],edge[idx]])
    return rows

if __name__=='__main__':
    with (ROOT/'launch.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['law','periods','sigma','t','input','lowest_band_share','center','width','free_width','total_variation','outer_20pct_power'])
        for law in ['resolved','uniform']:
            model=Model(law)
            # Compare periods so profiles that wrap around a small box can be identified.
            a=run(model,256)
            b=run(model,512)
            w.writerows(a+b)
            print(law,flush=True)
            for x,y in zip(a,b):
                if x[3]==360:
                    print(x[4],*[f'{v:.7g}' for v in y[5:]],'width box error',abs(x[7]-y[7]),flush=True)
