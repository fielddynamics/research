"""Compare tetrahedral inventory rules, local neutron gaps and circular drives."""
import argparse
import csv
import json
from itertools import product
from math import comb
from pathlib import Path
from statistics import median
import numpy as np

from verify_tetrahedral_drive import data, network, polar_basis, port, states, SIGNS

HERE = Path(__file__).resolve().parent
MAGIC = [2, 8, 20, 28, 50, 82, 126]


def T(n):
    return comb(n+2, 3)


def S(n):
    return sum(3**i.bit_count() for i in range(n))


def count(n):
    return 2*(T(n) - (comb(n, 2) if n >= 4 else 0))


def inventory():
    for m in range(1, 129):
        assert S(2*m) == 4*S(m)
        assert S(2*m+1) == S(m+1)+3*S(m)
        assert T(2*m) == 4*T(m)+4*T(m-1)
        assert T(2*m+1) == T(m+1)+6*T(m)+T(m-1)
    rows = []
    for n in range(1, 17):
        triples = [t for t in product(range(n), repeat=3) if sum(t) < n]
        assert len(triples) == T(n)
        mask = [(x,y,z) for x,y,z in triples if not (x&y or y&z or z&x)]
        assert len(mask) == S(n)
        # One possible geometric realization of the triangular subtraction.
        keep = lambda t: n < 4 or sum(t) < n-1 or t[2] == 0
        assert 2*sum(map(keep, triples)) == count(n)
        if n >= 4:
            assert count(n) == 2*T(n-1)+2*n
            assert sum(map(keep, mask)) == S(n-1)+2**((n-1).bit_count())
        if n <= 8:
            rows.append(dict(n=n, raw=2*T(n), sierpinski=2*S(n),
                             masked_gate=2*sum(map(keep,mask)), gated=count(n),
                             increment=count(n)-count(n-1)))
    assert [r['gated'] for r in rows[:7]] == MAGIC
    return rows


def mass_test(rows):
    with (HERE/'loading-gaps.csv').open(newline='') as fp:
        d = {(int(r['Z']),int(r['N'])):float(r['AME2020_gap_MeV']) for r in csv.DictReader(fp)}
    assert len(d) == 551
    out = {}
    for n in range(2, 155, 2):
        tests = [(z,v-d[z,n-2],v-d[z,n+2]) for (z,k),v in d.items()
                 if k == n and (z,n-2) in d and (z,n+2) in d]
        out[n] = dict(eligible=len(tests), peaks=sum(min(l,r)>0 for _,l,r in tests),
                      median_prominence_MeV=median((l+r)/2 for _,l,r in tests) if tests else None,
                      peak_proton_counts=[z for z,l,r in tests if min(l,r)>0])
    scores = {}
    for key in ('raw','sierpinski','masked_gate','gated'):
        # Compare every endpoint in the same N range. Includes 128 for S.
        points = [r[key] for r in rows if r[key] <= 128]
        scores[key] = dict(points=points, peaks=sum(out[n]['peaks'] for n in points),
                           eligible=sum(out[n]['eligible'] for n in points))
    return dict(local=out, by_rule=scores)


def symmetry(native, R):
    # Move cell positions and all 36 internal coordinates together.
    p = [int(np.argmax(SIGNS@(R@s))) for s in SIGNS]
    perm = [native['lookup'][k,frozenset(tuple(R@v) for v in points)]
            for k,points in native['tiles']]
    U = np.zeros((36,36),int)
    U[perm,np.arange(33)] = 1
    U[33:,33:] = R
    return np.kron(np.eye(4,dtype=int)[:,p], U)


