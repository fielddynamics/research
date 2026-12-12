"""Exact two-mode response of the extended P read over the three pi periods."""
import csv
from itertools import combinations
import json
from fractions import Fraction as F
from pathlib import Path
import sys
import sympy as sp

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0,str(LAB/'test-45-hexagram-return'))
import verify_return as h
from verify_return import save

if not __debug__:
    raise RuntimeError('Run without -O to verify.')


def load(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def resolve():
    # Orthogonal prefix averages retain the DC coordinate separately.
    E = [sp.Matrix([[int(a[:d]==b[:d]) for b in h.words] for a in h.words])
         / 4**(3-d) for d in range(4)]
    D = [(b-a)*h.T for a,b in zip(E,E[1:])]
    face,channel,fine = D
    zero = sp.zeros(64)
    assert sum(D,E[0]) == h.T
    for i,d in enumerate(D):
        assert d.T==d==d*d and d.trace()==4**i
        assert all(d*q==zero for q in D[:i])
    K,M = h.projections()['P']
    G = 2*M*channel*M
    H = M-G
    S = fine-channel
    V = S*G*S
    for g in (G,H,V):
        assert g==g.T==g*g and g.trace()==1
    assert face*M==zero and fine*H==H and K*V==zero
    assert G*S*G==zero and S*S*G==G
    assert channel*G==(G-S*G)/2 and fine*G==(G+S*G)/2
    assert G*channel*G==G/2 and G*fine*G==G/2
    # A(z)=face+z*channel+fine gives coefficients (1+z)/2 and (1-z)/2
    # along u and Su, valid for any complex z. Test both real and phase readings.
    z=sp.Symbol('z')
    assert (face+z*channel+fine)*G==((1+z)*G+(1-z)*S*G)/2
    assert (face+z*channel+fine)*H==H
    table=[]
    for tag,g in [('responsive',G),('fixed',H),('partner',V)]:
        # Choose a primitive integer representative for the one-dimensional range.
        v=g.columnspace()[0]
        scale=sp.ilcm(*[int(t.q) for t in v])
        v=v*scale
        v=v/sp.igcd(*[int(t) for t in v])
        assert v*v.T/v.dot(v)==g
        if tag=='responsive':
            u=v
        if tag=='partner':
            v=S*u
            assert v*v.T/v.dot(v)==g
        for idx,val in enumerate(v):
            a,b=h.pairs[idx]
            table.append(dict(mode=tag,lower=a,upper=b,cell=''.join(map(str,h.words[idx])),
                              integer=int(val),norm_squared=int(v.dot(v))))
    save(HERE/'modes.csv',table)
    return K,M,D,G,H


def placements(K,M,D,G,H):
    rows=[]
    for i in range(4):
        for n in (1,2,3,4):
            for active in combinations(range(4),n):
                y=h.base(i)*sp.Matrix([int(j in active) for j in range(4)])
                assert D[2]*y==sp.zeros(64,1) and H*y==sp.zeros(64,1)
                assert M*D[1]*y==M*y==G*y
                den=y.dot(K*y)
                assert den>0
                powers=[y.dot(d*y) for d in D]
                if n==4:
                    assert powers[1]==0 and M*y==sp.zeros(64,1)
                val=y.dot(M*y)
                rows.append(dict(parent=i,active=''.join(map(str,active)),n=n,
                                 face=str(powers[0]),channel=str(powers[1]),fine=str(powers[2]),
                                 mixed=str(val),contrast=str(den),weight=str(val/den)))
    save(HERE/'quartets.csv',rows)
    carbon=[F(r['weight']) for r in rows if r['n']==3]
    assert carbon.count(0)==10 and carbon.count(F(5,47))==6
    return max(carbon)


def coverage_test():
    modes=load(HERE/'modes.csv')
    curves=load(LAB/'test-47-closure-curves/curves.csv')
    support={}
    for tag in ('responsive','partner','fixed'):
        vals={r['cell']:F(int(r['integer'])**2,int(r['norm_squared']))
              for r in modes if r['mode']==tag and int(r['integer'])}
        assert sum(vals.values())==1
        support[tag]=vals
    assert not set(support['responsive']).intersection(support['partner'])
    for cell in (''.join(map(str,x)) for x in h.words):
        a,b,c=cell
        eligible=a!=b and '0' not in (a,b)
        for tag,repeat in [('responsive',True),('partner',False)]:
            assert support[tag].get(cell,0)==(F(1,12) if eligible and ((c in (a,b))==repeat) else 0)
    table=[]
    for j in range(1,4):
        period=[r for r in curves if int(r['period'])==j]
        for tag,weights in support.items():
            power=F(0)
            end=None
            for r in period:
                if int(r['new']):
                    power+=weights.get(r['cell'],0)
                if int(r['cells'])==32 and int(r['new']):
                    half=power
                if power==1 and end is None:
                    end=int(r['step'])
                    size=int(r['cells'])
            assert end and end<int(period[-1]['step'])
            table.append(dict(period=j,mode=tag,addresses=len(weights),power_at_17=str(half),
                              complete_at=end,pairs_at_completion=size,
                              remaining=int(period[-1]['step'])-end))
    save(HERE/'coverage.csv',table)


def run():
    K,M,D,G,H=resolve()
    coverage_test()
    cap=placements(K,M,D,G,H)
    curves=load(LAB/'test-47-closure-curves/curves.csv')
    q3=1000*F(load(LAB/'test-44-oxygen-screening/drives.csv')[1]['Q'])
    data=json.loads((LAB/'test-44-oxygen-screening/results.json').read_text())
    target=q3*F(data['ideal_weight'])/64
    assert target==1000*F(str(data['shortfall']))
    out=[]
    for r in curves:
        mu=F(r['cells'])/64
        s=2*mu-1
        seen,partner,unseen=mu**2,(1-mu)**2,2*mu*(1-mu)
        assert seen+partner+unseen==1 and float(mu)==float(r['mu'])
        # The isolated active input and the complete scalar load are different.
        # Fixed denominator ||K y||^2. No renormalization after each gate.
        out.append(dict(period=int(r['period']),step=int(r['step']),cells=int(r['cells']),
                        signed_visible=float(seen),signed_partner=float(partner),
                        signed_unobserved=float(unseen),phase_visible=float(mu),
                        phase_partner=float(1-mu),pure_signed_keV=float(q3*seen/64),
                        pure_phase_keV=float(q3*mu/64),carbon_signed_keV=float(q3*cap*s*s/64),
                        carbon_phase_keV=float(q3*cap/64)))
    save(HERE/'energy.csv',out)
    summary=[]
    for j in range(1,4):
        sample=[r for r in out if r['period']==j]
        for key in ('pure_signed_keV','pure_phase_keV','carbon_signed_keV','carbon_phase_keV'):
            x=[r[key] for r in sample]
            summary.append(dict(period=j,model=key,mean_keV=sum(x)/len(x),peak_keV=max(x),
                                endpoint_keV=x[-1],target_keV=float(target),
                                closest_error_keV=min(x,key=lambda a: abs(a-float(target)))-float(target)))
    save(HERE/'summary.csv',summary)
    assert all(r['peak_keV']<float(target) for r in summary if r['model'].startswith('carbon'))
    print('Single-budget target and upper bound in keV',float(target),float(q3*cap/64))
    if '--plot' in sys.argv:
        plot(out,float(target))

def plot(rows,target):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    ink,gray,blue,green,red='#132d45','#465e70','#3257ac','#087567','#aa4127'
    fig=plt.figure(figsize=(10,11.6))
    def text(x,y,s,sz=11,c=ink,b=False,align='left'):
        fig.text(x,y,s,fontsize=sz,color=c,va='center',ha=align,weight='bold' if b else 'normal')
    text(.073,.957,'FIELD DYNAMICS     /     SHELL CLOSURE LAB                                            TESTS   47 + 48',10,green,True)
    text(.073,.913,'Three I Ching closure curves',24,ink,True)
    text(.073,.875,'The same 64 hexagrams close three times. Repeated visits change the time spent at each level.',11,gray)
    ends=[0,332,635,885]
    mids=[54,374,681]
    def axes(y,height,yticks,ylabels):
        ax=fig.add_axes([.112,y,.813,height])
        ax.set_xlim(0,885)
        ax.set_yticks(yticks,ylabels)
        ax.set_xticks(ends)
        ax.tick_params(length=0,pad=6,labelcolor=gray,labelsize=9)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.grid(axis='y',color='#dbe4e8')
        for t in ends[1:-1]:
            ax.axvline(t,ls='--',color='#85949f',lw=1)
        return ax
    text(.073,.824,'01     Coupling rises with each new hexagram',14,ink,True)
    a=axes(.645,.147,[13,17,21],['13','17','21'])
    a.set_ylim(12.75,22.5)
    text(.073,.587,'02     Fraction of the responsive mode seen in the register',14,ink,True)
    text(.112,.556,'Phase preserved   μ',10,green,True)
    text(.405,.556,'Signed read   μ²',10,blue,True)
    text(.707,.556,'μ = distinct pairs / 64',10,gray)
    b=axes(.39,.138,[0,.5,1],['0%','50%','100%'])
    b.set_ylim(-.04,1.05)
    text(.073,.332,'03     Possible contribution to the oxygen shortfall',14,ink,True)
    text(.112,.301,'Pure mode   •   phase preserved',10,green,True)
    text(.57,.301,'Equal quartets   •   upper limit',10,blue,True)
    c=axes(.142,.133,[0,50,100],['0','50','100'])
    c.set_ylim(-4,135)
    c.axhline(target,ls='--',lw=1.6,color=red,zorder=5)
    c.text(885,120,'Observed shortfall   112.830 keV',ha='right',fontsize=9,color=red,weight='bold')
    for j,(start,end,mid) in enumerate(zip(ends,ends[1:],mids)):
        series=rows[start:end]
        t=[start]+[r['step'] for r in series]
        mu=[0]+[r['phase_visible'] for r in series]
        a.step(t,[13+8*x for x in mu],where='post',color=ink,lw=1.65)
        a.text((start+end)/2,21.6,f'{end-start} steps',ha='center',fontsize=10,color=gray)
        a.scatter(mid,17,color=red,zorder=6,s=24)
        a.text(mid+9,16.0,f'{mid}',fontsize=9,color=red)
        b.step(t,mu,where='post',color=green,lw=1.6)
        b.step(t,[x*x for x in mu],where='post',color=blue,lw=1.5)
        c.step(t,[0]+[r['pure_phase_keV'] for r in series],where='post',color=green,lw=1.6)
        c.hlines(series[0]['carbon_phase_keV'],start,end,color=blue,lw=2)
    c.text(885,20,'12.092 keV',ha='right',color=blue,fontsize=9,weight='bold')
    text(.518,.101,'Cumulative octal π transitions',10,gray,False,'center')
    fig.add_artist(Rectangle((.072,.023),.858,.051,color='#eef4f4',zorder=-1))
    text(.086,.057,'The energy scale assumes one measured carbon gain times the mixed return fraction of 1/64.',9.6,ink)
    text(.086,.036,'The curves track register projections. No physical duration or conversion to binding energy is established.',9.3,gray)
    for ext in ('png','pdf'):
        fig.savefig(HERE/('closure-curves.'+ext),dpi=180)
    plt.close(fig)


if __name__=='__main__':
    run()
