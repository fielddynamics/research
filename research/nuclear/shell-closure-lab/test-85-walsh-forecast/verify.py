"""Independent checks of the local forecast identities, routing and exclusions."""
import csv
from collections import Counter
from statistics import mean
import numpy as np
import forecast as f
import transfer
import local


def read(name):
    with (f.HERE/name).open() as fp:
        return list(csv.DictReader(fp))


def run():
    f.run()
    transfer.extra()
    local.local()
    b,targets,names=f.source()
    flags={(int(r["Z"]),int(r["N"])):int(r["source_experimental_flag"])
           for r in read('../data/FRDM2012.csv')}
    mixed={int(r["Z_min"])//10:float(r["b0"]) for r in read("mix_fits.csv")}
    assert len(targets)==len(set(targets))==1957
    np.testing.assert_array_equal(f.H4@f.H4.T,4*np.eye(4))
    assert abs(f.bulk(270)[64]/64-8.756)<1e-12
    exp_fits=read("fits.csv")
    coef={(int(r["Z_min"])//10,r["model"]):[float(r[f'b{k}']) for k in range(4)]
          for r in exp_fits if r['model']!='scaled'}
    for band in range(12):
        # Same linear forecast represented in two bases
        p,q,t,u=coef[band,'walsh']
        np.testing.assert_allclose([p,q,(t+u)/2,(t-u)/2],coef[band,'raw'],atol=1e-7)
    print('PASS signed Walsh matrices, zinc anchor and 12 basis controls')
    # Each of the two local rules is exact for arbitrary additive species functions.
    def err(m,z,n,h):
        return m(z,n)-m(z-h,n)-m(z,n-h)+m(z-h,n-h)
    for h in [1,2]:
        for z,n in targets:
            assert err(lambda i,j:i**3-7*j*j+11,z,n,h)==0
            assert err(lambda i,j:i*j,z,n,h)==h*h
    print('PASS proton and neutron term cancellation on all target addresses')
    allrows=read('local_forecasts.csv')
    with (f.DATA/'ame2020_mass_excess.csv').open() as fp:
        masses={(int(r['Z']),int(r['N'])):-float(r['mass_excess_keV'])/1000 for r in csv.DictReader(fp)}
    masses[0,0]=0.
    for label,size in [('overall',1957),('proxy',62)]:
        rows=[r for r in allrows if r['sample']==label]
        assert len(rows)==size
        groups=Counter()
        for r in rows:
            z,n=int(r['Z']),int(r['N'])
            assert abs(float(r['observed'])-b[z,n])<1e-8
            def val(i,j):
                assert i+j<z+n
                if label=='proxy':
                    assert flags[i,j]==1
                return b[i,j]
            if label=='proxy':
                assert flags[z,n]==0
            A=z+n
            x=[val(z-i,n-i) for i in (8,6,4,2)]
            y=float(r['observed'])
            s0,s1=np.diff(x+[y],n=3)
            assert abs((y-float(r['capacity']))-(s1+133*s0/131))<1e-7
            assert abs(float(r['repeat'])-(2*x[-1]-x[-2]))<1e-7
            route=r['route']
            groups[route]+=1
            if route=='unit':
                # The shared corner cancels. Neither its presence nor its value is needed.
                for dummy in (0., -345.6):
                    def tile(i,j):
                        if (i,j)==(z,n):
                            return y
                        if (i,j)==(z-1,n-1):
                            return dummy
                        return val(i,j)
                    assert abs(float(r['unit_first'])-y+err(tile,z,n,1)
                               -err(tile,z-1,n-1,1))<1e-7
            if int(r['both']) or route=='step2':
                calc=val(z-2,n)+val(z,n-2)-val(z-2,n-2)+(A-4)/(A-2)*err(val,z-1,n-1,2)
                assert abs(calc-float(r['step2_path']))<1e-7
            if int(r['both']) and label=='overall':
                w=mixed[z//10]
                assert abs((1-w)*float(r['unit_first'])+w*float(r['step2_path'])-float(r['combined']))<1e-7
            if not int(r['both']):
                assert r['unit_first']==r['combined']
            if route=='rectangle':
                val(z-2,n); val(z,n-2)
            # The binding reference cancels in the capacity error.
            xx=[masses[z-i,n-i] for i in (8,6,4,2,0)]
            v,w=np.diff(xx,n=3)
            assert abs(y-float(r['capacity'])-w-133*v/131)<1e-7
        print('PASS',label,size,dict(groups))
    rows=[r for r in allrows if r['sample']=='overall']
    methods=['capacity','repeat','diagonal','unit_first','combined']
    el=[]
    for z in sorted({int(r['Z']) for r in rows}):
        sub=[r for r in rows if int(r['Z'])==z]
        symbol=''.join(s for s in sub[0]['isotope'] if s.isalpha())
        el.append(dict(Z=z,element=symbol,forecasts=len(sub),
                  **{k:mean(abs(float(x[k])-float(x['observed'])) for x in sub) for k in methods}))
    f.table('elements.csv',el)
    assert len(el)==103
    print('Elements with lower combined MAE than repeat',sum(e['combined']<e['repeat'] for e in el))
    print('PASS all checks')


if __name__=='__main__':
    run()
