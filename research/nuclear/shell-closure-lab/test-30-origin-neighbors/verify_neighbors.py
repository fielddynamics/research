"""Mixed binding differences and the limits of a total-load-only gate."""
import json
import sys
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parent
sys.path.insert(0,str(LAB/'test-26-orbit-energies'))
import verify_energies as lab
from verify_isotope_benchmark import read, table

MAGIC=(8,20,28,50,82)
ANCHORS=[(8,8),(30,34)]


def combine(*terms):
    """Add weighted stencils before propagating marginal uncertainties."""
    out={}
    for c,row in terms:
        for k,v in row.items():
            out[k]=out.get(k,0)+c*v
    return {k:v for k,v in out.items() if v}


def stencil(p,q,h):
    return {(p+i*h,q+j*h):i*j/(4*h*h) for i in (1,-1) for j in (1,-1)}


def load_fields():
    keys,z,n,names,obs,models,refs=lab.dom.fill.setup()
    excess={k:float(r['mass_excess_keV'])/1000 for k,r in read('ame2020_mass_excess').items()}
    sigma={(int(r['Z']),int(r['N'])):float(r['sigma_keV'])/1000
           for r in lab.read('data/ame2020-sigma.csv')}
    np.testing.assert_array_equal([sigma[k] for k in keys],lab.dom.a.uncertainties(keys))
    charge=-lab.dom.fill.valley(z,n)
    eq=lab.dom.fill.contact(z,n)
    a=z+n
    bulk=lab.dom.fill.xiii(int(a.max()))[a]
    np.testing.assert_allclose(bulk+charge+eq,models['previous'],atol=1e-10,rtol=0)
    # At fixed A the valley reference cancels exactly in flank differences.
    def cost(aa,ac):
        return aa*(n-z)**2/a+ac*z*(z-1)/a**(1/3)
    aa=23.25
    ac=aa*.0304
    cost0=cost(aa,ac)
    vals=dict(raw=obs,Y=obs-charge,without_reference=obs+cost0,
              liquid=obs+cost(23.29,.697),with_contact=obs-charge-eq,
              full_residual=obs-models['previous'],bulk=bulk,charge=charge,
              contact=eq,aa_up=obs+cost(aa*1.01,ac),aa_down=obs+cost(aa*.99,ac),
              ac_up=obs+cost(aa,ac*1.01),ac_down=obs+cost(aa,ac*.99))
    return dict(zip(keys,names)),{t:dict(zip(keys,x)) for t,x in vals.items()},excess,sigma


