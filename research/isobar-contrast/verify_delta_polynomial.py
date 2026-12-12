"""Loop increments and the filtered spectral weight of a partial quartet network."""
import argparse
import csv
import json
from collections import Counter
from itertools import product, combinations
from pathlib import Path

import numpy as np
import sympy as sp

from verify_recursive_quartets import edges, exact_response, integer_ports
from verify_tetrahedral_drive import port, polar_basis, states, SIGNS

HERE = Path(__file__).resolve().parent


def last_run(word):
    """Zero-based position of the last digit after excluding its predecessor."""
    i = word[-1]
    level = len(word)-1
    while level and word[level-1] == i:
        level -= 1
    j = word[level-1] if level else 0
    assert i != j  # the all-zero seed has no increment
    return level, i-int(j < i)


def check_counts():
    # Rebuild the graphs by word substitutions, independently of edges().
    k_cases = {}
    for k in range(2, 8):
        total = 0
        for d in range(1,6):
            backward = Counter()
            for level in range(d):
                tail = d-level-1
                for p in product(range(k),repeat=level):
                    for i,j in combinations(range(k),2):
                        backward[p+(j,)+(i,)*tail] += 1
            groups = Counter()
            for word in product(range(k),repeat=d):
                if not any(word):
                    continue
                lev, delta = last_run(word)
                assert backward[word] == delta+1
                groups[lev,delta] += 1
                total += 1
            assert groups == {(i,j):k**i for i in range(d) for j in range(k-1)}
        k_cases[k] = total
    # Cross-check the actual recursive implementation, including larger depths.
    for d in range(1,9):
        e = Counter(b for a,b,*rest in edges(d))
        for t in range(1,4**d):
            word = tuple((t//(4**p))%4 for p in reversed(range(d)))
            assert last_run(word)[1] == e[t]-1
    z,s,t = sp.symbols('z s t')
    vals = [last_run(w) for w in product(range(4),repeat=3) if any(w)]
    poly = sum(z**delta*(s if level==1 else 1) for level,delta in vals)
    assert sp.expand(poly - (17+4*s)*(1+z+z**2))==0
    y = sp.Symbol('y')
    marked = 0
    for word in product(range(4),repeat=3):
        if any(word):
            l,j = last_run(word)
            marked += z**j*(s if l==1 else 1)*(y if word[-1]==3 else 1)
    assert sp.expand(marked-(17+4*s)*(1+z)-z**2*((4+s)+(13+3*s)*y)) == 0
    assert sp.diff(poly,z).subs({s:1,z:1}) == 63
    n = sp.Symbol('n', integer=True, positive=True)
    gated = n*(n*n+5)/3
    raw = n*(n+1)*(n+2)/3
    assert sp.expand(gated-gated.subs(n,n-1))==n*n-n+2
    assert sp.expand(raw-raw.subs(n,n-1))==n*n+n
    assert (gated.subs(n,4)-raw.subs(n,3))==8
    return dict(cases_by_branching=k_cases, depths_four_branch=8,
                graded=str(sp.factor(poly)), marked=str(sp.collect(marked,z)), by_depth=str(sp.factor(
                    sum(t**lev*z**delta for lev,delta in vals))))


def local_response():
    """One 36-coordinate cell supplies the common normalization, without scan data."""
    native = port.load_geometry()
    _,Y = polar_basis(native)
    _,h = states(Y,[1]*4)
    lam = exact_response(native)[1]['pole']
    A = integer_ports(native)/np.sqrt(54)
    R = np.linalg.solve(native['H']-lam*np.eye(36),A)
    gram = R.T@R
    g = gram[0,0]-gram[0,1]
    kappa = (R.T@Y)[0,0]
    np.testing.assert_allclose(gram,g*np.eye(4)+gram[0,1],atol=1e-12)
    np.testing.assert_allclose(R.T@Y,kappa*SIGNS,atol=1e-12)
    phase = (np.sqrt(3)/2)*(SIGNS@h)
    np.testing.assert_allclose(phase,phase.T,atol=1e-12)
    np.testing.assert_allclose(abs(phase),1-np.eye(4),atol=1e-12)
    return lam,4*kappa**2/g,phase


def reduction(n,phase):
    """Compute the linear determinant coefficient and the orthogonal projection."""
    links = [e for e in edges(3) if e[1]<n]
    D = np.zeros((n,len(links)))
    z = np.zeros(len(links),complex)
    for e,(a,b,i,j,level) in enumerate(links):
        D[a,e] = D[b,e] = 1
        z[e] = phase[i,a%4]
        assert abs(z[e]-phase[j,b%4]) < 1e-12
        if level:
            assert abs(z[e])<1e-12
    Q = D@D.T
    r = D@z
    c = np.vdot(r,np.linalg.solve(Q,r)).real
    # det(Q+t rr*) / det(Q) = 1+t c. Check at both signs.
    for t in (-.125,1.):
        ratio = np.linalg.det(Q+t*np.outer(r,r.conj()))/np.linalg.det(Q)
        np.testing.assert_allclose(ratio,1+t*c,atol=1e-11,rtol=0)
    m = 6*(n//4)+(n%4)*(n%4-1)//2
    weight = (2/3)*(m-c)
    p = z-D.T@np.linalg.solve(Q,r)
    assert np.linalg.norm(D@p)<1e-11
    np.testing.assert_allclose(weight,(2/3)*np.vdot(p,p).real,atol=1e-12)
    return weight,c


def analyze():
    checks = check_counts()
    pole,W,phase = local_response()
    # All predictions are computed before reading the archived spectral weights.
    model = {n:reduction(n,phase) for n in range(4,65)}
    scans = {}
    for name in ['filtered','full']:
        with (HERE/f'quartets-{name}.csv').open(newline='') as fp:
            scans[name] = {int(r['cells']):r for r in csv.DictReader(fp)}
        assert set(scans[name]) == set(range(1,65))
    details = []
    for n in range(2,65):
        word = tuple(int(x) for x in np.base_repr(n-1,base=4).zfill(3))
        level,d = last_run(word)
        row = dict(cells=n,address=''.join(map(str,word)),grade=level+1,
                   loops_added=d,completes_quartet=int(n%4==0))
        for name,table in scans.items():
            row[name+'_delta'] = float(table[n]['peak'])-float(table[n-1]['peak'])
        if n in model:
            weight,c = model[n]
            score = W*weight/n
            assert abs(float(scans['filtered'][n]['peak_eigenvalue'])-pole)<1e-10
            err = abs(score-float(scans['filtered'][n]['peak']))
            assert err<1e-11
            row.update(det_coefficient=c,normalized_weight=weight,
                       predicted_filtered=score,absolute_error=err)
            if n>4:
                gain = weight-model[n-1][0]
                assert gain >= -1e-10
                if d==0:
                    assert abs(gain)<1e-10
                row['normalized_gain'] = gain
        details.append(row)
    report = dict(checks=checks,pole=pole,quartet_weight=W,
                  max_error=max(x.get('absolute_error',0) for x in details),
                  exact_comparisons=len(model))
    for name in scans:
        stats = {}
        for d in range(3):
            diffs = [x[name+'_delta'] for x in details if x['loops_added']==d]
            stats[d] = dict(steps=len(diffs),rises=sum(v>0 for v in diffs),
                            mean=sum(diffs)/len(diffs),low=min(diffs),high=max(diffs))
        stats['two_loops_split'] = {}
        for q in [0,1]:
            subset = [x for x in details if x['loops_added']==2 and x['completes_quartet']==q]
            stats['two_loops_split'][q] = dict(steps=len(subset),
                    rises=sum(x[name+'_delta']>0 for x in subset))
        report[name] = stats
    return report,details



def plot(details):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    ink,gray = '#162e46','#455e70'
    colors = ['#b54926','#5363a4','#007769']
    plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':gray,
                         'xtick.color':gray,'ytick.color':gray,'axes.spines.top':False,
                         'axes.spines.right':False,'axes.edgecolor':'#bdd0db','pdf.fonttype':42})
    fig = plt.figure(figsize=(11.7,6.7))
    fig.text(.058,.91,'How 63 additions split into three equal groups',fontsize=20,weight='bold')
    fig.text(.059,.844,'Each step adds zero, one or two independent loops. Completing a quartet also affects the resonance.',fontsize=11,color=gray)
    handles=[Patch(color=color,label=f'{i} new loop'+('s' if i!=1 else '')+'  ·  21 steps')
             for i,color in enumerate(colors)]
    fig.legend(handles=handles,loc='center left',bbox_to_anchor=(.05,.776),ncol=3,frameon=False)
    for j,name in enumerate(['filtered','full']):
        ax=fig.add_axes([.083,.481-j*.294,.87,.202])
        vals=[100*r[name+'_delta'] for r in details]
        x=[r['cells'] for r in details]
        ax.bar(x,vals,color=[colors[r['loops_added']] for r in details],width=.84)
        ax.axhline(0,lw=.7,color=gray)
        ax.set(ylim=(-52,43),xlim=(1,65),xticks=np.arange(4,65,4),yticks=[-40,-20,0,20,40])
        ax.set_title(name.capitalize()+' interface',weight='bold',loc='left',fontsize=11,pad=6)
        ax.grid(axis='y',color='#e1e7ea')
        ax.set_axisbelow(True)
    fig.text(.027,.44,'Change in peak weight (percentage points)',rotation=90,va='center',ha='center',color=gray)
    fig.text(.51,.102,'Occupied cells after the addition',ha='center',color=gray)
    fig.text(.057,.042,'Every fourth cell closes a quartet. The five other two-loop steps occur at 15, 31, 47, 59 and 63 cells.',fontsize=10,color=gray)
    for ext in ['pdf','png']:
        fig.savefig(HERE/('delta-polynomial.'+ext),dpi=170)
    plt.close(fig)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plot',action='store_true')
    opts=parser.parse_args()
    result,rows=analyze()
    (HERE/'delta-polynomial.json').write_text(json.dumps(result,indent=2)+'\n')
    with (HERE/'delta-polynomial.csv').open('w',newline='') as fp:
        writer=csv.DictWriter(fp,fieldnames=list(rows[-1]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    if opts.plot:
        plot(rows)
    print(result['checks'], 'Maximum error',result['max_error'])