def spectrum(native, Y, W, n, opposite):
    H = np.kron(np.eye(n),native['H'])-network(native,W,n,opposite)
    F, _ = states(Y, [1]*n)
    x = F@np.ones(n)/np.sqrt(n)
    e, u = np.linalg.eigh(H)
    groups = np.split(np.arange(len(e)), np.where(np.diff(e)>1e-8)[0]+1)
    assert all(np.ptp(e[g])<1e-10 for g in groups)
    starts = [g[0] for g in groups]

    def weights(vec):
        return np.add.reduceat(abs(u.T@vec)**2, starts, axis=0)

    w = weights(x)
    assert abs(w.sum()-1)<1e-12
    k = int(np.argmax(w))
    P = u[:,groups[k]]
    mode = P@(P.T@x)/np.sqrt(w[k])
    val = e[starts[k]]
    assert np.linalg.norm(H@mode-val*mode)<1e-10
    mean = np.vdot(x,H@x).real
    np.testing.assert_allclose(mean, w@e[starts], atol=1e-11, rtol=0)
    lam = np.vdot(Y[:,0], native['H']@Y[:,0]).real
    scale = data()['helium']/abs(lam)
    result = dict(n=n, spectral_weight=float(w[k]), pole=val, initial_mean=mean,
                  effective_modes=1/(w@w), active_poles=int(sum(w>1e-10)),
                  dominant_shift_MeV=n*(lam-val)*scale,
                  mean_shift_MeV=n*(lam-mean)*scale,
                  occupations=(np.linalg.norm(mode.reshape(n,36),axis=1)**2).tolist(),
                  next_weight=np.sort(w)[-2],
                  lower_spectrum_weight=float(w[e[starts]<val-1e-8].sum()))
    if n != 4:
        return result
    # All handedness patterns, three relative phase choices per other port.
    phases = np.exp(2j*np.pi*np.array([(0,)+p for p in product(range(3),repeat=3)])/3).T
    probes = np.hstack([states(Y,h)[0]@phases/2 for h in product([1,-1],repeat=4)])
    grid = weights(probes).max(axis=0)
    assert len(grid) == 432
    result.update(grid_max=float(max(grid)), grid_median=float(np.median(grid)),
                  grid_winners=int(sum(grid>grid.max()-1e-10)),
                  grid_next_distinct=float(max(grid[grid<grid.max()-1e-10])))
    # A global bound for fixed helicities but arbitrary complex amplitudes.
    caps = [0., 0., 0.]
    for hand in product([1,-1], repeat=4):
        Fh = states(Y, hand)[0]
        U = u.T@Fh
        j = min(hand.count(1), hand.count(-1))
        caps[j] = max(caps[j], max(np.linalg.norm(U[g],2)**2 for g in groups))
    result.update(circular_ceiling_by_minority=caps,
                  survival_floor=max(0.,2*w[k]-1)**2,
                  dominant_multiplicity=len(groups[k]))
    assert max(caps)+1e-12 >= max(grid)
    if opposite:
        return result
    np.testing.assert_allclose(max(caps), max(w), atol=1e-12,rtol=0)
    assert max(caps[1:]) < caps[0]
    both = u.T@np.hstack([F,F.conj()])
    result['unrestricted_transverse_ceiling'] = max(np.linalg.norm(both[g],2)**2 for g in groups)
    assert result['grid_winners']==2
    assert abs(max(grid)-max(w)) < 1e-10
    # Verify the group action and all pole projections, including weak lines.
    for R in [np.diag(s) for s in SIGNS]+[np.eye(3,dtype=int)[[1,2,0]]]:
        U = symmetry(native,R)
        np.testing.assert_allclose(H@U,U@H,atol=1e-14,rtol=0)
        chi = np.vdot(x,U@x)
        np.testing.assert_allclose(U@x,chi*x,atol=1e-14)
        if np.trace(R)==0:
            assert abs(1+chi+chi**2)<1e-12
        else:
            assert abs(chi-1)<1e-12
    max_scalar, max_vector = 0., 0.
    for g in groups:
        piece = (u[:,g]@(u[:,g].T@x)).reshape(4,36)
        max_scalar = max(max_scalar,np.linalg.norm(piece[:,0]))
        max_vector = max(max_vector,np.linalg.norm(piece[:,33:].sum(axis=0)))
    assert max(max_scalar,max_vector)<1e-10
    result.update(max_scalar=max_scalar,max_summed_vector=max_vector)
    np.testing.assert_allclose(result['occupations'],np.full(4,.25),atol=1e-12)
    return result


def calculate():
    rows = inventory()
    native = port.load_geometry()
    lam, Y = polar_basis(native)
    runs = {name:[spectrum(native,Y,W,n,False) for n in (2,3,4)]
            for name,W in [('full',port.FULL),('filtered',port.FILTERED)]}
    controls = {name:spectrum(native,Y,W,4,True)
                for name,W in [('full',port.FULL),('filtered',port.FILTERED)]}
    return dict(inventory=rows, gaps=mass_test(rows), polar_eigenvalue=lam,
                same_chamber=runs, opposite_control=controls)



