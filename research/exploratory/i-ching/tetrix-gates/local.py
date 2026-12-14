"""Matched mass differences at the 192 boundary. Energies in MeV."""
import numpy as np
from lab import benchmark as g
from collections import defaultdict

def local():
    b,_,names=g.source()
    sig={(int(r['Z']),int(r['N'])):float(r['sigma_keV'])/1000 for r in g.read(g.LAB/'data/ame2020-sigma.csv')}
    out=[]; groups=defaultdict(list)
    for z,n in sorted(b):
        for tag,dz,dn in [('alpha',2,2),('two_n',0,2),('two_p',2,0)]:
            ps=[(z+i*dz,n+i*dn) for i in range(-2,3)]
            if not all(p in b for p in ps):continue
            v=np.array([b[p] for p in ps])
            c=2*v[1:-1]-v[:-2]-v[2:]
            peak=c[1]-(c[0]+c[2])/2
            # The linear parts cancel. Verify via the five-point stencil.
            w=np.array([.5,-2,3,-2,.5])
            assert abs(w@v-peak)<1.e-10
            s=np.array([sig[p] for p in ps])
            row=dict(direction=tag,A=z+n,Z=z,N=n,central=names[z,n],
                nuclei=' '.join(names[p] for p in ps),gain_in=v[2]-v[1],gain_out=v[3]-v[2],
                left=c[0],center=c[1],right=c[2],excess=peak,strict_peak=int(c[1]>max(c[0],c[2])),
                max_sigma=max(s),sigma_uncorrelated=np.linalg.norm(w*s))
            out.append(row);groups[tag,z+n].append(row)
    g.write('five_mass.csv',out)
    g.write('boundary.csv',[r for r in out if r['A']==192])
    scores=[]
    for (t,a),r in sorted(groups.items()):
        q=np.array([s['excess'] for s in r])
        scores.append(dict(direction=t,A=a,chains=len(q),positive=sum(q>0),
          strict_peaks=sum(s['strict_peak'] for s in r),median_excess=np.median(q),
          mean_excess=q.mean(),median_center=np.median([s['center'] for s in r])))
    g.write('mass_scan.csv',scores)
    for t in ['alpha','two_n','two_p']:
        print(t)
        for s in scores:
            if s['direction']==t and s['A'] in (64,128,184,188,192,196,200,208):print(s['A'],s['chains'],s['positive'],s['strict_peaks'],round(s['median_excess'],4),round(s['mean_excess'],4))
        for label,test in [('all',lambda r:True),('precise',lambda r:r['max_sigma']<=.01),('even_even',lambda r:r['Z']%2==0)]:
            q=np.array([s['excess'] for s in groups[t,192] if test(s)])
            if q.size:print(label,len(q),round(np.median(q),4))
if __name__=='__main__':local()
