"""Closed two-chamber Singer transport. Run with assertions and NumPy/SciPy."""
import csv
import numpy as np
from scipy.linalg import schur
import model as m


def save(name, rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)


def average(O,P):
    # Orthogonal projection onto matrices commuting with O.
    T,V=schur(O,output='complex')
    z=np.diag(T)
    assert np.linalg.norm(T-np.diag(z))<1e-11
    dist=np.abs(z[:,None]-z[None,:])
    assert not np.any((dist>1e-11)&(dist<1e-8))
    G=V@((V.conj().T@P@V)*(dist<1e-10))@V.conj().T
    assert np.linalg.norm(G.imag)<1e-9
    G=G.real
    assert abs(G.trace()-2)<1e-10 and np.linalg.norm(O.T@G@O-G)<1e-10
    assert abs(np.trace(P@G)-np.trace(G@G))<1e-10
    return (G+G.T)/2


def response(w,x):
    # Calibrate the slope at zero. No fit at finite load.
    eta=w@w/2
    a=w/(1+x*w/eta)
    return 1-a.sum()/2,a@a/(2*eta)


def trajectory(label,O,H,X,G,rows):
    # Column seeds in chamber B. Each has unit total energy.
    z=X.copy()
    energy=np.zeros((131072,2))
    occupancy=np.zeros((21,2))
    for j in range(len(energy)):
        occupancy+=z[:21]**2
        energy[j]=np.sum((H.T@z)**2,axis=0)
        z=O@z
    assert np.linalg.norm(z.T@z-X.T@X)<1e-8
    for i,seed in enumerate(['B0','B_torsion']):
        p=occupancy[:,i]/occupancy[:,i].sum()
        for n in (21,2100,32768,len(energy)):
            a=energy[:n,i]
            mean=a.mean()
            u=a/mean
            weights=np.exp(-u)
            weights/=weights.sum()
            b=1-weights@u
            h=weights@((u-(1-b))**2)
            rows.append(dict(case=label,seed=seed,steps=n,probe_share=mean,
                        limiting_share=X[:,i]@G@X[:,i],variance=u.var(),
                        tilt_b1=b,tilt_Hparallel1=h))
        print(seed,'stations',round(1/(p@p),5),'share',round(mean,6),
              'variance',round(u.var(),6),'b(1)',round(b,6))
        yield dict(case=label,seed=seed,participation=1/(p@p),
                   **{f'p{j}':v for j,v in enumerate(p)})


def run():
    I=np.eye(21)
    M,C,S=[np.array(a,float) for a in (m.M,m.C,m.S)]
    values,V=np.linalg.eigh(M)
    D=(V*np.sqrt(1-values**2))@V.T
    H=np.eye(42)[:,[0,7,14]]@np.array([[0,2],[1,-1],[-1,-1]])/np.sqrt([2,6])
    P=H@H.T
    X=np.zeros((42,2))
    X[21,0]=1
    X[21:,1]=np.array(m.v,float).ravel()/np.sqrt(5)
    spread=[]
    summary,curves,seeds,station,weights=[],[],[],[],[]
    for transport,Y in [('I',I),('S',S),('C',C),('CS',C@S)]:
        if transport in ('C','CS'):
            G0=average(Y,P[:21,:21])
            assert np.linalg.norm(7*G0@G0-G0)<1e-10
            assert np.allclose(response(np.linalg.eigvalsh(G0),1),[.5,.25])
        for wiring,R in [('canonical',Y.T),('output',I)]:
            O=np.block([[Y@M,Y@D@R],[D,-M@R]])
            assert np.linalg.norm(O.T@O-np.eye(42))<1e-11
            label=transport+'_'+wiring
            G=average(O,P)
            if transport in ('C','CS') and wiring=='output':
                a=sum(np.linalg.matrix_power(Y,i)[:,0] for i in range(21))
                assert np.allclose(Y@a,a) and np.allclose(H[:21].T@a,0)
                for sign in [1,-1]:
                    z=np.r_[a,np.linalg.solve(sign*I+M,D@a)]
                    assert np.linalg.norm(O@z-sign*z)<1e-10
                    assert np.linalg.norm(G@z)<1e-9
            # Average each rank-one state independently and compare dual trace.
            counts=[]
            for j in range(22):
                z=np.eye(42)[:,21+j] if j<21 else X[:,1]
                state=2*np.outer(z,z)
                statebar=average(O.T,state)/2
                assert abs(np.trace(P@statebar)-z@G@z)<1e-9
                p=np.diag(statebar)[:21]
                counts.append(p.sum()**2/(p@p))
                spread.append(dict(case=label,seed=j if j<21 else 'torsion',
                          participation=counts[-1],visible=p.sum(),dipole=z@G@z))
            print(label,'limiting station range',min(counts[:21]),max(counts[:21]),
                  'torsion',counts[-1])
            w=np.linalg.eigvalsh(G)
            assert w.min()>-1e-10
            w[abs(w)<1e-12]=0
            eta=w@w/2
            b,h=response(w,1)
            # Independent check via the constrained covariance.
            cov=np.linalg.inv(np.eye(42)+G/eta)
            assert np.linalg.norm(O@cov@O.T-cov)<1e-9
            assert abs(1-np.trace(P@cov)/2-b)<1e-10
            assert np.isclose(h,(response(w,1.00001)[0]-response(w,.99999)[0])/2e-5)
            assert b<=.5+1e-10
            print(label,'effective pairs',round(1/eta,6),'b(1)',round(b,7),'Hpara',round(h,7))
            summary.append(dict(case=label,rank_at_1e_10=sum(w>1e-10),eta=eta,
                       effective_pairs=1/eta,b1=b,Hparallel1=h,mean_energy_autocorr=eta))
            weights.extend(dict(case=label,index=i,weight=v) for i,v in enumerate(w))
            for x in [0,.01,.1,.25,.5,1,2,5,10,100]:
                bx,hx=response(w,x)
                curves.append(dict(case=label,x=x,b=bx,Hperp=bx/x if x else hx,
                              Hparallel=hx,target_b=x/(1+x),target_parallel=1/(1+x)**2))
            station.extend(trajectory(label,O,H,X,G,seeds))
    for name,data in [('spread',spread),('stationarity',summary),('response',curves),('trajectories',seeds),
                      ('stations',station),('weights',weights)]:
        save(name,data)


if __name__=='__main__':
    run()
