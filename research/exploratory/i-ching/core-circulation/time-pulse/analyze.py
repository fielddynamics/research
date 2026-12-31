import numpy as np
import json, sys, csv
from pathlib import Path
root=Path(__file__).resolve().parent
runs=json.loads(Path(sys.argv[1]).read_text())
def read(run):
    a=np.asarray(run['rows'])
    t,J,K=a[:,:3].T
    q=a[:,3:9]+1j*a[:,9:15]
    p=abs(np.fft.fft(q,axis=1))**2/6
    m=(J+K)/np.sqrt(3)
    np.testing.assert_allclose(m,p[:,1]-p[:,5],atol=1e-12)
    bonds=q.conj()*np.roll(q,-1,axis=1)
    np.testing.assert_allclose(J,bonds.imag.sum(axis=1),atol=1e-12)
    loops=np.all(bonds.imag>1e-9,axis=1)|np.all(bonds.imag< -1e-9,axis=1)
    w=np.rint(np.angle(bonds).sum(axis=1)/(2*np.pi)).astype(int)
    return t,m,q,p,J,K,w,loops,a[:,15:]
T,M,Q,P,J,K,W,L,F=read(runs['A012'])
table=[]
series=[]
for name,run in runs.items():
    t,m,q,p,j,k,w,loop,rates=read(run)
    if name.startswith('A0'):
        np.testing.assert_allclose(m,-run['sign']*M,atol=1e-10)
    if name=='refined':np.testing.assert_allclose(m[::2],M,atol=1e-9)
    b=np.argmax(abs(m))
    entry=[name,run['sign'],t[b],m[b],max(p.sum(axis=1)),np.sum(loop),np.sum(loop&(abs(w)==1)),np.mean(m),run['normError'],run['energyError']]
    table.append(entry)
    print(name,*['%.7g'%v for v in entry[1:]])
    series.extend([[name,t[i],m[i],j[i],k[i],int(loop[i]),w[i] if loop[i] else '',*rates[i],*q[i].real,*q[i].imag] for i in range(len(t))])
for path,header,rows in [('summary','launch,chi,t_peak,signed_peak,max_core_power,coflow_samples,unit_winding_coflow_samples,mean_m,norm_error,energy_error',table),
                        ('trajectory','launch,t,axial,perimeter,triangles,coflow,coflow_winding,A_inward,B_inward,'+','.join(axis+str(j) for axis in ('re','im') for j in range(6)),series)]:
    with (root/(path+'.csv')).open('w') as out:
        out.write(header+'\n')
        csv.writer(out).writerows(rows)
print('Coflow at',T[L],W[L],M[L],'peak',T[np.argmax(abs(M))])
