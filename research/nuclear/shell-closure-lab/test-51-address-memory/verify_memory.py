"""Two retained masks, an exhaustive cutoff scan and a phase-independent bound."""
import sys
from pathlib import Path
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-49-reset-symmetry'))
from verify_symmetry import LAB, h, budget, loads, odd, save, table

if not __debug__:
    raise RuntimeError('Verification requires assertions.')


def masks():
    trace = table(LAB/'test-47-closure-curves/curves.csv')
    masks = []
    for period in (1,2):
        hits = {(int(r['lower']),int(r['upper'])):int(r['cells']) for r in trace
                if int(r['period'])==period and int(r['new'])}
        clock = np.array([hits[p] for p in h.pairs])
        assert sorted(clock)==list(range(1,65))
        masks.append(1-2*(clock[None,:]<=np.arange(65)[:,None]))
    return masks[0][:,None,:]*masks[1][None,:,:]


def run():
    K,M,_ = odd()
    scale,target = budget()
    D = masks()
    assert (D**2==1).all() and (D[64,64]==1).all()
    vals = table(LAB/'test-48-mode-routing/modes.csv')
    def vector(tag):
        return sp.Matrix([int(r['integer']) for r in vals if r['mode']==tag])
    u,w = vector('responsive'),vector('fixed')
    assert u*u.T/12+w*w.T/36 == M
    # Map onto two orthonormal mode coordinates.
    F = sp.Matrix.hstack(u/sp.sqrt(12), w/6)
    assert F.T*F==sp.eye(2)
    for i in range(4):
        parent = h.base(i)*sp.ones(4,1)
        assert F.T*sp.diag(*parent)*F==sp.eye(2)*(int(i!=0)*sp.Rational(1,3))
    # Separate normalized-state test. For unit energy a target overlap
    # forces all three nonzero prefixes to carry a substantial fraction.
    constraints = []
    for i in range(4):
        c = sp.Rational(int(i!=0),3)
        offset = sp.sqrt((1-c)*(1-target))
        lo = max(0,sp.sqrt(c*target)-offset)**2
        hi = (sp.sqrt(c*target)+offset)**2
        # Saturate each one-prefix bound by placing the residual on the
        # orthogonal projection of that prefix's part of the target mode.
        y = sp.diag(*(h.base(i)*sp.ones(4,1)))
        m = F[:,0]
        r = (y*m-c*m)/sp.sqrt(c*(1-c)) if i else h.I[:,0]
        assert r.dot(r)==1 and M*r==sp.zeros(64,1)
        for sign,expected in [(1,hi),(-1,lo)]:
            if i==0 and sign==-1:
                continue
            x = sp.sqrt(target)*m+sign*sp.sqrt(1-target)*r
            assert sp.simplify(x.dot(y*x)-expected)==0
            assert sp.simplify(x.dot(M*x)-target)==0
        constraints.append(dict(parent=i,pure_share=str(c),minimum=float(lo),maximum=float(hi)))
    save(HERE/'parent-bounds.csv',constraints)
    rows = []
    for i,j,y in loads():
        den = y.dot(K*y)
        diag = sp.diag(*y)
        gram = F.T*diag*F
        eig = max(gram.eigenvals())
        count = sum(int(M[b,b]!=0 and y[b]!=0) for b in range(64))
        phase_cap = count*eig/den
        # All mask powers are exact integers in units of 1/36.
        a,b = [D @ np.array(diag*z,dtype=np.int64).ravel() for z in (u,w)]
        num = 3*a*a+b*b
        peak = int(num.max())
        first = np.unravel_index(num.argmax(),num.shape)
        best = sp.Rational(peak,36)/den
        at_mid = sp.Rational(int(num[32,32]),36)/den
        assert best <= phase_cap < target
        assert sp.Rational(int(num[64,64]),36)==y.dot(M*y)
        if j==0 and i!=0:
            # Sharpness witness. The six supported cells have unit modulus.
            psi = diag*(sp.sqrt(3)*u/2+sp.I*w/2)
            assert all(sp.simplify(abs(psi[b])**2)==int(y[b]!=0 and M[b,b]!=0)
                       for b in range(64))
            assert sp.simplify((psi.H*M*psi)[0])==2
            assert phase_cap==sp.Rational(15,29)
        rows.append(dict(parent=i,omitted='none' if j==4 else j,n=4-int(j<4),
                         denominator=str(den),supported=count,eigenvalue=str(eig),
                         mid=str(at_mid),best=str(best),cut1=int(first[0]),cut2=int(first[1]),
                         complex_cap=str(phase_cap),mid_keV=float(scale*at_mid),
                         best_keV=float(scale*best),complex_cap_keV=float(scale*phase_cap)))
    save(HERE/'memory.csv',rows)
    report=[]
    for n in (3,4):
        subset = [r for r in rows if r['n']==n]
        if n==3:
            assert max(sp.Rational(r['complex_cap']) for r in subset)==sp.Rational(15,29)
        report.append(dict(n=n,placements=len(subset),pairs_per_placement=65**2,
                           **{k:max(r[k] for r in subset) for k in ('mid_keV','best_keV','complex_cap_keV')}))
    save(HERE/'summary.csv',report)
    print(report)
    if '--plot' in sys.argv:
        plot(report,float(scale*target))