def plot(report):
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter
    navy,teal,copper,blue = '#122e47','#006e67','#ae5024','#5260ae'
    gray = '#475d71'
    plt.rcParams.update({'text.color':navy,'axes.labelcolor':gray,'xtick.color':gray,
                         'ytick.color':gray,'font.size':10,'axes.spines.top':False,
                         'axes.spines.right':False,'axes.edgecolor':'#bfcbd5','pdf.fonttype':42})
    fig = plt.figure(figsize=(12,7.3))
    fig.text(.055,.92,'Nuclear shell counts and four-cell resonance',weight='bold',fontsize=21)
    fig.text(.056,.862,'Left    Sites available to one nucleon species                      Right    Response of coupled circular inputs',color=gray,fontsize=11)
    left = fig.add_axes([.075,.365,.395,.385])
    right = fig.add_axes([.58,.365,.365,.385])
    left.set_title('A    Where the two packing rules diverge',loc='left',weight='bold',pad=14)
    right.set_title('B    Share in the strongest frequency group',loc='left',weight='bold',pad=14)
    x = np.arange(1,8)
    y = np.array([r['sierpinski'] for r in report['inventory'][:7]])
    left.plot(x,MAGIC,'o-',color=teal,lw=2.5,ms=7,label='Gated count and conventional closures')
    left.plot(x,y,'s--',color=copper,lw=1.9,ms=5,label='Strict Sierpiński tetrahedron')
    for i,m in zip(x,MAGIC):
        left.text(i,m+(-13 if i==4 else 6),str(m),ha='center',color=teal,weight='bold')
        if i >= 3:
            left.text(i,y[i-1]+(7 if i==4 else -10),str(y[i-1]),ha='center',color=copper)
    left.set(xlim=(.7,7.35),ylim=(-4,147),xticks=x,xlabel='Layer index',ylabel='Protons or neutrons')
    left.legend(loc='upper left',frameon=False,fontsize=9)
    for j,(key,label,color) in enumerate([('full','Full interface',teal),('filtered','Filtered interface',blue)]):
        y = [r['spectral_weight'] for r in report['same_chamber'][key]]
        bars=right.bar(np.arange(2,5)+.19*(2*j-1),y,.35,color=color,label=label)
        right.bar_label(bars,labels=[f'{100*v:.2f}%' for v in y],padding=4,color=color,fontsize=9)
    right.set(xticks=[2,3,4],ylim=(0,1.16),xlabel='Number of coupled cells')
    right.yaxis.set_major_formatter(PercentFormatter(1))
    right.legend(loc='upper left',fontsize=9,frameon=False)
    for ax in (left,right):
        ax.grid(axis='y',color='#e1e9ee')
        ax.set_axisbelow(True)
    fig.text(.055,.221,'What changes at the third layer?',weight='bold',fontsize=12)
    fig.text(.055,.171,'A filled tetrahedron has four vertices and six edge midpoints.',fontsize=10,color=gray)
    fig.text(.055,.133,'The mask excludes three midpoints, reducing 20 states to 14.',fontsize=10,color=gray)
    fig.text(.562,.221,'What changes with the wiring?',weight='bold',fontsize=12)
    fig.text(.562,.171,'The same synchronized quartet falls to 49.36% and 49.67%',color=gray,fontsize=10)
    fig.text(.562,.133,'when each link runs from chamber A to the opposite chamber.',color=gray,fontsize=10)
    fig.text(.055,.055,'Counts test a packing rule. Spectral weights measure mode overlap in a model and do not give a nuclear binding energy.',fontsize=9.5,color=gray)
    for fmt in ['png','pdf']:
        fig.savefig(HERE/('packing-resonance.'+fmt),dpi=175)
    plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plot',action='store_true')
    args = parser.parse_args()
    results = calculate()
    (HERE/'packing-resonance.json').write_text(json.dumps(results,indent=2)+'\n')
    print(results['gaps']['by_rule'])
    for name, rows in results['same_chamber'].items():
        print(name, [r['spectral_weight'] for r in rows])
    if args.plot:
        plot(results)