def run():
    names,fields,mass,sig=load_fields()
    def dot(row,field):
        return sum(v*field[k] for k,v in row.items())
    def evaluate(row):
        # Binding = Z M_H + N M_n - M_atom, in mass-excess units.
        atom=combine((-1,row),(sum(z*v for (z,n),v in row.items()),{(1,0):1}),
                    (sum(n*v for (z,n),v in row.items()),{(0,1):1}))
        y=dot(row,fields['raw'])
        assert abs(y-dot(atom,mass))<1e-9
        s=[v*sig[k] for k,v in atom.items()]
        return dict(measured=y,sigma_ind=sum(v*v for v in s)**.5,
                    sigma_upper=sum(map(abs,s)),baseline=y-dot(row,fields['full_residual']))
    def record(anchor,h,label,row):
        return dict(anchor=names[anchor],step=h,quantity=label,
                    terms=' '.join(f'{v:+g}*{names[k]}' for k,v in row.items()),**evaluate(row))
    neighbors=[]
    for p,q in ANCHORS:
        for h in (1,2):
            center=(p,q)
            def delta(i,j):
                return {(p+i*h,q+j*h):1,center:-1}
            P,N,T=delta(1,0),delta(0,1),delta(1,1)
            after_n=combine((1,T),(-1,N))
            after_p=combine((1,T),(-1,P))
            joint=combine((1,after_n),(-1,P))
            assert joint==combine((1,after_p),(-1,N))
            for label,row in [('add_p',P),('add_n',N),('p_after_n',after_n),
                              ('n_after_p',after_p),('joint',joint),('both',T),
                              ('exchange_to_higher_Z',delta(1,-1)),('exchange_to_lower_Z',delta(-1,1)),
                              ('remove_p',combine((-1,delta(-1,0)))),
                              ('remove_n',combine((-1,delta(0,-1))))]:
                neighbors.append(record(center,h,label,row))
    table(HERE/'neighbors.csv',neighbors)
    rows={}
    for z,n in sorted(names):
        if z%2 or n%2:
            continue
        for h in (1,2):
            st=stencil(z,n,h)
            if not st.keys()<=names.keys():
                continue
            r={t:dot(st,f) for t,f in fields.items()}
            val=evaluate(st)
            for axis in (0,1):
                for i in {k[axis] for k in st}:
                    assert sum(v for k,v in st.items() if k[axis]==i)==0
            assert abs(r['Y']-r['bulk']-r['contact']-r['full_residual'])<1e-9
            gplus=2*fields['raw'][z,n]-sum(fields['raw'][z+j,n+j] for j in (h,-h))
            gminus=2*fields['raw'][z,n]-sum(fields['raw'][z+j,n-j] for j in (h,-h))
            assert abs(gminus-gplus-4*h*h*r['raw'])<1e-9
            rows[z,n,h]=dict(center=names[z,n],Z=z,N=n,A=z+n,step=h,
                            sigma_ind=val['sigma_ind'],sigma_upper=val['sigma_upper'],
                            same_direction=gplus,exchange=gminus,**r)
    table(HERE/'mixed.csv',list(rows.values()))
    candidates=[]
    slope=[]
    models=['Y','raw','liquid','with_contact','full_residual','aa_up','aa_down','ac_up','ac_down']
    for z,n in sorted(names):
        if any((z,n,h) not in rows for h in [1,2]):
            continue
        # For cubic background plus -lambda*abs(A-A0), X_h = smooth - lambda/h.
        st=combine((2,stencil(z,n,2)),(-2,stencil(z,n,1)))
        trial={t:dot(st,fields[t]) for t in ['Y','bulk','with_contact']}
        slope.append(dict(center=names[z,n],Z=z,N=n,A=z+n,**trial,
                          sigma_upper=evaluate(st)['sigma_upper']))
        if any((z+i,n-i,h) not in rows for i in (-2,2) for h in (1,2)):
            continue
        rec=dict(center=names[z,n],Z=z,N=n,A=z+n,magic_Z=int(z in MAGIC))
        for h in (1,2):
            l,c,r=[rows[z+i,n-i,h] for i in (-2,0,2)]
            left,mid,right=[stencil(z+i,n-i,h) for i in (-2,0,2)]
            flank=combine((1,right),(-1,left))
            bump=combine((1,mid),(-.5,right),(-.5,left))
            for row in (flank,bump):
                for a in {sum(k) for k in row}:
                    assert sum(v for k,v in row.items() if sum(k)==a)==0
            rec[f'flank_sigma_max{h}']=evaluate(flank)['sigma_upper']
            rec[f'bump_sigma_max{h}']=evaluate(bump)['sigma_upper']
            for t in models:
                rec[f'{t}_diff{h}']=r[t]-l[t]
                rec[f'{t}_bump{h}']=c[t]-(r[t]+l[t])/2
            assert abs(rec[f'Y_diff{h}']-dot(flank,fields['without_reference']))<1e-9
            assert abs(rec[f'Y_diff{h}']-dot(flank,fields['Y']))<1e-9
        for t in models:
            rec[t+'_max']=max(abs(rec[t+'_diff1']),abs(rec[t+'_diff2']))
        candidates.append(rec)
    table(HERE/'slope.csv',slope)
    table(HERE/'flanks.csv',candidates)
    pilot=next(r for r in candidates if r['Z']==28 and r['A']==64)
    stats={}
    for group,test in [('all',lambda r:True),('nickel',lambda r:r['Z']==28),
                       ('magic',lambda r:r['magic_Z']),('other',lambda r:not r['magic_Z'])]:
        sub=[r for r in candidates if test(r)]
        stats[group]=dict(n=len(sub),scores={})
        for t in models:
            key=t+'_max'
            stats[group]['scores'][t]=dict(at_most_1keV=int(sum(r[key]<=.001 for r in sub)),
                     below_pilot=int(sum(r[key]<pilot[key] for r in sub)),
                     median=float(np.median([r[key] for r in sub])))
    # Coverage check after seeing that only one nickel-centered even-even
    # triplet had complete data. Allow odd N, a single width and missing center.
    extra=[]
    for z in (8,28):
        for a in sorted({sum(k) for k in names}):
            for h in (1,2):
                f=combine((1,stencil(z+2,a-z-2,h)),(-1,stencil(z-2,a-z+2,h)))
                if f.keys()<=names.keys():
                    extra.append(dict(Z=z,A=a,step=h,diff=dot(f,fields['Y']),
                                      sigma_upper=evaluate(f)['sigma_upper']))
    table(HERE/'coverage.csv',extra)
    counts={str(h):sum(k[2]==h for k in rows) for h in (1,2)}
    report=dict(counts=counts,both=len(slope),flank_summary=stats)
    (HERE/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    print('Mixed',counts,'both',len(slope))
    for g,s in stats.items():
        print(g,s['n'],s['scores']['Y'])
    return neighbors,rows,candidates,slope


if __name__=='__main__':
    run()