def plot(report,target):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    ink,gray,blue,teal,red='#132d45','#465e70','#3257ac','#087567','#a43925'
    fig=plt.figure(figsize=(10,11.8))
    def note(x,y,s,size=11,c=ink,b=False):
        fig.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',va='center')
    def axes(y,ht):
        ax=fig.add_axes([.112,y,.81,ht])
        ax.tick_params(length=0,pad=6,labelcolor=gray,labelsize=9)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.grid(axis='y',color='#dbe4e8')
        ax.set_axisbelow(True)
        return ax
    note(.072,.96,'FIELD DYNAMICS     /     SHELL CLOSURE LAB                                         TESTS   49 – 52',10,teal,True)
    note(.072,.916,'What survives a closure reset?',24,ink,True)
    note(.072,.875,'The observed carbon–oxygen difference is 112.830 keV. A phase change alone falls short.',11,gray)
    note(.072,.824,'01     The rotation direction sets the cancellation point',14,ink,True)
    note(.112,.788,'Forward',10,teal,True)
    note(.28,.788,'Reverse',10,blue,True)
    note(.46,.788,'Contribution in keV for the active carbon placements',10,gray)
    ax=axes(.615,.145)
    history=table(LAB/'test-50-orientation-cycle/trajectory.csv')
    for d,col in [('1',teal),('-1',blue)]:
        data=[r for r in history if r['direction']==d and r['active_reset']=='0']
        ax.step([0]+[int(r['step']) for r in data],[float(data[-1]['contribution_keV'])]+
                [float(r['contribution_keV']) for r in data],where='post',lw=1.4,color=col)
        for j in ('1','2','3'):
            hit=next(r for r in data if r['period']==j and float(r['contribution_keV'])==0)
            ax.scatter(int(hit['step']),0,color=col,s=22,clip_on=False,zorder=4)
    for x in [332,635]:
        ax.axvline(x,ls='--',lw=1,color=gray)
    ax.set(xlim=(0,885),ylim=(-.6,17),yticks=[0,4,8,12,16],xticks=[0,332,635,885])
    note(.335,.572,'Cumulative π transitions across three coverages',10,gray)
    note(.072,.526,'02     How much of the shortfall can each rule supply?',14,ink,True)
    ax=fig.add_axes([.397,.32,.53,.174])
    sym=table(LAB/'test-49-reset-symmetry/bounds.csv')
    vals=[max(float(r['stored_keV']) for r in sym),
          max(float(r['full_keV']) for r in sym),report[0]['mid_keV'],
          report[0]['best_keV'],report[0]['complex_cap_keV'],target]
    labels=['Stored contrast only¹','Full record with symmetry¹','Midpoint phase flips','Best pair of cutoffs','Any local phases¹','Observed difference']
    for i,v in enumerate(vals):
        col=red if i==5 else (teal if i<2 else blue)
        ax.barh(5-i,v,color=col,height=.55)
        ax.text(v+2,5-i,f'{v:.2f}',va='center',fontsize=10,color=col,weight='bold')
    ax.set(yticks=range(5,-1,-1),yticklabels=labels,xlim=(0,135),xticks=[])
    ax.tick_params(length=0,labelcolor=ink,labelsize=10)
    for spine in ax.spines.values():
        spine.set_visible(False)
    note(.112,.292,'¹ Upper bounds in keV. All five trials use the original carbon contrast as the fixed reference.',9.7,gray)
    note(.072,.243,'03     A pure returning signal divides equally across three branches',14,ink,True)
    for j in range(4):
        x=.108+.207*j
        fig.add_artist(Rectangle((x,.157),.19,.052,color='#edf2f5' if not j else '#def0ea'))
        note(x+.022,.183,'0     •     0%' if not j else f'{j}     •     33⅓%',12,gray if not j else teal,True)
    note(.108,.126,'Every signal in the two-dimensional mixed subspace has these four prefix shares.',10.3,ink)
    note(.108,.101,'If 99.26% of a unit signal lies in that subspace, each active branch must carry 25.51–41.65%.',10.3,ink)
    note(.072,.05,'Model comparison   /   The conversion from squared signal norm to nuclear binding remains a hypothesis.',9.3,gray)
    for ext in ('pdf','png'):
        fig.savefig(HERE/('resets.'+ext),dpi=180)
    plt.close(fig)


if __name__=='__main__':
    run()
