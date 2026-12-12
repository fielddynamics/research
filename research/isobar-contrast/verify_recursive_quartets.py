"""Recursive four-port assemblies. Use --plot for the figure."""
import argparse
import csv
from itertools import combinations
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh

from verify_tetrahedral_drive import network, polar_basis, port, states

HERE = Path(__file__).resolve().parent
SITES = 36


def edges(depth):
    """Base-4 words p i j...j <--> p j i...i. Return endpoints and port labels."""
    for k in range(depth):
        step = 4**k
        for prefix in range(4**(depth-1-k)):
            start = prefix*4*step
            for i,j in combinations(range(4),2):
                a = start+i*step+j*((step-1)//3)
                b = start+j*step+i*((step-1)//3)
                yield a,b,j,i,k


def matrix(native, W, depth, twist=False):
    def port_sites(cell, label, other, reverse):
        rest = [t for t in range(4) if t not in (label,other)]
        if reverse:
            rest.reverse()
        ids = [native['idx'][label,t] for t in [other]+rest]
        return SITES*cell+np.array(ids+[native['base'][label]])
    n = 4**depth
    H = np.kron(np.eye(n),native['H'])
    occupied = set()
    for a,b,j,i,k in edges(depth):
        assert (a,j) not in occupied and (b,i) not in occupied
        occupied.update([(a,j),(b,i)])
        p = port_sites(a,j,i,False)
        q = port_sites(b,i,j,twist and k>0)
        H[np.ix_(p,q)] = -W
        H[np.ix_(q,p)] = -W.T
    assert len(occupied) == 4*(n-1)
    assert {(a,j) for a in range(n) for j in range(4)} - occupied == {
        (i*((n-1)//3), i) for i in range(4)}
    np.testing.assert_array_equal(H[:144,:144],np.kron(np.eye(4),native['H'])-network(native,W,4,False))
    return H


def measure(H, x, n):
    """Single circular input per cell, identical phase in the four local frames."""
    order = SITES*n
    A = H[:order,:order]
    probe = x[:order]/np.sqrt(n)
    e,U = eigh(A,driver='evd',check_finite=False)
    coeff = U.T@probe
    powers = abs(coeff)**2
    assert abs(powers.sum()-1)<1e-10
    def group(tol):
        cuts = np.r_[0,np.flatnonzero(np.diff(e)>tol)+1]
        weight = np.add.reduceat(powers,cuts)
        idx = np.argmax(weight)
        return weight, np.arange(cuts[idx],cuts[idx+1] if idx+1<len(cuts) else order)
    w,g = group(1e-9)
    pole = U[:,g]@coeff[g]/np.sqrt(max(w))
    occ = np.linalg.norm(pole.reshape(n,SITES),axis=1)**2
    assert abs(occ.sum()-1)<1e-10
    row = dict(cells=n, peak=float(max(w)), peak_eigenvalue=float(e[g].mean()),
               multiplicity=len(g), time_mean_return=float(w@w),
               participation=float(1/(n*(occ@occ))), min_relative_power=float(n*min(occ)),
               max_relative_power=float(n*max(occ)), peak_1e_11=float(max(group(1e-11)[0])),
               peak_1e_7=float(max(group(1e-7)[0])))
    return row, pole



def scan(name):
    native = port.load_geometry()
    _, Y = polar_basis(native)
    W = port.FILTERED if name == 'filtered' else port.FULL
    x = np.tile(states(Y,[1]*4)[0].sum(axis=1),16)
    H = matrix(native,W,3)
    rows = [measure(H,x,n)[0] for n in range(1,65)]
    with (HERE/f'quartets-{name}.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    return rows



def exact_response(native):
    """Construct port resolvents over Q and isolate the two roots exactly."""
    import sympy as sp
    t = sp.symbols('t')
    H = sp.Matrix(native['H'])
    A = sp.Matrix(integer_ports(native))
    char = H.charpoly(t).as_expr()

    def transfer(v):
        # Krylov recurrence for (H-tI)^-1 v, no polynomial fit.
        columns = [v]
        while True:
            columns.append(H*columns[-1])
            ns = sp.Matrix.hstack(*columns).nullspace()
            if ns:
                break
        q = ns[0]
        d = len(q)-1
        denom = sum(q[j]*t**j for j in range(d+1))
        num = sp.zeros(36,1)
        for j in range(d):
            num -= columns[j]*sum(q[k]*t**(k-1-j) for k in range(j+1,d+1))
        assert ((H-t*sp.eye(36))*num-denom*v).applyfunc(sp.expand).is_zero_matrix
        # Columns of the integer port map have squared norm 39.
        return sp.cancel((v.T*num)[0]*39/(54*(v.T*v)[0]*denom))

    a = transfer(A[:,0]-A[:,1])
    c = transfer(A*sp.ones(4,1))
    b = (c-a)/4
    roots = {}
    for s,lo,hi in [(1,-6,-5),(-1,-6,-5)]:
        poly = sp.Poly(sp.fraction(sp.cancel(a-s))[0],t)
        assert poly.count_roots(lo,hi)==1 and sp.gcd(poly,sp.Poly(char,t)).degree()==0
        for avoid in (b, b-sp.Rational(1,2)):
            assert sp.gcd(poly,sp.Poly(sp.fraction(sp.cancel(avoid))[0],t)).degree()==0
        l,r = sp.refine_root(poly,lo,hi,eps=sp.Rational(1,10**15))
        # Evaluate strictly bounded rational functions over the isolating interval.
        def horner(expr):
            low=high=sp.S.Zero
            for coeff in sp.Poly(expr,t).all_coeffs():
                vals = [x*y+coeff for x in (low,high) for y in (l,r)]
                low,high = min(vals),max(vals)
            return low,high
        num,den = map(horner,sp.fraction(sp.cancel(b)))
        assert den[0]*den[1]>0
        bs = [x/y for x in num for y in den]
        assert max(bs)<.5 and min(bs)*max(bs)>0
        lam = float((l+r)/2)
        roots[s] = dict(pole=lam, polynomial=str(poly.as_expr()), off_diag=float(b.subs(t,(l+r)/2)))
    return roots


def integer_ports(native):
    faces,_ = port.port_geometry(native)
    return np.column_stack([f@np.array([1,1,1,6]) for f in faces[:4]]).astype(int)


def incidence(depth,s):
    # t on the two ends of an edge has relative sign s.
    from scipy.linalg import null_space
    n = 4**depth
    E = list(edges(depth))
    D = np.zeros((n,len(E)))
    for k,(a,b,*_) in enumerate(E):
        D[a,k],D[b,k] = 1,s
    L = null_space(D)
    assert L.shape[1] == n-2+(s==-1)
    def rotate(i):
        return sum([0,2,3,1][(i//(4**k))%4]*4**k for k in range(depth))
    ids = {(a,b):k for k,(a,b,*_) in enumerate(E)}
    R = np.zeros((len(E),len(E)))
    for k,(a,b,*_) in enumerate(E):
        i,j = rotate(a),rotate(b)
        R[ids[min(i,j),max(i,j)],k] = 1 if i<j else s
    avg = (np.eye(len(E))+R+R@R)/3
    assert np.linalg.norm(D@avg@L)<1e-11
    inv = int(np.linalg.matrix_rank(avg@L,tol=1e-9))
    assert inv == (n-1)//3-(s==1)
    return L,avg,inv


def audit_depth(native,Y,roots,depth):
    from scipy.linalg import hadamard
    n = 4**depth
    A = integer_ports(native)/np.sqrt(54.)
    H = matrix(native,port.FILTERED,depth)
    eigen,U = eigh(H,driver='evd',check_finite=False)
    F = np.kron(np.eye(n//4), states(Y,[1]*4)[0])
    x = F@np.ones(n)/np.sqrt(n)
    result = {}
    for s,info in roots.items():
        lam = info['pole']
        D = np.linalg.solve(native['H']-lam*np.eye(36),A)
        np.testing.assert_allclose(A.T@D, s*np.eye(4)+info['off_diag'], atol=1e-12)
        L,avg,inv = incidence(depth,s)
        C = np.zeros((n,4,len(L)))
        for k,(a,b,j,i,_) in enumerate(edges(depth)):
            C[a,j,k],C[b,i,k] = 1,s
        lift = (D@(C@L)).reshape(36*n,-1)
        Q,_ = np.linalg.qr(lift)
        assert np.linalg.norm(H@Q-lam*Q)<1e-10
        idx = abs(eigen-lam)<1e-9
        assert idx.sum()==Q.shape[1]
        assert np.linalg.norm(Q-U[:,idx]@(U[:,idx].T@Q))<1e-9
        info = dict(multiplicity=int(idx.sum()), invariant=inv,
                    synchronized_weight=float(np.linalg.norm(Q.T@x)**2))
        if s == -1:
            R = Q.T@F
            both = np.column_stack([R,R.conj()])
            rank = lambda m: int(np.linalg.matrix_rank(m,tol=1e-9))
            assert rank(R)==3*n//4 and rank(both)==n-1
            # The lift preserves edge inner products up to one scalar factor.
            np.testing.assert_allclose(lift.T@lift,np.eye(n-1)*np.linalg.norm(lift[:,0])**2,atol=1e-10)
            P = L.T@avg@L
            one = lift.T@F
            assert rank(P@one)==n//4 and rank(P@np.column_stack([one, one.conj()]))==inv
            walsh = np.linalg.norm(R@hadamard(n)/np.sqrt(n),axis=0)**2
            assert max(walsh[::4]) < 1e-20
            np.testing.assert_allclose(walsh[1],.4967189250134,atol=1e-10,rtol=0)
            info.update(one_hand_rank=rank(R), both_hands_rank=rank(both),
                        invariant_one_hand=rank(P@one), invariant_both_hands=inv,
                        alternating_sign_weight=float(walsh[1]), best_walsh_weight=float(max(walsh)),
                        max_one_hand_weight=float(np.linalg.norm(R,2)**2))
        result[s] = info
    # A full link retains transverse differences. Compare with one extra interchange.
    for twist in [False,True]:
        M = matrix(native,port.FULL,depth,twist)
        val = np.linalg.eigvalsh(M)
        row,_ = measure(M,x*np.sqrt(n),n)
        result['twisted' if twist else 'full'] = dict(peak=row['peak'],
            distances_to_filtered_poles=[float(min(abs(val-r['pole']))) for r in roots.values()])
    return result



def compare(rows):
    def peaks(label):
        w = [float(r[label]) for r in rows]
        return [i+1 for i in range(1,len(w)-1) if w[i] > max(w[i-1],w[i+1])+1e-7]
    keys = ['peak','peak_1e_7','peak_1e_11','time_mean_return']
    ans = {k:peaks(k) for k in keys}
    assert ans['peak']==ans['peak_1e_7']==ans['peak_1e_11']
    # Only after solving the full prefix scan, match counts to the shell list.
    target = [2,8,20,28,50,82,126]
    ans['matches'] = [m for m in target if m//2 in ans['peak']]
    ans['on_quartet_boundaries'] = sum(n%4==0 for n in ans['peak'])
    return ans


def plot(rows,report):
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter
    ink, teal, orange, gray = '#162f48','#007468','#b3461b','#475e72'
    plt.rcParams.update({'font.size':10,'text.color':ink, 'axes.labelcolor':gray,
                         'xtick.color':gray,'ytick.color':gray,'axes.spines.top':False,
                         'axes.spines.right':False,'axes.edgecolor':'#bbcad6','pdf.fonttype':42})
    fig=plt.figure(figsize=(12.2,7.15))
    fig.text(.052,.917,'From four rotating cells to 64',weight='bold',fontsize=21)
    fig.text(.053,.856,'Recursive tetrahedral links   /   2,304 internal coordinates at full occupancy',fontsize=12,color=gray)
    a=fig.add_axes([.081,.31,.52,.415])
    b=fig.add_axes([.69,.31,.26,.415])
    a.set_title('A    Where does the strongest resonance peak?',loc='left',weight='bold',pad=26)
    x=np.arange(1,65)
    for n in [1,4,10,14,25,41,63]:
        a.axvline(n,color='#dde1e9',lw=1.05,zorder=-2)
        a.text(n,1.06,str(n),color=ink,ha='center',fontsize=9)
    for name,color in [('filtered',teal),('full',orange)]:
        y=np.array([float(r['peak']) for r in rows[name]])
        a.plot(x,y,lw=1.65,c=color,label=name.capitalize())
        loc=np.array(report['scan'][name]['peak'])-1
        a.scatter(x[loc],y[loc],s=19,color=color,zorder=3)
    a.set(xlim=(0,65),ylim=(0,1.04),xticks=[1,8,16,24,32,40,48,56,64],
          xlabel='Occupied cells in sequential order',ylabel='Input weight at one frequency')
    a.yaxis.set_major_formatter(PercentFormatter(1))
    a.legend(loc='center right',bbox_to_anchor=(1,.67),frameon=True,edgecolor='white',ncol=2,fontsize=9)
    b.set_title('B    Which modes can be driven?',loc='left',weight='bold',pad=26)
    b.bar([0,1],[16,21],.55,color=[ink,teal])
    b.bar([0],[5],.55,bottom=[16],color='#dae1e9')
    b.text(0,8,'16',weight='bold',ha='center',color='white',fontsize=19)
    b.text(0,18.25,'5 missing',ha='center',fontsize=10)
    b.text(1,10,'21',weight='bold',ha='center',color='white',fontsize=19)
    b.set(xticks=[0,1],xticklabels=['One rotation\ndirection','Both directions\nindependently'],
          ylim=(0,22),yticks=[0,4,8,12,16,21],ylabel='Rotation-invariant responses',xlim=(-.55,1.55))
    for ax in [a,b]:
        ax.set_axisbelow(True)
        ax.grid(axis='y',color='#e3ebf0')
    fig.text(.05,.158,'A   Dots mark local peaks. Vertical guides show half of each conventional magic number. Only the guide at 4 coincides with a peak.',color=gray)
    fig.text(.05,.106,'B   The filtered network has 63 loop modes at one frequency. A threefold rotation leaves 21 independent combinations unchanged.',color=gray)
    fig.text(.05,.054,'The number of independent responses measures the span of allowed inputs. It does not count occupied nuclear states.',color=gray)
    for fmt in ['pdf','png']:
        fig.savefig(HERE/('recursive-quartets.'+fmt),dpi=180)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plot',action='store_true')
    parser.add_argument('--reuse-scans',action='store_true',help='Use the two existing prefix CSVs')
    args=parser.parse_args()
    rows={}
    for name in ('full','filtered'):
        if args.reuse_scans:
            with (HERE/f'quartets-{name}.csv').open(newline='') as fp:
                rows[name]=list(csv.DictReader(fp))
        else:
            rows[name]=scan(name)
        assert [int(r['cells']) for r in rows[name]]==list(range(1,65))
    native=port.load_geometry()
    _,Y=polar_basis(native)
    roots=exact_response(native)
    report=dict(filtered_roots=roots,scan={name:compare(r) for name,r in rows.items()},
                depths={d:audit_depth(native,Y,roots,d) for d in [1,2,3]})
    for d,r in report['depths'].items():
        np.testing.assert_allclose(r['full']['peak'],float(rows['full'][4**d-1]['peak']),atol=1e-11)
        np.testing.assert_allclose(r[1]['synchronized_weight'],float(rows['filtered'][4**d-1]['peak']),atol=1e-11)
    for n in range(4,65):
        e=sum(b<n for a,b,j,i,k in edges(3))
        row=rows['filtered'][n-1]
        assert int(row['multiplicity'])==e-n
        assert abs(float(row['peak_eigenvalue'])-roots[1]['pole'])<1e-10
    (HERE/'recursive-quartets.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report['scan'])
    if args.plot:
        plot(rows,report)


if __name__=='__main__':
    main()
