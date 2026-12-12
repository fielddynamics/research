"""Excess energies, screening inverse and transfer controls."""
import csv
import json
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
LAB=HERE.parent
sys.path.insert(0,str(LAB/'test-34-four-gains'))
from verify_gains import save
if not __debug__:
    raise RuntimeError('Run without -O to verify.')


def bisect_zero(fn,lo,hi):
    first=fn(lo)
    assert first*fn(hi)<0
    for _ in range(100):
        mid=(lo+hi)/2
        if first*fn(mid)>0:
            lo=mid
        else:
            hi=mid
    return (lo+hi)/2


def load(name):
    with (LAB/'data'/name).open() as f:
        return {(int(r['Z']),int(r['N'])):r for r in csv.DictReader(f)}


def gap(r):
    return r*r/((1+r)*(1+r+r*r))


def electronic(z):
    return (14.4381*z**2.39+1.55468e-6*z**5.35)*1e-6


def run():
    data=load('ame2020_mass_excess.csv')
    m={k:F(r['mass_excess_keV'])/1000 for k,r in data.items()}
    sd={k:F(r['sigma_keV'])/1000 for k,r in load('ame2020-sigma.csv').items()}
    names={k:r['element']+'-'+str(sum(k)) for k,r in data.items()}
    B=2*(m[1,0]+m[0,1])-m[2,2]
    q={n:n*m[2,2]-m[2*n,2*n] for n in [2,3,4]}
    D=2*q[3]-q[4]
    t=F(127,64)
    def difference(z,n):
        weights={(z,n):3*t-4,(3*z,3*n):-t,(4*z,4*n):F(1)}
        return (sum(c*m[k] for k,c in weights.items()),sum(abs(c)*sd[k] for k,c in weights.items()))
    rows=[]
    for z,n in sorted(m):
        tri,four=(3*z,3*n),(4*z,4*n)
        if not (tri in m and four in m):
            continue
        q3,q4=3*m[z,n]-m[tri],4*m[z,n]-m[four]
        err,upper=difference(z,n)
        assert err==t*q3-q4
        rows.append(dict(child=names[z,n],triangle=names[tri],tetrahedron=names[four],
                         Q3=float(q3),Q4=float(q4),shortfall=float(2*q3-q4),
                         weight=float(64*(2*q3-q4)/q3) if q3 else '',
                         signed_error=float(err),mass_sd_bound=float(upper),
                         beats_twice=int(abs(err)<abs(2*q3-q4)),
                         within_one_mixing_return=int(q3>0 and 0<=2*q3-q4<=q3/64)))
    rows.sort(key=lambda row:abs(row['signed_error']))
    save(HERE/'transfer.csv',rows)
    r=sp.Symbol('r',positive=True)
    x=r+r*r
    assert sp.cancel(x/(1+x)-r/(1+r)-gap(r))==0
    assert sp.cancel(sp.diff(gap(r),r)-r*(2+2*r-r**3)/((1+r)*(1+r+r*r))**2)==0
    peak=bisect_zero(lambda x:x**3-2*x-2,1,3)
    eps=(sqrt(5)-2)/2
    assert abs(gap((sqrt(5)-1)/2)-eps)<1e-15
    scans=[]
    for n in (2,3,4):
        observed=float(q[n])
        ratio=float(q[n]/(n*B))
        drive=[]
        if 0<ratio<gap(peak):
            for left,right in [(0,peak),(peak,1e4)]:
                root=bisect_zero(lambda v:gap(v)-ratio,left,right)
                assert abs(gap(root)-ratio)<1e-12
                drive.append(root*(1+root))
        scans.append(dict(n=n,Q=observed,required_fraction=ratio,
                          unit_drive=n*float(B)*eps,remainder=observed-n*float(B)*eps,
                          drive_low=drive[0] if drive else '',drive_high=drive[-1] if drive else ''))
    save(HERE/'drives.csv',scans)
    err,upper=difference(2,2)
    nuclear=lambda n:float(q[n])+n*electronic(2)-electronic(2*n)
    report=dict(B_alpha=float(B),B_oxygen=float(4*B+q[4]),Q4=float(q[4]),
                fraction_of_final=float(q[4]/(4*B+q[4])),unit_fraction=eps,
                max_gap=gap(peak),at_drive=peak*(1+peak),shortfall=float(D),
                shortfall_over_Q3=float(D/q[3]),shortfall_over_twice=float(D/(2*q[3])),
                trial=float(t*q[3]),error_eV=float(err*10**6),sd_bound_eV=float(upper*10**6),
                approximate_nuclear_error_eV=(float(t)*nuclear(3)-nuclear(4))*1e6,
                ideal_weight=str(64*D/q[3]),required_weight=float(64*D/q[3]),
                inventories=len(rows),positive_Q3=sum(r['Q3']>0 for r in rows),
                possible_fraction=sum(r['within_one_mixing_return'] for r in rows),
                improved=sum(r['beats_twice'] for r in rows),
                rank=next(i for i,r in enumerate(rows,1) if r['child']=='He-4'))
    (HERE/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report)


if __name__=='__main__':
    run()
