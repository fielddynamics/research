"""Fixed-Z removal energies with prescribed 4p occupancy, no target anchors."""
from radial import *
from pathlib import Path
here=Path(__file__).resolve().parent
r,w=grid(2400)
out=[]
for z in range(31,37):
    basis=radial_basis(z,r,True)
    start=ref.g.fill_madelung(z)
    levels=[]
    for q in range(z-29):
        cfg=start.copy()
        cfg[4,1]-=q
        assert cfg[4,1]>=0
        E,_=solve(z,cfg,basis,r,w)
        levels.append(E)
    gaps=np.diff(levels)*EV
    np.testing.assert_allclose(gaps.sum(),(levels[-1]-levels[0])*EV)
    out.extend((z,i,x) for i,x in enumerate(gaps))
with (here.parent/'test-87-shell-occupancy/nist_4p.csv').open() as fp:
    true={(int(r['Z']),int(r['charge'])):float(r['IE_eV']) for r in csv.DictReader(fp)}
assert set(true)=={p[:2] for p in out}
with (here/'ions.csv').open('w') as fp:
    wr=csv.writer(fp,lineterminator='\n')
    wr.writerow(['Z','charge','model_eV','NIST_eV','error_eV'])
    for z,q,x in out:
        wr.writerow([z,q,x,true[z,q],x-true[z,q]])
